"""Các phép tính của phần A. Bài giảng, hình vẽ và test cùng lấy số từ đây.

Chạy ``uv run python scripts/tinh_phan_a.py`` để in lại mọi con số. Riêng ``pick_stocks``
của bài A5 cần tải dữ liệu trước: ``uv run python scripts/tai_du_lieu.py``.
"""

import csv
from collections.abc import Callable
from functools import cache
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "du-lieu"
MONTHLY = DATA / "tai-ve" / "hose-2021-theo-thang.csv"
CARD = 0.348  # lãi thẻ tín dụng một năm, thẻ Techcombank Spark
SAVING = 0.068  # lãi tiết kiệm 12 tháng, tháng 12/2026


def monthly(name: str) -> np.ndarray:
    with (DATA / "tai-ve" / "gia-cuoi-thang.csv").open() as f:
        return np.array([float(r[name]) for r in csv.DictReader(f)])


def change(price: np.ndarray) -> np.ndarray:
    return price[1:] / price[:-1] - 1


def solve(f: Callable[[float], float], low: float, high: float) -> float:
    """Tìm chỗ f đổi dấu bằng cách chia đôi khoảng, f(low) và f(high) phải trái dấu."""
    for _ in range(100):
        mid = (low + high) / 2
        low, high = (mid, high) if f(low) * f(mid) > 0 else (low, mid)
    return (low + high) / 2


def present(pay: float, n: int, rate: float) -> float:
    """Giá trị hôm nay của n lần trả đều nhau, lần đầu sau một kỳ."""
    return pay * sum(1 / (1 + rate) ** k for k in range(1, n + 1))


# A2


def save_each_year(rate: float) -> dict[str, float]:
    """M góp 24 triệu cuối mỗi năm trong 10 năm rồi để yên 25 năm. N góp trong 25 năm sau."""

    def pile(n: int) -> float:
        return 24 * sum((1 + rate) ** k for k in range(n))

    return {"mai_35": pile(10), "m_60": pile(10) * (1 + rate) ** 25, "n_60": pile(25)}


def flat_loan(flat: float, months: int = 12) -> float:
    """Đổi lãi phẳng mỗi tháng ra lãi một năm tính trên số tiền thật sự còn nợ."""
    pay = 1 / months + flat
    return 12 * solve(lambda r: present(pay, months, r) - 1, 1e-6, 1.0)


# A3


def phone() -> dict[str, float]:
    """Điện thoại 24 triệu: trả ngay được giảm 1 triệu, hay góp 12 lần mỗi lần 2 triệu."""
    worth = present(2, 12, SAVING / 12)
    return {"gop": worth, "loi": 24 - worth, "phan_tram": 100 * (1 - worth / 24)}


def twenty_years() -> dict[str, float]:
    """Trả 100 triệu hôm nay để nhận 10 triệu mỗi năm trong 20 năm."""
    out = {f"lai_{r:.0%}": present(10, 20, r) for r in (0.05, 0.07, 0.10)}
    out["lai_hoa_von"] = solve(lambda r: present(10, 20, r) - 100, 0.001, 1.0)
    return out | {"lan_cuoi_7%": 10 / 1.07**20}


# A5


def two_assets(corr: float, sd: float = 20.0) -> float:
    return sd * ((1 + corr) / 2) ** 0.5


BANKS = "ACB BID CTG EIB HDB LPB MBB MSB OCB SHB SSB STB TCB TPB VCB VIB VPB".split()


def codes() -> list[str]:
    with MONTHLY.open() as f:
        return sorted({r["ma"] for r in csv.DictReader(f)})


def wealth() -> np.ndarray:
    """404 cổ phiếu có trên HOSE cuối 2021, mỗi hàng một mã, bắt đầu từ 1 đồng.

    Tháng nào không có giá (ngưng giao dịch, rời sàn) thì giữ giá gần nhất trước đó.
    """
    with MONTHLY.open() as f:
        table = list(csv.DictReader(f))
    month = {m: i for i, m in enumerate(sorted({r["thang"] for r in table}))}
    code = {c: i for i, c in enumerate(codes())}
    price = np.full((len(code), len(month)), np.nan)
    for r in table:
        price[code[r["ma"]], month[r["thang"]]] = float(r["gia_dieu_chinh"])
    for j in range(1, len(month)):
        gap = np.isnan(price[:, j])
        price[gap, j] = price[gap, j - 1]
    return price / price[:, :1]


