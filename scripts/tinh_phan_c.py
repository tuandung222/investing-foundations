"""Các phép tính của phần C. Bài giảng, hình vẽ và test cùng lấy số từ đây.

Chạy ``uv run python scripts/tinh_phan_c.py`` để in lại mọi con số. Các hàm của bài C2, C6 và phần
số liệu thật của C1, C4 cần tải dữ liệu trước: ``uv run python scripts/tai_du_lieu.py``.
"""

import csv
import math
from functools import cache
from pathlib import Path

import numpy as np

DOWNLOADED = Path(__file__).resolve().parents[1] / "du-lieu" / "tai-ve"
BAND = 0.07


def read(name: str) -> list[dict[str, str]]:
    with (DOWNLOADED / name).open() as f:
        return list(csv.DictReader(f))


# C1. Mua một cổ phiếu


def tick(price: float) -> int:
    """Bước giá của cổ phiếu trên HOSE, đơn vị đồng."""
    return 10 if price < 10_000 else 50 if price < 50_000 else 100


def limits(reference: int) -> tuple[int, int]:
    """Giá trần và giá sàn, tính bằng đồng. Trần làm tròn xuống, sàn làm tròn lên."""
    high, low = reference * (100 + 7) / 100, reference * (100 - 7) / 100
    return (
        math.floor(high / tick(high) + 1e-9) * tick(high),
        math.ceil(low / tick(low) - 1e-9) * tick(low),
    )


SELL_ORDERS = [(20_000, 300), (20_050, 500), (20_200, 1_000)]
BUY_ORDERS = [(19_950, 400), (19_900, 700), (19_850, 1_500)]


def fill(orders: list[tuple[int, int]], amount: int, limit: float = math.inf) -> list[tuple]:
    """Mua ``amount`` cổ phiếu, ăn dần từ lệnh bán rẻ nhất, không trả quá ``limit``."""
    done = []
    for price, size in sorted(orders):
        if amount == 0 or price > limit:
            break
        done.append((price, min(size, amount)))
        amount -= done[-1][1]
    return done


def average_price(done: list[tuple]) -> float:
    return sum(p * n for p, n in done) / sum(n for _, n in done)


def auction(buys: list[tuple[int, int]], sells: list[tuple[int, int]]) -> dict[int, int]:
    """Khớp định kỳ: ở mỗi mức giá, số cổ phiếu trao tay được là bao nhiêu."""
    return {
        p: min(sum(n for q, n in buys if q >= p), sum(n for q, n in sells if q <= p))
        for p in sorted({q for q, _ in buys + sells})
    }


@cache
def december_value() -> np.ndarray:
    """Giá trị khớp lệnh trung bình một phiên trong tháng 12/2026 của từng mã HOSE, tỷ đồng."""
    return np.array([float(r["gia_tri_mot_phien"]) for r in read("thanh-khoan-thang-12.csv")])


# C2 và C6. Dòng tiền của khối ngoại


@cache
def flow() -> dict[str, np.ndarray]:
    """Từng phiên từ 30/8/2018: mua ròng (tỷ đồng), tỷ trọng, VN-Index hôm đó và hôm sau."""
    # 18 phiên có khối ngoại mua và bán đều bằng 0: nguồn thiếu số, không phải họ nghỉ giao dịch
    rows = [r for r in read("khoi-ngoai-theo-ngay.csv") if float(r["ngoai_mua"]) > 0]
    index = {r["ngay"]: float(r["vn_index"]) for r in read("vn-index-theo-ngay.csv")}
    days, close = list(index), np.array(list(index.values()))
    change = {d: close[i] / close[i - 1] - 1 for i, d in enumerate(days) if i}
    after = dict(zip(days, days[1:], strict=False))
    buy, sell, total = (
        np.array([float(r[k]) for r in rows]) for k in ("ngoai_mua", "ngoai_ban", "ca_san")
    )
    day = [r["ngay"] for r in rows]
    return {
        "ngay": np.array(day),
        "rong": buy - sell,
        "hai_chieu": (buy + sell) / 2,
        "ca_san": total,
        "cung_ngay": np.array([change[d] for d in day]),
        "hom_sau": np.array([change.get(after.get(d, ""), np.nan) for d in day]),
    }


