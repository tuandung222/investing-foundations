"""Các phép tính của phần B. Bài giảng, hình vẽ và test cùng lấy số từ đây.

Chạy ``uv run python scripts/tinh_phan_b.py`` để in lại mọi con số. Riêng ``index_2026`` và
``weights`` của bài B5 cần tải dữ liệu trước: ``uv run python scripts/tai_du_lieu.py``.
"""

import csv
from collections import defaultdict
from functools import cache
from pathlib import Path

import numpy as np
from tinh_phan_a import change, monthly, show, solve

DATA = Path(__file__).resolve().parents[1] / "du-lieu"
DAILY = DATA / "tai-ve" / "hose-2026-theo-ngay.csv"
CAPS = DATA / "tai-ve" / "von-hoa-hose.csv"
VIN = ("VIC", "VHM", "VRE", "VPL")
SAVING = 0.068  # lãi tiết kiệm 12 tháng, tháng 12/2026
SAVING_RATES = np.array([0.055, 0.074, 0.048, 0.046, 0.052])  # Vietcombank, mỗi tháng 1 từ 2022


def year_end(name: str) -> np.ndarray:
    """Sáu mốc cuối năm 2021 tới 24/12/2026, từ một trong hai file cuối năm."""
    for file in ("gia-cuoi-nam.csv", "tai-ve/gia-nuoc-ngoai-cuoi-nam.csv"):
        with (DATA / file).open() as f:
            rows = list(csv.DictReader(f))
        if name in rows[0]:
            return np.array([float(r[name]) for r in rows])
    raise KeyError(name)


# B2. Trái phiếu chính phủ


def bond(coupon: float, years: int, rate: float) -> float:
    """Giá của trái phiếu mệnh giá 100, mỗi năm trả ``coupon``, khi thị trường đòi ``rate``."""
    return sum(coupon / (1 + rate) ** t for t in range(1, years + 1)) + 100 / (1 + rate) ** years


def bond_from_2023() -> dict[str, float]:
    """Mua trái phiếu 10 năm lãi 2,2% cuối năm 2023, bán lại cuối năm 2026 khi còn 7 năm."""
    price = bond(2.2, 7, 0.0429)
    return {"gia": price, "lai_da_nhan": 3 * 2.2, "tong": price + 3 * 2.2}


def bond_from_2022() -> dict[str, float]:
    """Chiều ngược lại: mua cuối năm 2022 lãi 4,65%, một năm sau thị trường chỉ còn đòi 2,2%."""
    price = bond(4.65, 9, 0.022)
    return {"gia": price, "lai_da_nhan": 4.65, "tong": price + 4.65}


# B3. Trái phiếu doanh nghiệp


def average(coupon: float, p: float, lost: float) -> float:
    """Lãi trung bình một năm (%), khi có xác suất ``p`` mất ``lost`` phần trăm vốn."""
    return (1 - p) * coupon - p * lost


def fair_coupon(p: float, lost: float, safe: float = 100 * SAVING) -> float:
    """Lãi phải trả để trung bình vừa bằng một kênh an toàn."""
    return solve(lambda c: average(c, p, lost) - safe, 0, 100)


def bond_results(n: int, together: float = 0.0, seed: int = 0, times: int = 200_000) -> np.ndarray:
    """Giữ n trái phiếu, mỗi cái 5% khả năng mất 60 đồng, 95% khả năng lãi 10 đồng.

    ``together`` là xác suất gặp một năm xấu, khi đó khả năng vỡ nợ lên 30%. Ở năm thường nó
    được hạ xuống sao cho tính chung vẫn là 5%.
    """
    rng = np.random.default_rng(seed)
    p = np.full(times, 0.05)
    if together:
        bad = rng.random(times) < together
        p = np.where(bad, 0.30, (0.05 - 0.30 * together) / (1 - together))
    broken = rng.binomial(n, p)
    return (10 * (n - broken) - 60 * broken) / n


