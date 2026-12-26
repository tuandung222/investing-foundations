"""Các con số của phần E. Bài giảng, hình vẽ và test cùng lấy số từ đây.

Chạy ``uv run python scripts/tinh_phan_e.py`` để in lại. Mức tiền tính bằng triệu đồng.
Đây là bản tóm tắt để học, không thay cho điều luật: khung thật còn xét nhiều tình tiết khác.
"""

from datetime import date

BANDS = ("6 tháng tới 3 năm", "2 tới 7 năm", "7 tới 15 năm", "12 tới 20 năm, hoặc chung thân")

# Tội lừa đảo: số tiền chiếm đoạt từ mức nào thì sang khung nào.
FRAUD = {
    "hiện hành": (2, 50, 200, 500),  # Điều 174 Bộ luật Hình sự 2015
    "từ 1/3/2027": (5, 100, 400, 1_000),  # Điều 157 Bộ luật Hình sự 2026
}

# Khung tù theo luật hiện hành: (việc làm, năm thấp nhất, năm cao nhất, có chung thân không).
PRISON = (
    ("Dựng sàn giả để lấy tiền\n(lừa đảo, Điều 174)", 0.5, 20, True),
    ("Kinh doanh vàng, ngoại tệ trái phép\n(Điều 206)", 0.5, 20, False),
    ("Chuyển, giữ hộ tiền phạm pháp\n(rửa tiền, Điều 324)", 1, 15, False),
    ("Tổ chức đánh bạc qua mạng\n(Điều 322, khoản 2)", 5, 10, False),
    ("Đánh bạc qua mạng, tức người chơi\n(Điều 321, khoản 2)", 3, 7, False),
    ("Thao túng giá, nội gián\n(Điều 210, 211)", 0.5, 7, False),
    ("Tổ chức đa cấp trái phép\n(Điều 217a)", 0.5, 5, False),
)

# Bốn người cho thuê tài khoản, ba ở Bắc Ninh và một ở TP.HCM:
# (số tài khoản, được hưởng, tiền người khác bị lừa, số năm tù). Mức tiền tính bằng triệu.
LENT_ACCOUNTS = (
    (12, 107, 6_740, 14),
    (21, 76, 2_280, 13),
    (15, 60, 1_550, 12),
    (8, 92, 51 + 88.4, 4),
)


# Bài E3: tên, ngày đỉnh, giá đỉnh, ngày đáy, giá đáy, ngày đóng cửa cao hơn đỉnh cũ (None là chưa).
# Giá đóng cửa, chưa tính cổ tức. S&P 500, Nikkei, bitcoin: Yahoo Finance. VN-Index: DNSE.
CRASHES = (
    ("Nikkei 225, 1989", "1989-12-29", 38_915.87, "2009-03-10", 7_054.98, "2024-02-22"),
    ("VN-Index, 2007 tới 2009", "2007-03-12", 1_171.0, "2009-02-24", 235.5, "2018-03-22"),
    ("S&P 500, 2007 tới 2009", "2007-10-09", 1_565.15, "2009-03-09", 676.53, "2013-03-28"),
    ("S&P 500, COVID", "2020-02-19", 3_386.15, "2020-03-23", 2_237.40, "2020-08-18"),
    ("VN-Index, COVID", "2020-01-22", 991.46, "2020-03-24", 659.21, "2020-11-23"),
    ("VN-Index, 2022", "2022-01-06", 1_528.57, "2022-11-15", 911.90, "2025-07-25"),
    ("VN-Index, 2026", "2026-05-18", 1_927.94, "2026-12-24", 1_571.11, None),
    ("Bitcoin, từ 10/2025", "2025-10-06", 124_753.0, "2026-12-05", 43_018.0, None),
)


def crash(name: str) -> dict[str, float | None]:
    """Mất bao nhiêu phần trăm, và bao nhiêu năm thì về lại đỉnh cũ."""
    _, top_day, top, low_day, low, back = next(c for c in CRASHES if c[0] == name)
    start, bottom = date.fromisoformat(top_day), date.fromisoformat(low_day)
    end = (date.fromisoformat(back) - start).days / 365.25 if back else None
    return {"mat": 1 - low / top, "rot_nam": (bottom - start).days / 365.25, "ve_dinh_nam": end}


def ponzi(growth: float, months: int, start: float = 10) -> float:
    """Số người cần có để người mới đủ nuôi người cũ."""
    return start * (1 + growth) ** months


def buy_more(first: float, more: float, up: float, down: float) -> float:
    """Lãi trên số tiền đã bỏ ra, khi mua thêm lúc đã tăng."""
    return (first * (1 + up) + more) * (1 - down) / (first + more) - 1


def fraud_band(amount: float, law: str) -> str | None:
    """Khung tù nếu chỉ xét số tiền. Trả về None khi dưới ngưỡng."""
    reached = sum(amount >= level for level in FRAUD[law])
    return BANDS[reached - 1] if reached else None


def up_down(bet: float, times: int, win_rate: float = 0.5, payout: float = 0.95) -> float:
    """Lãi trung bình sau nhiều lần đoán lên xuống: đúng thì được payout, sai thì mất hết."""
    return times * bet * (win_rate * payout - (1 - win_rate))


def win_rate_to_break_even(payout: float = 0.95) -> float:
    return 1 / (1 + payout)


if __name__ == "__main__":
    for amount in (3, 10, 60, 300, 800, 2_000):
        print(amount, "triệu:", *(f"{law}: {fraud_band(amount, law)};" for law in FRAUD))
    print(f"100 lần, mỗi lần 1 triệu: {up_down(1, 100):.1f} triệu")
    print(f"cần đoán đúng {win_rate_to_break_even():.1%} mới hòa")
    for _, got, lost, prison in LENT_ACCOUNTS:
        band = fraud_band(lost, "hiện hành")
        print(f"hưởng {got} triệu, người khác mất {lost:.0f} triệu, {prison} năm. Khung: {band}")
    for name, *_ in CRASHES:
        print(name, crash(name))
    print(f"mua thêm 90 triệu ở đỉnh: {buy_more(10, 90, 0.5, 0.3):.1%}")