@cache
def pick_stocks(seed: int = 0, times: int = 100_000) -> dict[int, dict[str, float]]:
    """Chọn bừa n mã, mỗi mã số tiền bằng nhau, giữ nguyên từ cuối 2021 tới 24/12/2026."""
    rng, table, out = np.random.default_rng(seed), wealth(), {}
    for n in (1, 5, 20, 50, len(table)):
        end, swing = [], []
        # Mua một mã thì xét đủ mọi mã, mua cả sàn thì chỉ có một cách, khỏi cần bốc ngẫu nhiên.
        for _ in range(times // 2000 if 1 < n < len(table) else 1):
            if n == 1:
                value = table
            elif n == len(table):
                value = table.mean(0, keepdims=True)
            else:
                order = rng.random((2000, len(table))).argpartition(n, axis=1)
                value = table[order[:, :n]].mean(1)
            end.append(value[:, -1] - 1)
            swing.append((value[:, 1:] / value[:, :-1]).std(1, ddof=1))
        end = np.concatenate(end)
        out[n] = {
            "dao_dong": float(np.median(np.concatenate(swing))),
            "kem_may": float(np.percentile(end, 10)),
            "giua": float(np.median(end)),
            "may_man": float(np.percentile(end, 90)),
            "mat_hon_nua": float((end < -0.5).mean()),
            "lo": float((end < 0).mean()),
        }
    return out


def banks(seed: int = 0, times: int = 4000) -> dict[str, float]:
    """17 ngân hàng có trên HOSE cuối 2021, so với cả 404 mã."""
    table, name = wealth(), codes()
    rows = {"ngan_hang": [name.index(c) for c in BANKS], "tat_ca": range(len(name))}
    out = {}
    for label, pool in rows.items():
        rng = np.random.default_rng(seed)
        move = table[pool][:, 1:] / table[pool][:, :-1] - 1
        corr = np.corrcoef(move)[np.triu_indices(len(pool), 1)]
        ten = np.array([table[rng.permutation(pool)[:10]].mean(0) for _ in range(times)])
        ten_move = ten[:, 1:] / ten[:, :-1] - 1
        out |= {
            f"{label}_tuong_quan": float(corr.mean()),
            f"{label}_mot_ma": float(np.median(move.std(1, ddof=1))),
            f"{label}_muoi_ma": float(np.median(ten_move.std(1, ddof=1))),
        }
    return out


def winners() -> dict[str, float]:
    """Mức lãi của cả nhóm đến từ bao nhiêu mã."""
    end = np.sort(wealth()[:, -1] - 1)[::-1]
    return {
        "ma": len(end),
        "co_lai": int((end > 0).sum()),
        "gap_doi": int((end > 1).sum()),
        "mat_hon_nua": int((end < -0.5).sum()),
        "trung_binh": float(end.mean()),
        "bo_20_ma_tot_nhat": float(end[20:].mean()),
        "tot_nhat": float(end[0]),
        "te_nhat": float(end[-1]),
    }


def together() -> dict[str, float]:
    """Mức lãi lỗ từng tháng của VN-Index, vàng thế giới và bitcoin, từ 9/2017."""
    stock, gold, coin = (change(monthly(n)) for n in ("vn_index", "vang_usd", "btc_usd"))
    half = (stock + gold) / 2  # đầu mỗi tháng chia lại cho đều

    def corr(a: np.ndarray, b: np.ndarray, part: slice = slice(None)) -> float:
        return float(np.corrcoef(a[part], b[part])[0, 1])

    def fall(r: np.ndarray) -> float:
        value = np.concatenate([[1], np.cumprod(1 + r)])
        return float((value / np.maximum.accumulate(value) - 1).min())

    bad = stock < -0.08
    return {
        "so_thang": len(stock),
        "cp_vang": corr(stock, gold),
        "cp_btc": corr(stock, coin),
        "vang_btc": corr(gold, coin),
        "cp_vang_truoc_2022": corr(stock, gold, slice(0, 52)),
        "cp_vang_tu_2022": corr(stock, gold, slice(52, None)),
        "dao_dong_cp": float(stock.std(ddof=1)),
        "dao_dong_vang": float(gold.std(ddof=1)),
        "dao_dong_nua": float(half.std(ddof=1)),
        "giam_cp": fall(stock),
        "giam_vang": fall(gold),
        "giam_nua": fall(half),
        "thang_cp_roi_manh": int(bad.sum()),
        "vang_tang_luc_do": int((gold[bad] > 0).sum()),
        "vang_roi_nhe_hon": int((gold[bad] > stock[bad]).sum()),
        "vang_te_nhat_luc_do": float(gold[bad].min()),
    }


# A6


def card(pay: Callable[[float], float], debt: float = 20.0) -> tuple[list[float], float]:
    """Nợ còn lại sau mỗi tháng và tổng tiền lãi, khi mỗi tháng trả ``pay(nợ)``."""
    left, interest = [debt], 0.0
    while left[-1] > 1e-6 and len(left) < 600:
        cost = left[-1] * CARD / 12
        owed = left[-1] + cost
        interest += cost
        left.append(owed - min(owed, pay(owed)))
    return left, interest


def minimum_or_fixed() -> dict[str, float]:
    slow, _ = card(lambda owed: 0.05 * owed)
    until = next(i for i, x in enumerate(slow) if x < 1)
    fixed, cost = card(lambda _: 1.0)
    return {
        "toi_thieu_sau_1_nam": slow[12],
        "toi_thieu_thang_con_duoi_1_trieu": until,
        "toi_thieu_tong_lai": sum(x * CARD / 12 for x in slow[:until]),
        "co_dinh_so_thang": len(fixed) - 1,
        "co_dinh_tong_lai": cost,
        "khong_tra_gi_sau_1_nam": 20 * (1 + CARD / 12) ** 12,
    }


def holding(years: int, dividend: float = 0.0) -> np.ndarray:
    """Lãi lỗ của VN-Index sau đúng ``years`` năm, cho mọi tháng bắt đầu từ 8/2017."""
    price = monthly("vn_index")
    return price[12 * years :] / price[: -12 * years] * (1 + dividend) ** years - 1


def holding_table() -> dict[str, float]:
    out = {}
    for years in (1, 3, 5):
        r, more = holding(years), holding(years, 0.015)
        out |= {
            f"{years}_nam_so_lan": len(r),
            f"{years}_nam_lo": int((r < 0).sum()),
            f"{years}_nam_thua_tiet_kiem_5%": int((r < 1.05**years - 1).sum()),
            f"{years}_nam_lo_co_co_tuc": int((more < 0).sum()),
            f"{years}_nam_thua_co_co_tuc": int((more < 1.05**years - 1).sum()),
            f"{years}_nam_te_nhat": float(r.min()),
            f"{years}_nam_tot_nhat": float(r.max()),
        }
    return out


def show(title: str, values: dict) -> None:
    print(f"\n{title}")
    for key, value in values.items():
        print(f"  {key}: {value:.4f}" if isinstance(value, float) else f"  {key}: {value}")


if __name__ == "__main__":
    show("góp 7%", save_each_year(0.07))
    show("góp 5%", save_each_year(0.05))
    show("lãi phẳng ra lãi một năm", {f"{f:.1%} một tháng": flat_loan(f) for f in (0.01, 0.024)})
    for run in (phone, twenty_years, together, minimum_or_fixed, holding_table):
        show(run.__name__, run())
    show("two_assets", {f"tương quan {c}": two_assets(c) for c in (1, 0.5, 0, -1)})
    if MONTHLY.exists():
        show("banks", banks())
        show("winners", winners())
        for n, row in pick_stocks().items():
            show(f"{n} mã", row)