def bonds_held(n: int, together: float = 0.0) -> dict[str, float]:
    result = bond_results(n, together)
    return {
        "trung_binh": float(result.mean()),
        "co_lo": float((result < 0).mean()),
        "mot_phan_tram_xau_nhat": float(np.quantile(result, 0.01)),
    }


# B5. VN-Index


@cache
def daily() -> dict[str, dict[str, tuple[float, float, float]]]:
    """Mỗi phiên năm 2026: mã cổ phiếu -> giá đóng cửa, giá tham chiếu, giá điều chỉnh."""
    out: dict[str, dict] = defaultdict(dict)
    with DAILY.open() as f:
        for r in csv.DictReader(f):
            close, start, adjusted = (float(r[k]) for k in ("dong_cua", "tham_chieu", "dieu_chinh"))
            out[r["ngay"]][r["ma"]] = close, start, adjusted
    return dict(out)


def caps(day: str) -> dict[str, float]:
    with CAPS.open() as f:
        return {r["ma"]: float(r["von_hoa"]) for r in csv.DictReader(f) if r["ngay"] == day}


def index_by_day() -> dict[str, float]:
    with (DATA / "tai-ve" / "vn-index-theo-ngay.csv").open() as f:
        return {r["ngay"]: float(r["vn_index"]) for r in csv.DictReader(f)}


def breadth() -> list[tuple[str, float, int, int]]:
    """Mỗi phiên năm 2026: ngày, VN-Index đổi bao nhiêu, số mã tăng, số mã giảm."""
    index, table = index_by_day(), daily()
    days = [d for d in sorted(table) if d in index]
    out = []
    for before, today in zip(days, days[1:], strict=False):
        move = [close - start for close, start, _ in table[today].values()]
        up, down = sum(x > 1e-9 for x in move), sum(x < -1e-9 for x in move)
        out.append((today, index[today] / index[before] - 1, up, down))
    return out


def index_2026() -> dict[str, float]:
    table, start = daily(), caps("2025-12-31")
    first, last = table["2025-12-31"], table["2026-12-24"]
    codes = [c for c in start if c in first and c in last]
    r = np.array([last[c][2] / first[c][2] - 1 for c in codes])
    w = np.array([start[c] for c in codes])
    rest = np.array([c not in VIN for c in codes])
    vic = codes.index("VIC")
    days = breadth()
    up = [(u, d) for _, x, u, d in days if x > 0]
    return {
        "so_ma": len(codes),
        "co_trong_so": float(w @ r / w.sum()),
        "bo_nhom_vingroup": float(w[rest] @ r[rest] / w[rest].sum()),
        "chia_deu": float(r.mean()),
        "o_giua": float(np.median(r)),
        "ty_le_tang": float((r > 0).mean()),
        "vic": float(r[vic]),
        "vic_dong_gop": float(w[vic] * r[vic] / w.sum()),
        "so_phien": len(days),
        "phien_tang": len(up),
        "tang_ma_nhieu_ma_giam_hon": sum(d > u for u, d in up),
    }


def weights(day: str = "2026-12-24") -> dict[str, float]:
    cap = caps(day)
    total, big = sum(cap.values()), sorted(cap.values(), reverse=True)
    return {
        "so_ma": len(cap),
        "tong_nghin_ty": total / 1e12,
        "vic": cap["VIC"] / total,
        "nhom_vingroup": sum(cap[c] for c in VIN) / total,
        "10_ma_lon_nhat": sum(big[:10]) / total,
        "100_ma_lon_nhat": sum(big[:100]) / total,
        "tuong_duong_bao_nhieu_ma": total**2 / sum(x * x for x in big),
    }


# B8. Bất động sản