def net_by_year() -> dict[int, float]:
    """Nghìn tỷ đồng, chỉ lấy các năm có đủ dữ liệu từ tháng 1."""
    f = flow()
    year = np.array([int(d[:4]) for d in f["ngay"]])
    return {y: float(f["rong"][year == y].sum() / 1000) for y in range(2019, 2027)}


def net_by_month(year: str = "2026") -> dict[str, float]:
    f = flow()
    month = np.array([d[:7] for d in f["ngay"]])
    return {
        m: float(f["rong"][month == m].sum() / 1000) for m in sorted(set(month)) if m[:4] == year
    }


def foreign_share(year: str) -> float:
    f = flow()
    keep = np.array([d[:4] == year for d in f["ngay"]])
    return float(f["hai_chieu"][keep].sum() / f["ca_san"][keep].sum())


def net_between(first: str, last: str) -> float:
    f = flow()
    keep = (f["ngay"] >= first) & (f["ngay"] <= last)
    return float(f["rong"][keep].sum() / 1000)


def up_days(first: str) -> dict[str, float]:
    """Tỷ lệ phiên VN-Index tăng, tách theo khối ngoại hôm đó mua ròng hay bán ròng."""
    f = flow()
    keep = (f["ngay"] >= first) & ~np.isnan(f["hom_sau"])
    net, same, after = f["rong"][keep], f["cung_ngay"][keep], f["hom_sau"][keep]
    sold = net < 0
    return {
        "so_phien_ban": int(sold.sum()),
        "so_phien_mua": int((~sold).sum()),
        "cung_ngay_ban": float((same[sold] > 0).mean()),
        "cung_ngay_mua": float((same[~sold] > 0).mean()),
        "hom_sau_ban": float((after[sold] > 0).mean()),
        "hom_sau_mua": float((after[~sold] > 0).mean()),
        "nen": float((after > 0).mean()),
        "tuong_quan_cung_ngay": float(np.corrcoef(net, same)[0, 1]),
        "tuong_quan_hom_sau": float(np.corrcoef(net, after)[0, 1]),
    }


def own_account() -> dict[str, float]:
    """Tự doanh năm 2026: mua ròng (nghìn tỷ) và tỷ trọng trong các phiên có số liệu."""
    rows = read("tu-doanh-2026.csv")
    total = {r["ngay"]: float(r["ca_san"]) for r in read("khoi-ngoai-theo-ngay.csv")}
    buy, sell = (np.array([float(r[k]) for r in rows]) for k in ("mua", "ban"))
    return {
        "so_phien": len(rows),
        "rong": float((buy - sell).sum() / 1000),
        "ty_trong": float((buy + sell).sum() / 2 / sum(total[r["ngay"]] for r in rows)),
    }


# C3. Cổ tức, chia tách, phát hành thêm


def reference(
    close: float, cash: float = 0, free: float = 0, bought: float = 0, at: float = 0
) -> float:
    """Giá tham chiếu ngày giao dịch không hưởng quyền, cho mỗi 1 cổ phiếu đang giữ.

    ``free`` là số cổ phiếu được cho thêm, ``bought`` là số được mua thêm với giá ``at``.
    """
    return (close - cash + bought * at) / (1 + free + bought)


