"""Dự án H2: một trang HTML so sánh các kênh, làm lại từ đầu mỗi lần chạy.

Chạy: ``uv run python du-an/h2_dashboard.py [file.csv]``, rồi mở ``du-an/ra/dashboard.html``.
File CSV cần cột ``ngay`` và mỗi cột còn lại là giá của một kênh. Không ghi file thì dùng giá
cuối năm có sẵn trong repo.
"""

import csv
import re
import sys
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).parent / "ra" / "dashboard.html"
COLORS = ("#257de0", "#f47230", "#d99a00", "#2a9d6f", "#8a5cc2", "#8a8a8a", "#c2417c", "#5b4636")
JUMP = 2.5  # giá gấp hơn chừng này, hoặc còn dưới một phần chừng này, thì báo


def positive(text: str | None, where: str) -> float:
    if re.fullmatch(r"[1-9]\d{0,2}([.,]\d{3})+", (text or "").strip()):
        raise ValueError(f"{where}: viết 1580, đừng viết 1.580")
    try:
        value = float(text or "")
    except ValueError:
        raise ValueError(f"{where}: ô để trống hoặc không phải là số") from None
    if value <= 0:
        raise ValueError(f"{where}: giá phải lớn hơn 0")
    return value


def load(path: Path) -> tuple[list[date], dict[str, list[float]]]:
    """Đọc CSV. Ô nào không thể là giá thì dừng luôn, không vẽ tiếp."""
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = sorted(csv.DictReader(f), key=lambda r: r["ngay"])
    try:
        days = [date.fromisoformat(r["ngay"].strip()) for r in rows]
    except ValueError:
        raise ValueError("cột ngay phải viết kiểu 2027-01-03") from None
    if len(set(days)) < 2:
        raise ValueError("cần ít nhất hai ngày khác nhau mới so được")
    names = [c for c in rows[0] if c != "ngay"]
    if len(names) > len(COLORS):
        raise ValueError(f"tối đa {len(COLORS)} kênh trên một hình")
    return days, {n: [positive(r[n], f"ngày {r['ngay']}, cột {n}") for r in rows] for n in names}


def from_repo() -> tuple[list[date], dict[str, list[float]]]:
    """Giá cuối năm có sẵn, đổi hết ra tiền Việt, thêm một cột tiết kiệm 5% một năm để so."""
    days, p = load(ROOT / "du-lieu" / "gia-cuoi-nam.csv")
    return days, {
        "VN-Index": p["vn_index"],
        "Vàng SJC": p["sjc_mua"],
        "Bitcoin": [b * u for b, u in zip(p["btc_usd"], p["usd_mua"], strict=True)],
        "USD tiền mặt": p["usd_mua"],
        "Tiết kiệm 5%": [1.05 ** ((d - days[0]).days / 365.25) for d in days],
    }


def check(days: list[date], prices: dict[str, list[float]], today: date) -> list[str]:
    """Những điều phải kiểm trước khi tin một bảng số."""
    notes = []
    if len(set(days)) < len(days):
        notes.append("có ngày bị lặp")
    if days[-1] > today:
        notes.append(f"có ngày nằm ở tương lai: {days[-1]:%d/%m/%Y}")
    if (today - days[-1]).days > 10:
        notes.append(f"số liệu đã cũ {(today - days[-1]).days} ngày")
    for name, p in prices.items():
        for when, a, b in zip(days[1:], p, p[1:], strict=False):
            if max(a / b, b / a) > JUMP:
                notes.append(f"{name}: tới {when:%d/%m/%Y} đổi {b / a - 1:+.0%}, có gõ nhầm không?")
    return notes


def summary(days: list[date], p: list[float]) -> dict[str, float | None]:
    """Dưới một năm thì không quy ra mỗi năm, vì vài tuần lãi quy ra năm là con số vô nghĩa."""
    years, top, worst = (days[-1] - days[0]).days / 365.25, p[0], 0.0
    for v in p:
        top = max(top, v)
        worst = min(worst, v / top - 1)
    each = (p[-1] / p[0]) ** (1 / years) - 1 if years > 0.99 else None
    return {"thanh": 100 * p[-1] / p[0], "moi_nam": each, "roi": worst}


def each_year(s: dict[str, float | None]) -> str:
    return "chưa đủ 1 năm" if s["moi_nam"] is None else f"{s['moi_nam']:+.1%}"


def lines(days: list[date], prices: dict[str, list[float]], w: int = 640, h: int = 280) -> str:
    """Mọi kênh cùng bắt đầu từ 100, vẽ bằng SVG, không cần thư viện nào."""
    first, span = days[0], (days[-1] - days[0]).days
    level = {n: [100 * v / p[0] for v in p] for n, p in prices.items()}
    top = max(max(v) for v in level.values())
    parts = [f'<svg viewBox="0 0 {w + 130} {h + 20}" role="img" aria-label="So sánh các kênh">']
    for i, (name, values) in enumerate(level.items()):
        xy = [
            f"{w * (d - first).days / span:.1f},{h - (h - 20) * v / top:.1f}"
            for d, v in zip(days, values, strict=True)
        ]
        color = COLORS[i % len(COLORS)]
        parts.append(f'<polyline points="{" ".join(xy)}" fill="none" stroke="{color}" />')
        parts.append(f'<circle cx="{w + 14}" cy="{20 + 22 * i}" r="5" fill="{color}" />')
        parts.append(f'<text x="{w + 26}" y="{25 + 22 * i}">{escape(name)}</text>')
    return "".join(parts) + "</svg>"


def page(days: list[date], prices: dict[str, list[float]], today: date) -> str:
    rows = ""
    for name, p in prices.items():
        s = summary(days, p)
        rows += (
            f"<tr><td>{escape(name)}</td><td>{s['thanh']:.0f}</td>"
            f"<td>{each_year(s)}</td><td>{s['roi']:.0%}</td></tr>"
        )
    notes = "".join(f"<li>{escape(x)}</li>" for x in check(days, prices, today)) or "<li>ổn</li>"
    style = (
        "body{font:16px/1.5 sans-serif;max-width:820px;margin:2rem auto;padding:0 1rem}"
        "polyline{stroke-width:2.5}td,th{padding:.3rem .8rem;text-align:right}"
        "td:first-child,th:first-child{text-align:left}svg{width:100%}"
    )
    return (
        f'<!doctype html><html lang="vi"><meta charset="utf-8"><title>Các kênh</title>'
        f"<style>{style}</style><h1>Các kênh, từ {days[0]:%d/%m/%Y} tới {days[-1]:%d/%m/%Y}</h1>"
        f"{lines(days, prices)}<table><tr><th>Kênh</th><th>100 đồng thành</th><th>Mỗi năm</th>"
        f"<th>Lần rơi sâu nhất</th></tr>{rows}</table><h2>Kiểm tra dữ liệu</h2><ul>{notes}</ul>"
        f"<p>Làm lúc {today:%d/%m/%Y}. Chỉ để học, không phải lời khuyên mua bán.</p></html>"
    )


if __name__ == "__main__":
    days, prices = load(Path(sys.argv[1])) if len(sys.argv) > 1 else from_repo()
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page(days, prices, date.today()), encoding="utf-8")
    for name, p in prices.items():
        s = summary(days, p)
        print(f"{name:13} 100 -> {s['thanh']:4.0f}   mỗi năm {each_year(s):13} rơi {s['roi']:5.0%}")
    for note in check(days, prices, date.today()):
        print("kiểm tra:", note)
    print("đã ghi", OUT)