def house(
    growth: float, loan_rate: float = 0.10, rent: float = 0.0305, own_rate: float = SAVING
) -> dict[str, float]:
    """Nhà 3 tỷ, vay 2 tỷ, tính cho một năm, đơn vị triệu đồng."""
    interest, rented, own = 2000 * loan_rate, 3000 * rent, 1000 * own_rate
    return {
        "lai_vay": interest,
        "tien_thue": rented,
        "lai_neu_gui_1_ty": own,
        "con_lai": 3000 * growth + rented - interest,
        "hoa_von_chi_tinh_lai": interest / 3000,
        "hoa_von_co_tien_thue": (interest - rented) / 3000,
        "hoa_von_tinh_ca_1_ty": (interest - rented + own) / 3000,
    }


def monthly_payment(loan: float, rate: float, years: int = 20) -> float:
    r, n = rate / 12, 12 * years
    return loan * r / (1 - (1 + r) ** -n)


def sell_after(years: int, growth: float, rate: float = 0.10) -> float:
    """Tiền cầm về sau khi bán, trừ 1.000 triệu bỏ ra lúc đầu và mọi khoản lãi, thuế, phí."""
    price = 3000 * (1 + growth) ** years
    rented = 3000 * 0.0305 * years
    return price * 0.98 - 3000 * 1.005 + rented - 2000 * rate * years


def break_even(years: int = 5, rate: float = 0.10) -> float:
    """Giá nhà phải tăng bao nhiêu mỗi năm thì bán ra vừa đủ hòa vốn."""
    return solve(lambda g: sell_after(years, g, rate), -0.2, 0.5)


# B9. Ngoại tệ và cổ phiếu nước ngoài


def abroad() -> dict[str, float]:
    spy, buy, sell = year_end("spy"), year_end("usd_mua"), year_end("usd_ban")
    vn, usd = year_end("vn_index"), buy[-1] / sell[0]
    both = spy[-1] / spy[0] * usd
    return {
        "co_phieu_my_usd": spy[-1] / spy[0] - 1,
        "usd": usd - 1,
        "co_phieu_my_vnd": both - 1,
        "moi_nam_vnd": both ** (1 / 5) - 1,
        "vn_index": vn[-1] / vn[0] - 1,
        "usd_nam_2026": buy[-1] / sell[-2] - 1,
        "chenh_mua_ban": sell[-1] / buy[-1] - 1,
        "my_nam_2022_usd": spy[1] / spy[0] - 1,
        "my_nam_2022_vnd": spy[1] / spy[0] * buy[1] / sell[0] - 1,
    }


# B11. Crypto khác


def coins() -> dict[str, float]:
    out = {}
    for name in ("btc_usd", "eth_usd", "sol_usd"):
        x = year_end(name)
        out |= {f"{name}_5_nam": x[-1] / x[0] - 1, f"{name}_2022": x[1] / x[0] - 1}
        out[f"{name}_2026"] = x[-1] / x[-2] - 1
    return out


def algorithmic(leave: float = 100.0) -> list[tuple[float, float, float]]:
    """Mô hình đồ chơi của stablecoin thuật toán, không phải số liệu thật của Terra.

    Có 1.000 đồng U. Mỗi vòng ``leave`` đồng U đổi lấy số L trị giá đúng từng đó USD, vừa in
    ra, rồi bán ngay. Mỗi vòng thị trường cũng bớt tin, nên giá trị của cả đống L giảm 25%.
    Trả về: số U còn lại, tổng giá trị của L, số đồng L đang có.
    """
    owed, value, count = 1000.0, 2000.0, 100.0
    out = [(owed, value, count)]
    while owed > leave and value > leave:
        price = value / count
        count += leave / price
        owed -= leave
        value *= 0.75
        out.append((owed, value, count))
    return out


# B12. Phái sinh


def future(point: float = 1661.39, margin: float = 0.17) -> dict[str, float]:
    """Một hợp đồng tương lai VN30, đơn vị triệu đồng."""
    size = point * 0.1
    r = change(monthly("vn30"))
    return {
        "gia_tri": size,
        "ky_quy": size * margin,
        "don_bay": 1 / margin,
        "vn30_giam_3_phan_tram": 0.03 * size,
        "phan_ky_quy_mat": 0.03 / margin,
        "giam_bao_nhieu_thi_het_coc": margin,
        "thue_moi_chieu_dong": size * 1e6 * margin / 2 * 0.001,
        "thang_te_nhat": float(r.min()),
        "so_thang_giam_qua_17": int((r < -margin).sum()),
    }