# Mã, ngày, giá đóng cửa hôm trước, quyền, giá tham chiếu của sàn. Giá là nghìn đồng.
REAL = (
    ("VNM", "2026-06-26", 58.35, {"cash": 1.85}, 56.5),
    ("HPG", "2026-05-25", 26.34, {"free": 0.10}, 23.95),
    ("VHM", "2026-08-06", 153.0, {"free": 1.0}, 76.5),
    ("MSB", "2026-12-08", 15.9, {"bought": 0.25, "at": 10.0}, 14.7),
    ("SHB", "2026-04-03", 14.86, {"bought": 0.10, "at": 12.5}, 14.65),
    ("MBB", "2026-08-11", 24.25, {"free": 0.15, "bought": 0.10, "at": 10.0}, 20.2),
)


def rights(shares: int = 100) -> dict[str, float]:
    """Ba cách xử lý quyền mua, ví dụ giả định của mục 4. Tiền tính bằng nghìn đồng."""
    new = reference(16.0, bought=0.25, at=10.0)
    right = (new - 10.0) * 0.25  # một cổ phiếu cho một quyền, 4 quyền mua được 1 cổ phiếu mới
    before = 16.0 * shares
    return {
        "truoc": before,
        "gia_moi": new,
        "gia_mot_quyen_mua": right,
        "mua_them": new * shares * 1.25 - 10.0 * shares * 0.25,
        "ban_quyen": new * shares + right * shares,
        "bo_quen": new * shares,
        "mat": new * shares - before,
    }


# C4. Margin và bán khống


def own_ratio(own: float, loan: float, change: float) -> float:
    """Tỷ lệ ký quỹ sau khi cổ phiếu đổi ``change``: phần của mình chia cho tổng tài sản."""
    total = (own + loan) * (1 + change)
    return (total - loan) / total


def call_at(own: float, loan: float, floor: float) -> float:
    """Giá phải giảm bao nhiêu thì tỷ lệ ký quỹ chạm mức ``floor``."""
    return loan / ((1 - floor) * (own + loan)) - 1


def top_up(own: float, loan: float, change: float, floor: float) -> float:
    """Số tiền phải nộp để tỷ lệ về lại đúng ``floor``, khi tiền nộp được dùng trả bớt nợ."""
    total = (own + loan) * (1 + change)
    return loan - (1 - floor) * total


def must_sell(own: float, loan: float, change: float, floor: float) -> float:
    """Không nộp thêm thì phải bán bao nhiêu cổ phiếu để tỷ lệ về lại đúng ``floor``."""
    return top_up(own, loan, change, floor) / floor


@cache
def lowest_2026() -> dict[str, tuple[float, float]]:
    """Mỗi mã có trên HOSE ngày 31/12/2025: mức thấp nhất trong năm và mức cuối, so với đầu năm."""
    price: dict[str, dict[str, float]] = {}
    for r in read("hose-2026-theo-ngay.csv"):
        price.setdefault(r["ma"], {})[r["ngay"]] = float(r["dieu_chinh"])
    out = {}
    for code, p in price.items():
        if "2025-12-31" in p:
            value = np.array([p[d] for d in sorted(p)]) / p["2025-12-31"] - 1
            out[code] = (float(value.min()), float(value[-1]))
    return out


def touched(level: float) -> tuple[int, int, int]:
    """(số mã từng chạm ``level``, trong đó cuối năm đã hơn giá đầu năm, tổng số mã)."""
    low = lowest_2026()
    hit = [last for least, last in low.values() if least <= level]
    return len(hit), sum(last > 0 for last in hit), len(low)


def kos_floor_run() -> dict[str, float]:
    """Chuỗi phiên giảm sàn liên tiếp dài nhất của KOS và giá hai đầu chuỗi."""
    rows = read("kos-2026.csv")
    best, run = [], []
    for before, r in zip(rows, rows[1:], strict=False):
        if r["dong_cua"] == r["gia_san"]:
            run = [*run, r] if run else [before, r]
            best = max(best, run, key=len)
        else:
            run = []
    return {
        "so_phien": len(best) - 1,
        "gia_dau": float(best[0]["dong_cua"]),
        "gia_cuoi": float(best[-1]["dong_cua"]),
        "tu": best[1]["ngay"],
        "den": best[-1]["ngay"],
    }


