"""Dự án H1: theo dõi một danh mục giả lập từ hai file CSV.

Chạy: ``uv run python du-an/h1_danh_muc_ao.py``. Muốn dùng cho mình thì sửa ``so-lenh.csv``
và ``bang-gia.csv`` trong cùng thư mục. Giá trong hai file mẫu là giả định.
"""

import csv
import re
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
START = 100_000_000  # đồng, tiền ảo


def read(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def day(text: str, row: dict) -> date:
    try:
        return date.fromisoformat(text.strip())
    except ValueError:
        raise ValueError(f"ngày phải viết kiểu 2027-01-18: {row}") from None


def number(text: str, row: dict) -> float:
    if re.fullmatch(r"[1-9]\d{0,2}([.,]\d{3})+", text.strip()):
        raise ValueError(f"viết 20100, đừng viết 20.100: {row}")
    try:
        return float(text)
    except ValueError:
        raise ValueError(f"ô này phải là một con số: {row}") from None


def replay(orders: list[dict], prices: list[dict], start: float = START) -> list[dict]:
    """Đi qua từng ngày có giá: làm các lệnh tới ngày đó, rồi định giá mọi thứ đang giữ."""
    price = {(day(p["ngay"], p), p["mon"].strip()): number(p["gia"], p) for p in prices}
    days = sorted({d for d, _ in price})
    todo = sorted(((day(o["ngay"], o), o) for o in orders), key=lambda x: x[0])
    if todo and todo[-1][0] > days[-1]:
        raise ValueError(f"lệnh nằm sau ngày cuối cùng có giá: {todo[-1][1]}")
    cash, hold, out = start, {}, []
    for today in days:
        while todo and todo[0][0] <= today:
            o = todo.pop(0)[1]
            side, item = o["viec"].strip().lower(), o["mon"].strip()
            if side not in ("mua", "bán"):
                raise ValueError(f"cột viec chỉ nhận mua hoặc bán: {o}")
            sign, count = (1 if side == "mua" else -1), number(o["so_luong"], o)
            cash -= sign * count * number(o["gia"], o) + number(o["phi"], o)
            hold[item] = hold.get(item, 0) + sign * count
            if cash < -1 or hold[item] < -1e-9:
                raise ValueError(f"không đủ tiền hoặc không đủ hàng: {o}")
        hold = {m: n for m, n in hold.items() if n > 1e-9}
        for m in hold:
            if (today, m) not in price:
                raise ValueError(f"ngày {today} thiếu giá của {m}")
        value = cash + sum(n * price[today, m] for m, n in hold.items())
        years = (today - days[0]).days / 365
        out.append({"ngay": str(today), "gia_tri": value, "tiet_kiem": start * 1.05**years})
    return out


def odd_prices(orders: list[dict], prices: list[dict], far: float = 0.2) -> list[str]:
    """Lệnh có giá lệch xa bảng giá cùng ngày, thường là do gõ nhầm số 0."""
    table = {(day(p["ngay"], p), p["mon"].strip()): number(p["gia"], p) for p in prices}
    notes = []
    for o in orders:
        paid, seen = number(o["gia"], o), table.get((day(o["ngay"], o), o["mon"].strip()))
        if paid and seen and abs(paid / seen - 1) > far:
            notes.append(f"{o['ngay']} {o['mon']}: lệnh ghi {paid:g}, bảng giá ghi {seen:g}")
    return notes


def worst_fall(values: list[float]) -> float:
    top, worst = values[0], 0.0
    for v in values:
        top = max(top, v)
        worst = min(worst, v / top - 1)
    return worst


if __name__ == "__main__":
    orders, prices = read("so-lenh.csv"), read("bang-gia.csv")
    rows = replay(orders, prices)
    print("ngày         danh mục     gửi 5%/năm")
    for r in rows:
        print(f"{r['ngay']}  {r['gia_tri'] / 1e6:8.2f}  {r['tiet_kiem'] / 1e6:10.2f}  triệu")
    fall = worst_fall([r["gia_tri"] for r in rows])
    print(f"lần giảm sâu nhất: {fall:.1%}")
    for note in odd_prices(orders, prices):
        print("xem lại:", note)