def vn30_falls(limit: float = -0.03) -> dict[str, float]:
    """Những phiên VN30 giảm mạnh, từ 24/8/2017 tới 24/12/2026."""
    with (DATA / "tai-ve" / "vn30-theo-ngay.csv").open() as f:
        rows = [(r["ngay"], float(r["vn30"])) for r in csv.DictReader(f)]
    move = {b[0]: b[1] / a[1] - 1 for a, b in zip(rows, rows[1:], strict=False)}
    hard = {day: x for day, x in move.items() if x <= limit}
    this_year = {day: x for day, x in hard.items() if day > "2026"}
    return {
        "so_phien": len(move),
        "phien_giam_manh": len(hard),
        "trong_nam_2026": len(this_year),
        "nang_nhat_2026": min(this_year.values()),
    }


def call_option(price: float, strike: float = 100, fee: float = 5) -> float:
    return max(price - strike, 0) - fee


def warrant(price: float) -> float:
    """Tiền nhận khi CFPT2617 đáo hạn, đồng trên mỗi chứng quyền (đã điều chỉnh theo cổ tức)."""
    return max(price - 76_160, 0) / 14.2225


# B13. Bảo hiểm liên kết đầu tư. Một bảng minh họa công khai, đơn vị triệu đồng.

PAID = [250.0] * 10
FEE = [75, 50, 25, 25, 25, 0, 0, 0, 0, 0]
CASH_HIGH = [0, 228.441, 569.152, 947.737, 1304.096, 1718.224, 2143.313, 2607.838, 3114.246]
CASH_HIGH += [3666.205]
CASH_LOW = [0, 185.391, 476.234, 782.729, 1042.452, 1330.900, 1598.220, 1869.584, 2145.177]
CASH_LOW += [2425.203]


def irr(cash: float, years: int) -> float:
    """Lãi một năm, khi đóng 250 triệu đầu mỗi năm và nhận ``cash`` cuối năm ``years``."""

    def grown(r: float) -> float:
        return sum(250 * (1 + r) ** (years - t) for t in range(years))

    return solve(lambda r: grown(r) - cash, -0.9, 0.5)


def equal_parts(loan: float, rate: float, years: int = 20) -> float:
    """Tháng đầu tiên, khi gốc chia đều và lãi tính trên phần còn nợ."""
    return loan / (12 * years) + loan * rate / 12


def irr_20(last: float) -> float:
    """Đóng 250 triệu đầu mỗi năm trong 10 năm, rút 250 triệu cuối mỗi năm từ năm 11 tới năm 20.

    ``last`` là số tiền còn lại nhận vào cuối năm 20, đã gồm quyền lợi hoàn phí ban đầu.
    """

    def missing(r: float) -> float:
        out = sum(250 * (1 + r) ** (20 - t) for t in range(10))
        back = sum(250 * (1 + r) ** (20 - t) for t in range(11, 21)) + last
        return out - back

    return solve(missing, -0.05, 0.2)


def insurance() -> dict[str, float]:
    return {
        "phi_ban_dau": sum(FEE),
        "hoa_von_nam_neu_9": next(i for i, x in enumerate(CASH_HIGH, 1) if x >= 250 * i),
        "irr_10_nam_neu_9": irr(CASH_HIGH[-1], 10),
        "irr_5_nam_neu_9": irr(CASH_HIGH[4], 5),
        "irr_10_nam_neu_1_3": irr(CASH_LOW[-1], 10),
        "irr_5_nam_neu_1_3": irr(CASH_LOW[4], 5),
        "irr_20_nam_neu_9": irr_20(5365.089),
        "irr_20_nam_neu_1_3": irr_20(579.788),
        "tu_dau_tu_9": sum(250 * 1.09**t for t in range(1, 11)),
        "tiet_kiem_6_8": sum(250 * (1 + SAVING) ** t for t in range(1, 11)),
        "thue_bot_moi_nam_bac_10": 36 * 0.10,
        "thue_bot_moi_nam_bac_20": 36 * 0.20,
    }