def short(sold: float, bought_back: float, fee: float = 0) -> float:
    """Lãi của người bán khống một cổ phiếu, so với giá lúc bán."""
    return (sold - bought_back - fee) / sold


# C6. Nâng hạng


def index_at(day: str) -> float:
    return {r["ngay"]: float(r["vn_index"]) for r in read("vn-index-theo-ngay.csv")}[day]


def passive_buying(billion_usd: float, part: float = 1.0, rate: float = 26_150) -> float:
    """Tiền quỹ chỉ số mua, nghìn tỷ đồng, đổi theo giá USD ngân hàng bán ra ngày 24/12/2026."""
    return part * billion_usd * rate / 1000


# C7. Khóa


def public_from(secret: int, base: int = 5, prime: int = 1_000_003) -> int:
    """Hàm một chiều đồ chơi: đi xuôi một bước, đi ngược phải thử lần lượt."""
    return pow(base, secret, prime)


def guess_secret(public: int, base: int = 5, prime: int = 1_000_003) -> tuple[int, int]:
    """Đi ngược bằng cách thử từng số. Trả về (khóa tìm được, số lần thử)."""
    value, secret = 1, 0
    while value != public:
        value, secret = value * base % prime, secret + 1
    return secret, secret + 1


def years_to_guess(bits: int, per_second: float = 1e12) -> float:
    return 2**bits / per_second / (365.25 * 24 * 3600)


if __name__ == "__main__":
    print("C1 trần sàn 20.000:", limits(20_000), "26.300:", limits(26_300))
    print("  mua 1.000 giá nào cũng mua:", fill(SELL_ORDERS, 1_000))
    print("  giá trung bình:", average_price(fill(SELL_ORDERS, 1_000)))
    v = december_value()
    print(f"  {len(v)} mã, giữa {np.median(v):.2f} tỷ, dưới 1 tỷ: {(v < 1).sum()}")
    print(f"  10 mã đầu chiếm {np.sort(v)[-10:].sum() / v.sum():.1%}")
    print("C2", {k: round(x, 1) for k, x in net_by_year().items()})
    print("  tháng", {k: round(x, 1) for k, x in net_by_month().items()})
    print("  tỷ trọng", {y: round(foreign_share(str(y)), 4) for y in range(2019, 2027)})
    for start in ("2018", "2026"):
        print(" ", start, {k: round(x, 3) for k, x in up_days(start).items()})
    print("  tự doanh", own_account())
    for code, day, close, right, on_floor in REAL:
        print("C3", code, day, round(reference(close, **right), 3), on_floor)
    print("  quyền mua", {k: round(x, 2) for k, x in rights().items()})
    for f in (0.35, 0.30):
        fall = call_at(100, 100, f)
        print(f"C4 chạm {f:.0%} khi giá đổi {fall:.1%}, số mã {touched(fall)}")
    for fall in (-0.30, -0.35):
        case = (100, 100, fall)
        print(f"  giảm {fall:.0%}: tỷ lệ {own_ratio(*case):.1%}", end=", ")
        print(f"nộp {top_up(*case, 0.3):.0f} hoặc bán {must_sell(*case, 0.3):.0f}")
    print("  KOS", kos_floor_run())
    print("C6", net_between("2026-01-01", "2026-09-18"), net_between("2026-09-21", "2026-12-24"))
    a, b, c = (index_at(d) for d in ("2025-10-07", "2026-09-18", "2026-12-24"))
    print("  VN-Index", a, b, c, b / a - 1, c / b - 1)
    print("  cả bốn đợt", passive_buying(1.5), passive_buying(2.5))
    print("  đợt đầu", passive_buying(1.5, 0.1), passive_buying(2.5, 0.1))
    print("C7", public_from(271_828), guess_secret(public_from(271_828)), years_to_guess(128))