# B14. So sánh


def compare() -> dict[str, dict[str, float]]:
    """Từ cuối tháng 12/2021 tới 24/12/2026, theo giá cuối mỗi tháng."""
    out = {}
    for name in ("vn_index", "e1vfvn30", "vang_usd", "btc_usd"):
        price = monthly(name)[-61:]
        top = np.maximum.accumulate(price)
        r = change(price)
        out[name] = {
            "moi_nam": float((price[-1] / price[0]) ** (1 / 5) - 1),
            "dao_dong_nam": float(r.std(ddof=1) * np.sqrt(12)),
            "giam_sau_nhat": float((price / top - 1).min()),
            "nam_kem_nhat": float(change(price[::12]).min()),
            "nam_tot_nhat": float(change(price[::12]).max()),
        }
    return out


def by_year() -> dict[str, np.ndarray]:
    """Lãi lỗ từng năm từ 2022 tới 2026, tính bằng tiền Việt, đã trừ chênh lệch mua bán.

    Phần tử cuối là kết quả nếu mua cuối năm 2021 và giữ một mạch tới 24/12/2026.
    """

    def held(sell: np.ndarray, buy: np.ndarray) -> np.ndarray:
        return np.append(sell[1:] / buy[:-1], sell[-1] / buy[0]) - 1

    usd_in, usd_out = year_end("usd_ban"), year_end("usd_mua")
    index = year_end("vn_index")
    return {
        "tiet_kiem": np.append(SAVING_RATES, np.prod(1 + SAVING_RATES) - 1),
        "vn_index": held(index, index),
        "sjc": held(year_end("sjc_mua"), year_end("sjc_ban")),
        "usd": held(usd_out, usd_in),
        "btc": held(year_end("btc_usd") * usd_out, year_end("btc_usd") * usd_in),
        "co_phieu_my": held(year_end("spy") * usd_out, year_end("spy") * usd_in),
    }


if __name__ == "__main__":
    rates = {f"{y} năm": bond(5, y, 0.07) for y in (1, 3, 5, 10, 30)}
    show("trái phiếu lãi 5%, thị trường đòi 7%", rates)
    show("trái phiếu 10 năm lãi 5%, thị trường đòi 3%", {"giá": bond(5, 10, 0.03)})
    show(
        "lãi cần có để bằng tiết kiệm", {f"{p:.0%}": fair_coupon(p, 60) for p in (0.02, 0.05, 0.1)}
    )
    for n in (1, 20, 100):
        show(f"giữ {n} trái phiếu", bonds_held(n))
        show(f"giữ {n} trái phiếu, có năm xấu", bonds_held(n, together=0.1))
    show("nhà hòa vốn sau 5 năm", {f"vay {r:.0%}": break_even(5, r) for r in (0.10, 0.14)})
    for run in (bond_from_2023, bond_from_2022, abroad, coins, future, insurance):
        show(run.__name__, run())
    for rate in (0.10, 0.14):
        show(f"nhà, vay {rate:.0%}", house(0.0, rate) | {"trả đều": monthly_payment(2000, rate)})
    show("bán nhà sau 5 năm", {f"tăng {g:.0%}": sell_after(5, g) for g in (0, 0.03, 0.05, 0.08)})
    print("\nstablecoin đồ chơi", algorithmic())
    show("chứng quyền", {"đáo hạn ở 45.500": warrant(45_500), "ở 90.000": warrant(90_000)})
    for name, row in compare().items():
        show(name, row)
    for name, row in by_year().items():
        print(f"{name:12}", np.round(100 * row, 1))
    if DAILY.exists():
        show("index_2026", index_2026())
        show("weights", weights())
        show("vn30_falls", vn30_falls())
