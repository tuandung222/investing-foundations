"""Số trong bài phải tính lại được từ dữ liệu, code trong bài phải chạy, bài nào cũng đủ khuôn."""

import contextlib
import csv
import io
import re
from math import atanh, log, tanh
from pathlib import Path

import numpy as np
import pytest
import thi_nghiem as tn
import tinh_phan_a as pa
import tinh_phan_b as pb
import tinh_phan_c as pc
import tinh_phan_d as pd_
import tinh_phan_e as pe
import tinh_phan_g as pg

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
LESSONS = [DOCS / "index.md", *sorted(DOCS.glob("[a-h]-*/*.md"))]
EXTRA = sorted((DOCS / "phu-luc").glob("*.md"))
PAGES = [
    *LESSONS,
    *EXTRA,
    DOCS / "nguon-so-lieu.md",
    DOCS / "phap-ly.md",
    DOCS / "muc-luc.md",
    ROOT / "README.X.md",
]


needs_prices = pytest.mark.skipif(
    not (ROOT / "du-lieu" / "tai-ve" / "gia-nuoc-ngoai-cuoi-nam.csv").exists(),
    reason="chưa tải đủ dữ liệu giá: uv run python scripts/tai_du_lieu.py --yahoo",
)


def column(file: str, name: str) -> list[float]:
    return [float(r[name]) for r in csv.DictReader((ROOT / "du-lieu" / file).open())]


def number(x: float, digits: int) -> str:
    return f"{abs(x):.{digits}f}".replace(".", ",")


def signed(x: float, digits: int = 0) -> str:
    text = f"{abs(x):.{digits}f}".replace(".", "{,}")
    return f"${'-' if x < 0 else '+'}{text}\\%$"


VN = column("gia-cuoi-nam.csv", "vn_index")
BUY, SELL = column("gia-cuoi-nam.csv", "sjc_mua"), column("gia-cuoi-nam.csv", "sjc_ban")
BTC = column("gia-cuoi-nam.csv", "btc_usd")
# Bitcoin tính ra tiền Việt: mua USD giá ngân hàng bán ra, đổi lại giá ngân hàng mua vào.
BTC_BUY = [a * b for a, b in zip(BTC, column("gia-cuoi-nam.csv", "usd_mua"), strict=True)]
BTC_SELL = [a * b for a, b in zip(BTC, column("gia-cuoi-nam.csv", "usd_ban"), strict=True)]
CPI = dict(
    zip(column("lam-phat.csv", "nam"), column("lam-phat.csv", "phan_tram"), strict=True)
)  # % mỗi năm


def test_bai_0_bang_mot_nam():
    text = LESSONS[0].read_text()
    for name, now, before in (
        ("B", VN[-1], VN[-2]),
        ("C", BUY[-1], SELL[-2]),
        ("D", BTC_BUY[-1], BTC_SELL[-2]),
    ):
        row = next(x for x in text.splitlines() if x.startswith(f"| {name} |"))
        assert f"{number(100 * now / before, 1)} triệu" in row
        assert signed(100 * (now / before - 1), 1) in row


def test_bai_0_bang_tung_nam_va_nam_nam():
    text = LESSONS[0].read_text()
    for name, buy, sell in (
        ("Cổ phiếu (VN", VN, VN),
        ("Vàng", SELL, BUY),
        ("Bitcoin", BTC_SELL, BTC_BUY),
    ):
        row = next(x for x in text.splitlines() if x.startswith(f"| {name}") and "%$" in x)
        years = [100 * (b / a - 1) for a, b in zip(buy, sell[1:], strict=False)]
        assert [c.strip() for c in row.split("|")[2:-1]] == [signed(y) for y in years]
    for name, value in (
        ("Cổ phiếu, theo", VN[-1] / VN[0]),
        ("Vàng miếng SJC", BUY[-1] / SELL[0]),
        ("Bitcoin", BTC_BUY[-1] / BTC_SELL[0]),
    ):
        assert re.search(rf"\| {name}.*\| {100 * value:.0f} triệu \|", text)
    assert round(100 * 1.05**5) == 128
    from_2022 = (BTC_BUY[-1] / BTC_SELL[1], BUY[-1] / SELL[1], VN[-1] / VN[1], 1.05**4)
    assert [round(100 * x) for x in from_2022] == [308, 196, 156, 122]


def test_bai_a1_pho_va_lai_thuc():
    assert round(2000 / 1.04) == 1923
    assert round(2000 * 1.052 / 1.04) == 2023
    assert 100 * (1 - 1 / 1.04) == pytest.approx(3.8, abs=0.05)
    assert 100 * (1.052 / 1.04 - 1) == pytest.approx(1.15, abs=0.01)
    assert 100 * (1.052 / 1.0294 - 1) == pytest.approx(2.3, abs=0.12)


def test_bai_a1_bang_suc_mua():
    text = (DOCS / "a-nen-tang" / "01-lam-phat.md").read_text()
    for rate in (3, 5, 10):
        cells = " | ".join(f"{100 / (1 + rate / 100) ** n:.0f} triệu" for n in (5, 10, 20))
        assert f"| Lạm phát {rate}% một năm | {cells} |" in text


def test_bai_a1_quy_tac_72():
    for rate in (4, 6, 10):
        assert log(2) / log(1 + rate / 100) == pytest.approx(72 / rate, rel=0.03)


def test_bai_a1_cpi_nhieu_nam():
    ten_years = five_years = 1.0
    for year in range(2017, 2026):
        ten_years *= 1 + CPI[year] / 100
    for rate in column("cpi-tu-cuoi-nam-truoc.csv", "phan_tram"):
        five_years *= 1 + rate / 100
    assert round(100 * ten_years) == 132
    assert round(100 * five_years) == 119


@pytest.mark.parametrize("page", [*LESSONS, *EXTRA], ids=lambda p: p.stem)
def test_code_trong_bai_chay_duoc(page):
    for block in re.findall(r"^```python\n(.*?)^```", page.read_text(), re.S | re.M):
        if "du-lieu/tai-ve" in block and not tn.DATA.exists():
            pytest.skip("chưa tải dữ liệu giá: uv run python scripts/tai_du_lieu.py")
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(block, str(page), "exec"), {})


@pytest.mark.parametrize("page", LESSONS, ids=lambda p: p.stem)
def test_bai_nao_cung_du_khuon(page):
    text = page.read_text()
    for part in ("Học xong bài này", "Liên hệ với data science", "Một câu để góp chuyện"):
        assert part in text
    assert len(re.findall(r"^\*\*Câu \d\.\*\*", text, re.M)) == 3
    assert text.count('??? proof "Đáp án"') >= 3


@pytest.mark.parametrize("page", PAGES, ids=lambda p: p.stem)
def test_van_phong(page):
    text = page.read_text()
    assert "\u2014" not in text
    assert not re.search(r"\btôi\b|\bbịa\b", text, re.I)
    assert not re.search(r"^#+ .*\$", text, re.M)


def test_bai_ve_kenh_dau_tu_phai_co_phap_ly():
    channel_lessons = [DOCS / "index.md", *sorted(DOCS.glob("b-*/*.md"))]
    for page in channel_lessons:
        text = page.read_text()
        assert re.search(r"^## .*Pháp lý ở Việt Nam$", text, re.M), page
        assert "phap-ly.md" in text, page
    assert re.search(r"Tra ngày \d+/\d+/\d{4}", (DOCS / "phap-ly.md").read_text())


def month(name: str) -> list[float]:
    return column("tai-ve/gia-cuoi-thang.csv", name)


def year_end(name: str) -> list[float]:
    """Giá cuối tháng 12 của các năm 2021 tới 2026."""
    rows = list(csv.DictReader((ROOT / "du-lieu" / "tai-ve" / "gia-cuoi-thang.csv").open()))
    return [float(r[name]) for r in rows if r["thang"][5:] == "12" and int(r["thang"][:4]) >= 2021]


def changes(prices: list[float]) -> list[float]:
    return [b / a - 1 for a, b in zip(prices, prices[1:], strict=False)]


def lesson(name: str) -> str:
    return next(DOCS.glob(f"*/{name}.md")).read_text()


def test_bai_a4_rui_ro():
    text = lesson("04-rui-ro")
    assert 100 * 1.05**2 == pytest.approx(110.25) and 100 * 1.5 * 0.6 == pytest.approx(90)
    for loss in (10, 20, 30, 50, 80):
        gain = f"{100 * loss / (100 - loss):.0f}"
        assert f"| $-{loss}\\%$ | {100 - loss} | $+{gain}\\%$ |" in text
    stock = changes(VN)
    mean = sum(stock) / 5
    away = [round(100 * abs(x - mean)) for x in stock]
    assert "| Cách mức $+4\\%$ | " + " | ".join(map(str, away)) + " |" in text
    assert round(sum(100 * abs(x - mean) for x in stock) / 5) == 21
    assert not any(0.01 < x < 0.07 for x in stock)
    gold = [100 * (b / a - 1) for a, b in zip(SELL, BUY[1:], strict=False)]
    # Vàng từng năm ở bài A4 mua giá bán ra đầu năm, bán giá mua vào cuối năm.
    row = " | ".join(signed(x) for x in gold)
    assert f"| Vàng miếng SJC | {row} |" in text
    both = " | ".join(signed((x + 100 * y) / 2) for x, y in zip(gold, stock, strict=True))
    assert f"| Mỗi thứ một nửa | {both} |" in text


@needs_prices
def test_bai_a4_dao_dong_theo_thang():
    text = lesson("04-rui-ro")
    for label, name in (
        ("Vàng thế giới (USD)", "vang_usd"),
        ("VN-Index", "vn_index"),
        ("Bitcoin (USD)", "btc_usd"),
    ):
        r = changes(month(name))
        mean = sum(r) / len(r)
        std = (sum((x - mean) ** 2 for x in r) / (len(r) - 1)) ** 0.5
        assert f"| {label} | {100 * std:.0f}% | {signed(100 * min(r))} |" in text


def test_giam_sau_nhat():
    rows = list(csv.DictReader((ROOT / "du-lieu" / "lan-giam-sau.csv").open()))
    falls = {
        (r["kenh"], r["ngay_dinh"][:7]): 100 * (float(r["gia_day"]) / float(r["gia_dinh"]) - 1)
        for r in rows
    }
    for page, keys in (
        ("04-rui-ro", falls),
        ("10-bitcoin", [k for k in falls if k[0] == "Bitcoin"]),
    ):
        text = lesson(page)
        for key in keys:
            assert signed(falls[key]) in text, (page, key)
    top = float(rows[[r["ngay_dinh"] for r in rows].index("2025-10-06")]["gia_dinh"])
    assert round(100 * (1 - BTC[-1] / top)) == 62 and round(100 * (top / BTC[-1] - 1)) == 165


def test_bai_b1_tiet_kiem():
    text = lesson("01-tiet-kiem")
    assert "khoảng 92.000 đồng" in text and round(100e6 * 0.001 * 11 / 12, -3) == 92_000
    assert 100 * 1.03**2 == pytest.approx(106.09)


@needs_prices
def test_bai_b4_va_b6_so_that():
    b4, b6 = lesson("04-co-phieu"), lesson("06-quy-mo-etf")
    fund, vn30 = year_end("e1vfvn30"), year_end("vn30")
    total = {
        "VN-Index, không tính cổ tức | 105": VN,
        "Chỉ số VN30, không tính cổ tức | 108": vn30,
        "có cổ tức, đã trừ phí quỹ | **118": fund,
    }
    for piece, prices in total.items():
        assert piece in b4
        assert round(100 * prices[-1] / prices[0]) == int(piece[-3:])
    for name, prices in (("Quỹ E1VFVN30", fund), ("Chỉ số VN30", vn30)):
        cells = [*changes(prices), prices[-1] / prices[0] - 1]
        assert f"| {name} | " + " | ".join(signed(100 * x) for x in cells) + " |" in b6
    for fee, name in ((0, "0%"), (0.0065, "0,65%"), (0.01, "1%"), (0.02, "2%")):
        row = next(x for x in b6.splitlines() if x.startswith(f"| {name} |"))
        assert f"{100 * (1.08 - fee) ** 20:.0f} triệu" in row
    assert round(100 * (1 - 1.06**20 / 1.08**20)) == 31


@needs_prices
def test_bai_b6_mua_deu_moi_thang():
    rows = list(csv.DictReader((ROOT / "du-lieu" / "tai-ve" / "gia-cuoi-thang.csv").open()))
    bought = [float(r["vn_index"]) for r in rows if "2022-01" <= r["thang"] <= "2026-11"]
    assert len(bought) == 59
    assert round(sum(VN[-1] / price for price in bought)) == 70


@needs_prices
def test_bai_b7_phan_chenh_vang():
    text = lesson("07-vang")
    for gold, rate, sell in zip(
        year_end("vang_usd"), column("gia-cuoi-nam.csv", "usd_ban"), SELL, strict=True
    ):
        world = gold * 37.5 / 31.1035 * rate / 1e6
        cell = f"{100 * (sell / world - 1):.0f}%"
        assert re.search(rf"\| {number(world, 1)} \| {number(sell, 2)[:-1]}\d? \| \**{cell}", text)
    assert round(100 * (BUY[-1] / SELL[-1] - 1)) == -3
    assert round(100 * (131.5 / 192 - 1)) == -32
    gold, rate = year_end("vang_usd"), column("gia-cuoi-nam.csv", "usd_ban")
    world = [a * b for a, b in zip(gold, rate, strict=True)]
    names = ("Thế giới quy đổi", "Phần chênh trong nước", "Hai giá của tiệm", "**Nhân lại**")
    rows = [next(x for x in text.splitlines() if x.startswith(f"| {n} | $")) for n in names]
    for cell, i in ((2, -2), (3, 0)):  # cột 2 là C, cột 3 là người mua cuối 2021
        parts = (
            world[-1] / world[i],
            (SELL[-1] / world[-1]) / (SELL[i] / world[i]),
            BUY[-1] / SELL[-1],
        )
        for row, part in zip(rows, parts, strict=False):
            assert f"{part:.3f}".replace(".", "{,}") in row.split("|")[cell]
        whole = f"{BUY[-1] / SELL[i]:.3f}".replace(".", "{,}")
        assert whole[:6] in rows[3].split("|")[cell]
    for year, i in ((2025, -2), (2026, -1)):
        row = next(x for x in text.splitlines() if x.startswith(f"| {year} | ") and "mua" in x)
        assert signed(100 * (gold[i] / gold[i - 1] - 1)) in row


@needs_prices
def test_bai_c5_lai_suat():
    text = lesson("05-lai-suat-fed")
    assert 10 / 0.05 == pytest.approx(200) and 10 / 0.08 == pytest.approx(125)
    for year, value in zip(range(2022, 2027), changes(VN), strict=True):
        row = next(x for x in text.splitlines() if x.startswith(f"| {year} |"))
        assert signed(100 * value)[1:-1] in row
    usd = column("gia-cuoi-nam.csv", "usd_ban")
    assert 100 * (usd[-1] / usd[-2] - 1) == pytest.approx(-0.9, abs=0.05)
    assert round(100 * (usd[-1] / usd[0] - 1)) == 14
    rows = list(csv.DictReader((ROOT / "du-lieu" / "tai-ve" / "vn-index-theo-ngay.csv").open()))
    price = {r["ngay"][-2:]: float(r["vn_index"]) for r in rows if r["ngay"] >= "2026-12"}
    for before, day in (("07", "08"), ("08", "09"), ("09", "10")):
        row = next(x for x in text.splitlines() if x.startswith(f"| {int(day)}/12"))
        change = 100 * (price[day] / price[before] - 1)
        assert f"{abs(change):.1f}".replace(".", "{,}") in row
        assert f"{price[day]:,.0f}".replace(",", ".") in row


def test_bai_f1_tu_dien():
    text = lesson("01-tu-dien")
    assert number(100 * 20 / VN[-1], 1) == "1,3" and "1,3" in text.replace("{,}", ",")
    assert round(100 * (1.05**12 - 1)) == 80 and round(100 * (1.03**12 - 1)) == 43


def test_duong_nhanh_noi_lien_nhau():
    """Bài nào trong đường nhanh cũng ghi đúng thứ tự và trỏ sang bài kế tiếp."""
    path = [
        "index.md",
        "a-nen-tang/01-lam-phat.md",
        "a-nen-tang/04-rui-ro.md",
        "b-cac-kenh/01-tiet-kiem.md",
        "b-cac-kenh/04-co-phieu.md",
        "b-cac-kenh/06-quy-mo-etf.md",
        "b-cac-kenh/07-vang.md",
        "b-cac-kenh/10-bitcoin.md",
        "c-thi-truong/05-lai-suat-fed.md",
        "f-theo-kip/01-tu-dien.md",
    ]
    nav = (ROOT / "mkdocs.yml").read_text()
    assert [nav.index(p) for p in path] == sorted(nav.index(p) for p in path)
    for i, name in enumerate(path):
        text = (DOCS / name).read_text()
        assert f"bài {i + 1} trong 10" in text, name
        if i + 1 < len(path):
            footer = text.rsplit("\n---\n", 1)[1]
            assert path[i + 1].split("/")[-1] in footer, name


def plain(name: str) -> str:
    """Nội dung bài, bỏ chữ đậm và đổi {,} thành dấu phẩy để dễ so số."""
    return lesson(name).replace("**", "").replace("{,}", ",")


def pct(x: float, digits: int = 0) -> str:
    sign = "−" if x < 0 else "+"
    return f"{sign}{number(100 * x, digits)}%"


@needs_prices
def test_bai_g1_chi_phi_cua_cai_sai():
    text = plain("01-ban-do")
    a, b = 97 - 3 * 10, 89 - 1 * 10
    assert (a, b, b - a) == (67, 79, 12)
    assert f"| Còn lại | {a} triệu | {b} triệu |" in text
    assert "$89+2=91$" in text
    assert number(100 / 11, 1) == "9,1" and "9,1" in text
    assert round(100 * 3.6 / 8.9) == 40
    assert 97 - 3 * 3 == 88 and 89 - 3 == 86 and "$97-3\\times3=88$" in text
    d = tn.forecast()
    assert number(100 * d["dung_chieu"], 1) in text and number(100 * d["luon_doan_tang"], 1) in text


@needs_prices
def test_bai_g2_du_lieu_gia():
    text = plain("02-du-lieu-gia")
    vic = {r["ngay"]: r for r in tn.rows("vic-2025.csv")}
    for day in ("2025-12-03", "2025-12-04", "2025-12-05", "2025-12-08"):
        raw, real = (float(vic[day][c]) * 1000 for c in ("gia_tren_san", "gia_dieu_chinh"))
        row = f"| {int(day[-2:])}/12/2025 | {raw:,.0f} | {real:,.0f} |".replace(",", ".")
        assert row in text
    assert 142.8 / (267 / 2) - 1 == pytest.approx(0.07, abs=0.001) and 142.8 * 20 == 2856
    d = tn.vic_2025()
    assert f"| {100 * d['gia_tren_san']:.0f}% | {100 * d['gia_dieu_chinh']:.0f}% |" in text
    noise = (d["gia_tren_san_dao_dong"], d["gia_dieu_chinh_dao_dong"])
    assert " | ".join(f"{number(100 * x, 1)}%" for x in noise) in text
    d = tn.splits()
    assert f"{d['lan']} lần, ở {d['ma']} mã" in text and f"{d['roi_gia']} lần" in text
    assert d["that_su_qua_bien_do"] == 0 and f"tăng | {d['roi_gia_ma_that_ra_tang']} lần" in text
    d = tn.fat_tails()
    assert f"{d['so_phien']:,}".replace(",", ".") in text
    assert number(100 * d["do_lech_chuan"], 2) == "1,22"
    assert f"| {d['ly_thuyet_3']:.0f} ngày | {d['qua_3']} ngày |" in text
    assert f"| {number(d['ly_thuyet_4'], 2)} ngày | {d['qua_4']} ngày |" in text
    assert round(1 / 0.00006334 / 250) == 63
    price, day, r = tn.vn_index()
    for year in range(2018, 2027):
        row = next(x for x in text.splitlines() if x.startswith(f"| {year} |"))
        cell = float(row.split("|")[2].strip(" %").replace(",", "."))
        assert 100 * r[[d[:4] == str(year) for d in day]].std() == pytest.approx(cell, abs=0.05)
    for years, low, high in ((("2018", "2019"), "878", "1.204"), (("2026",), "1.571", "1.928")):
        part = price[1:][[d[:4] in years for d in day]]
        assert f"{part.min():,.0f}".replace(",", ".") == low and low in text
        assert f"{part.max():,.0f}".replace(",", ".") == high and high in text
    move = [
        float(x["gia_dong_cua"]) / float(x["gia_tham_chieu"]) - 1
        for x in tn.rows("hose-ngay-2026-03-09.csv")
    ]
    assert len(move) == 403 and "Trong 403 mã" in text
    assert f"| Giảm | {sum(x < 0 for x in move)} |" in text
    assert f"| Tăng | {sum(x > 0 for x in move)} |" in text
    assert f"| Đứng giá | {sum(x == 0 for x in move)} |" in text
    assert f"{sum(x <= -0.065 for x in move)} trên 403" in plain("06-backtest")
    floor = [x["gia_dong_cua"] == x["gia_san"] for x in tn.rows("hose-ngay-2026-03-09.csv")]
    assert f"{sum(floor)} mã đóng cửa đúng giá sàn" in plain("06-backtest")
    assert f"{sum(x < 0 for x in move)} trong 403" in plain("04-du-bao-gia")
    assert number(100 * r[list(day).index("2026-03-09")], 1) == "6,5"


@needs_prices
def test_bai_g3_nguoi_con_song():
    text = plain("03-nguon-du-lieu")
    d = tn.survivors()
    for label, key in (
        ("Còn trên HOSE", "con_lai"),
        ("Đã rời HOSE", "da_roi"),
        ("Tất cả", "tat_ca"),
    ):
        cells = f"| {label} | {d[key]} | {pct(d[key + '_tb'], 1)} | {pct(d[key + '_giua'], 1)} |"
        assert cells in text
    assert number(100 * (d["con_lai_tb"] - d["tat_ca_tb"]), 1) == "5,5" and "5,5 điểm" in text
    assert number(100 * (VN[-1] / VN[0] - 1), 1) == "4,9" and "tăng 4,9%" in text
    table = tn.rows("hose-cuoi-2021.csv")
    up = sum(float(r["gia_dieu_chinh_cuoi"]) > float(r["gia_dieu_chinh_2021"]) for r in table)
    assert f"chỉ có {up} mã tăng giá" in text
    assert f"{sum(r['ngay_cuoi'] != '2026-12-24' for r in table)} trong 48 mã không có giá" in text
    assert f"{sum(r['san_cuoi'] == 'UPCOM' for r in table)} trong 48 mã chuyển sang" in text
    assert round(404 * (1 + d["tat_ca_tb"])) == 324 and "khoảng 324 triệu" in text


@needs_prices
def test_bai_g4_du_bao_gia():
    text = plain("04-du-bao-gia")
    d, coin, rule = tn.forecast(), tn.random_walk(), tn.follow_yesterday()
    assert f"{d['so_phien']:,}".replace(",", ".") == "1.489"
    assert number(d["r2_gia"], 3) == number(d["r2_gia_chep"], 3) == "0,995" and "0,995" in text
    assert number(coin["r2_gia"], 3) in text
    assert f"{number(100 * d['sai_chep'], 2)}% một ngày" in text
    assert f"chừng {d['rmse_chep']:.0f} điểm" in text
    assert f"chừng {d['rmse_trung_binh']:.0f} điểm" in text
    assert round(d["gia_trung_binh"], -1) == 1360 and "1.360" in text
    assert f"| R² trên lợi suất | −{number(d['r2_loi_suat'], 3)} |" in text
    assert number(1 - (17 / 246) ** 2, 3) == "0,995" and round(0.996**543, 2) == 0.11
    assert f"{number(100 * d['dung_chieu'], 1)}% | {number(100 * d['luon_doan_tang'], 1)}%" in text
    for key in ("vn_index", "chua_phi", "sau_phi"):
        assert f"| {int(100 * (1 + rule[key]) + 0.5)} triệu |" in text
    assert pct(rule["sau_ngay_tang"], 2) in text and pct(rule["sau_ngay_giam"], 2) in text
    assert number(rule["tu_tuong_quan"], 3) in text and number(rule["nguong"], 3) in text
    assert number(rule["nguong_noi"], 2) == "0,06" and "±0,06" in text
    for year, shown in (("2020", "0,15"), ("2025", "0,19"), ("2024", "−0,07")):
        assert number(rule[f"rieng_{year}"], 2) == shown.strip("−") and shown in text
    assert f"{rule['lan_mua_ban']:,}".replace(",", ".") in text
    assert number(100 * log(1 + rule["chua_phi"]) / (rule["lan_mua_ban"] / 2), 2) == "0,18"
    for n, shown in ((1, 51), (100, 54), (10_000, 98)):
        assert round(100 * tn.small_edge()[f"tung_{n}"]) == shown


@needs_prices
def test_bai_g5_dao_dong():
    text = plain("05-dao-dong")
    d, big, line = tn.volatility(), tn.big_days(), tn.one_percent_line()
    assert d["doan"] == 115 and f"{big['ngay_dong']} |" in text
    assert number(100 * big["hom_sau_ngay_dong"], 1) == "1,5"
    assert number(100 * big["hom_sau_ngay_em"], 1) == "0,7"
    assert f"{100 * big['tang_sau_ngay_dong']:.0f}% số ngày" in text
    assert f"{100 * big['tang_sau_ngay_em']:.0f}% số ngày" in text
    assert f"| {number(d['tuong_quan_dao_dong'], 2)} |" in text
    assert number(d["tuong_quan_chieu"], 2) == "0,01" and d["tuong_quan_chieu"] < 0
    for label, key in (("Êm nhất", "em"), ("Ở giữa", "vua"), ("Động nhất", "dong")):
        pair = (number(d[f"{key}_truoc"], 2), number(d[f"{key}_sau"], 2))
        assert f"| {label} | {pair[0]}% | {pair[1]}% |" in text
    assert f"{number(d['he_so_goc'], 2)}+{number(d['he_so_doc'], 2)}" in text
    assert number(d["ewma_sai"], 3) in text and f"−{number(d['ewma_r2'], 2)}" in text
    assert 0.74 + 0.31 * 2 == pytest.approx(1.36) and round(0.74 + 0.31 * 0.5, 2) in (0.89, 0.9)
    results = text.split("| Cách | Sai trung bình")[1]
    for label, key in (("2. Chép", "chep"), ("3. Trộn", "tron")):
        row = next(x for x in results.splitlines() if x.startswith(f"| {label}"))
        # 0,3785 làm tròn thành 0,379 hay 0,378 đều được
        assert float(row.split("|")[2].replace(",", ".")) == pytest.approx(
            d[f"{key}_sai"], abs=6e-4
        )
        assert number(d[f"{key}_r2"], 2) in row
    assert number(d["hang_so_sai"], 3) in text and number(d["muc_chung"], 1) == "1,1"
    for key in ("dao_dong_thap", "dao_dong_cao", "chieu_thap", "chieu_cao"):
        assert number(d[key], 2) in text
    assert (round(line["du_kien"]), line["hang_so"], line["ewma"]) == (15, 43, 37)
    price, day, r = tn.vn_index()
    row = next(x for x in text.splitlines() if x.startswith("| −6,7%"))
    start = list(day).index("2025-04-03")
    assert [c.strip() for c in row.strip("| ").split("|")] == [
        pct(x, 1) for x in r[start : start + 6]
    ]


@needs_prices
def test_bai_g6_backtest():
    text = plain("06-backtest")
    d = tn.one_line_bug()
    for key in ("nhin_truoc", "dung", "dung_sau_phi", "vn_index"):
        assert f"| {100 * d[key]:.0f}% |" in text
    late = (100 * d["cham_them_mot_phien"], 100 * d["cham_sau_phi"])
    assert f"{late[0]:.0f}% trước phí, và {late[1]:.0f}% sau phí" in text
    assert f"mua {d['lan_mua']} lần" in text and round(213 * 0.996**75) in (157, 158)
    before, after, index_before, index_after = tn.coins()
    k = before.argmax()
    assert f"| {pct(before[k])} | {pct(after[k])} |" in text
    assert f"| VN-Index | {pct(index_before)} | {pct(index_after)} |" in text
    assert f"thứ {(after > after[k]).sum() + 1} trên 200" in text
    d = tn.coins_repeated()
    assert (pct(d["may_nhat"]), pct(d["may_nhat_sau_do"])) == ("+64%", "+19%")
    assert pct(d["trung_binh_sau_do"]) == "+19%"
    d = tn.grid_search()
    assert (d["so_bo"], d["ngan"], d["dai"]) == (278, 30, 140)
    assert f"| {pct(d['truoc'])} | {pct(d['sau'])} |" in text
    assert f"| VN-Index | {pct(d['vn_index_truoc'])} | {pct(d['vn_index_sau'])} |" in text
    assert f"hạng {d['hang']} trên {d['so_bo']}" in text
    assert round(100 * (1 - 0.95**14)) == 51 and 1 - 0.95**200 > 0.9999
    s = tn.coin_sharpe()
    assert [number(s[x], 2) for x in ("vn_index_truoc", "xu_sau")] == ["0,14", "0,03"]
    assert number(s["xu_truoc"], 1) == "1,3"
    assert round(100 * (0.9902 * 0.9904 - 1), 1) == -1.9 and round(102 * 1.0297 - 100, 1) == 5.0


def test_phan_g_noi_lien_nhau():
    pages = sorted((DOCS / "g-bai-toan").glob("*.md"))
    nav = (ROOT / "mkdocs.yml").read_text()
    assert [nav.index(p.name) for p in pages] == sorted(nav.index(p.name) for p in pages)
    for i, page in enumerate(pages):
        text = page.read_text()
        assert f"bài {i + 1} trong {len(pages)}" in text
        if i + 1 < len(pages):
            assert pages[i + 1].name in text.rsplit("\n---\n", 1)[1]


def test_phan_a_noi_lien_nhau():
    """A1 và A4 còn thuộc đường nhanh nên ghi cách khác, nhưng vẫn phải trỏ sang bài kế tiếp."""
    pages = sorted((DOCS / "a-nen-tang").glob("*.md"))
    assert len(pages) == 6
    nav = (ROOT / "mkdocs.yml").read_text()
    for i, page in enumerate(pages):
        text = page.read_text()
        assert page.name in nav
        assert f"bài {i + 1} trong 6" in text or "Đường nhanh:" in text, page
        if i + 1 < len(pages):
            assert pages[i + 1].name in text.rsplit("\n---\n", 1)[1], page


def test_bai_a2_lai_kep():
    text = plain("02-lai-kep")
    for n in (1, 5, 10, 20, 30):
        take, keep = 100 + 7 * n, round(100 * 1.07**n)
        assert f"| {n} năm | {take} | {keep} | {keep - take} |" in text
    assert f"thêm {100 * 1.07**30 - 100 * 1.07**20:.0f} triệu" in text
    high, low = pa.save_each_year(0.07), pa.save_each_year(0.05)

    def dots(x: float) -> str:
        return f"{x:,.0f}".replace(",", ".")

    assert f"| M | 240 triệu | {dots(high['m_60'])} triệu | {dots(low['m_60'])} triệu" in text
    assert f"| N | 600 triệu | {dots(high['n_60'])} triệu | {dots(low['n_60'])} triệu" in text
    assert f"bằng {high['m_60'] / 1.03**35:.0f} triệu bây giờ" in text
    five = {
        "Vàng miếng SJC": BUY[-1] / SELL[0],
        "Tiết kiệm, giả sử 5% mỗi năm": 1.05**5,
        "Bitcoin": BTC_BUY[-1] / BTC_SELL[0],
        "Cổ phiếu, theo VN-Index, chưa tính cổ tức": VN[-1] / VN[0],
    }
    for label, x in five.items():
        cagr = number(100 * (x ** (1 / 5) - 1), 1)
        assert f"| {label} | {100 * x:.0f} triệu | {cagr}% |" in text
    assert f"tính chính xác thì là {number(100 * pa.flat_loan(0.01), 1)}%" in text.lower()
    assert round(100 * pa.flat_loan(0.024), 1) == 49.5
    assert round(12 * 3.99, 1) == 47.9 and round(0.3 * 365, 1) == 109.5
    owed = range(1, 13)
    assert sum(owed) / 12 == 6.5
    assert f"={number(0.01 * sum(owed), 2)}$ triệu |" in text
    assert f"{number(0.015 * sum(owed), 2)} triệu" in text
    assert f"{number(100 * (1.5**0.2 - 1), 1)}%" in text
    assert round(100 * 0.95**12) == 54


def test_bai_a3_gia_tri_hien_tai():
    text = plain("03-gia-tri-hien-tai")
    for n in (1, 5, 10, 20):
        row = " | ".join(f"{100 / (1 + r) ** n:.0f}" for r in (0.05, 0.07, 0.10))
        assert f"| {n} năm | {row} |" in text
    phone = pa.phone()
    assert f"| Cộng | 24 triệu | {number(phone['gop'], 2)} |" in text
    for k in (1, 2, 12):
        assert f"| {k} | 2 triệu | {number(2 / (1 + pa.SAVING / 12) ** k, 3)} |" in text
    assert f"{number(phone['phan_tram'], 1)}% giá món hàng" in text
    assert round(1000 * (phone["gop"] - 23), -1) == 140
    many = pa.twenty_years()
    for rate in (5, 7, 10):
        assert f"| {rate}% | {many[f'lai_{rate}%']:.0f} triệu |" in text
    assert f"| {number(100 * many['lai_hoa_von'], 2)}% | 100 triệu | hòa |" in text
    for k in (1, 10, 20):
        assert f"{number(10 / 1.07**k, 1)}$ triệu" in lesson("03-gia-tri-hien-tai").replace(
            "{,}", ","
        )
    first = pa.solve(lambda r: sum(20 * (1 + r) ** (20 - k) for k in range(10)) - 400, 1e-6, 0.5)
    assert f"IRR khoảng {number(100 * first, 1)}%" in text
    assert f"IRR khoảng {number(100 * (2 ** (1 / 20) - 1), 1)}%" in text
    assert f"{number(52 / 1.068, 1)}$ triệu" in text
    assert f"{number(pa.present(1, 5, 0.10), 1)} triệu" in text


@needs_prices
def test_bai_a5_giua_cac_kenh():
    text = plain("05-da-dang-hoa")
    d = pa.together()
    for corr, label in ((1, "$+1$"), (0.5, "$+0,5$"), (0, "$0$")):
        assert f"| {label} |" in text
        assert f"| {pa.two_assets(corr):.3g}% |".replace(".", ",") in text
    for label, sd, fall in (
        ("VN-Index", "dao_dong_cp", "giam_cp"),
        ("Vàng thế giới (USD)", "dao_dong_vang", "giam_vang"),
        ("Nửa này nửa kia", "dao_dong_nua", "giam_nua"),
    ):
        assert f"| {label} | {number(100 * d[sd], 1)}% | {signed(100 * d[fall])} |" in text
    assert f"tương quan giữa chúng chỉ là {number(d['cp_vang'], 2)}" in text
    assert f"tới hết 2021: {number(d['cp_vang_truoc_2022'], 2)}" in text
    assert f"tới nay: {number(d['cp_vang_tu_2022'], 2)}" in text
    for corr, n in ((d["cp_vang_truoc_2022"], 52), (d["cp_vang_tu_2022"], 60)):
        low, high = (tanh(atanh(corr) + s * 1.96 / (n - 3) ** 0.5) for s in (-1, 1))
        assert f"từ ${low:.2f}$ tới ${high:.2f}$".replace(".", ",") in text
    assert f"Trong {d['so_thang']} tháng đó, có {d['thang_cp_roi_manh']} tháng" in text
    assert f"tăng trong {d['vang_tang_luc_do']} tháng, giảm trong 5 tháng" in text
    assert f"vàng mất {number(100 * d['vang_te_nhat_luc_do'], 1)}%" in text
    stock, gold = 50 * VN[-1] / VN[0], 50 * BUY[-1] / SELL[0]
    assert f"khoảng {stock:.0f} và {gold:.0f} triệu" in text
    assert f"vàng đã chiếm {100 * gold / (stock + gold):.0f}%" in text


@pytest.mark.skipif(not pa.MONTHLY.exists(), reason="chưa tải dữ liệu giá")
def test_bai_a5_chon_co_phieu():
    text = plain("05-da-dang-hoa")
    d = pa.pick_stocks()
    for n in (1, 5, 20, 50, 404):
        row = next(x for x in text.splitlines() if x.startswith(f"| {n} |") or f"cả {n} |" in x)
        for key in ("kem_may", "giua", "may_man"):
            assert signed(100 * d[n][key]) in row, (n, key)
    assert round(100 * d[1]["mat_hon_nua"]) == 40 and round(100 * d[5]["mat_hon_nua"]) == 13
    assert 0 < d[20]["mat_hon_nua"] < 0.01 and d[50]["mat_hon_nua"] < 0.001
    swing = " | ".join(f"{number(100 * d[n]['dao_dong'], 1)}%" for n in (1, 5, 20, 50, 404))
    assert f"| Một tháng thường lệch khoảng | {swing} |" in text
    assert d[20]["lo"] > 0.9
    alone = number(100 * d[1]["dao_dong"] / 20**0.5, 1)
    assert f"xuống còn khoảng {alone}%" in text
    bank = pa.banks()
    every = number(bank["tat_ca_tuong_quan"], 2)
    assert f"giữa hai mã bất kỳ ở đây là {every}" in text
    assert f"với nhau là {number(bank['ngan_hang_tuong_quan'], 2)}" in text
    for who in ("ngan_hang", "tat_ca"):
        less = 100 * (1 - bank[f"{who}_muoi_ma"] / bank[f"{who}_mot_ma"])
        assert re.search(rf"thay vì một thì (dao động )?giảm {less:.0f}%", text), who
    w = pa.winners()
    assert f"{w['ma'] - w['co_lai']} mã lỗ, {w['co_lai']} mã có lãi" in text
    assert f"chỉ {w['gap_doi']} mã tăng hơn gấp đôi" in text
    assert f"lãi {100 * w['tot_nhat']:.0f}%, mã tệ nhất mất {-100 * w['te_nhat']:.0f}%" in text
    assert f"tụt xuống lỗ {-100 * w['bo_20_ma_tot_nhat']:.0f}%" in text


@needs_prices
def test_bai_a6_no_va_thoi_gian_nam_giu():
    text = plain("06-truoc-khi-dau-tu")
    d = pa.minimum_or_fixed()
    fixed, _ = pa.card(lambda _: 1.0)
    soon = next(i for i, x in enumerate(fixed) if x < 1)
    assert f"| {number(d['toi_thieu_sau_1_nam'], 1)} triệu | {number(fixed[12], 1)} triệu |" in text
    assert f"| {d['toi_thieu_thang_con_duoi_1_trieu']} tháng, tức 11 năm | {soon} tháng |" in text
    paid = sum(x * pa.CARD / 12 for x in fixed[:soon])
    assert f"| {number(d['toi_thieu_tong_lai'], 1)} triệu | {number(paid, 1)} triệu |" in text
    for years in (1, 3, 5):
        r = pa.holding(years)
        lost, behind = (r < 0).sum(), (r < 1.05**years - 1).sum()
        worst, best = signed(100 * r.min()), signed(100 * r.max())
        assert f"| {years} năm | {len(r)} | {lost} | {behind} | {worst} | {best} |" in text
    one, five = pa.holding(1, 0.015), pa.holding(5, 0.015)
    assert f"giữ một năm còn {(one < 0).sum()} lần lỗ" in text
    assert f"giữ năm năm còn {(five < 1.05**5 - 1).sum()} lần thua tiết kiệm" in text
    assert round(5 * 5.31, 2) == 26.55 and 5 * 5.7 == pytest.approx(28.5)
    assert round(20 * pa.CARD) == 7 and round(30 * pa.CARD, 1) == 10.4


# Phần B: các bài B2, B3, B5, B8, B9, B11, B12, B13, B14


def test_phan_b_du_bai_va_co_trong_menu():
    pages = sorted((DOCS / "b-cac-kenh").glob("*.md"))
    assert len(pages) == 14
    nav, toc = (ROOT / "mkdocs.yml").read_text(), (DOCS / "muc-luc.md").read_text()
    for page in pages:
        assert page.name in nav and page.name in toc, page


def test_bai_b2_trai_phieu():
    text = plain("02-trai-phieu-chinh-phu")
    for years in (1, 3, 5, 10, 30):
        price = number(pb.bond(5, years, 0.07), 1)
        assert re.search(rf"\| {years} năm \| {price} \|", text), years
    assert f"{pb.bond(5, 10, 0.03):.0f} đồng" in text
    before, after = pb.bond_from_2022(), pb.bond_from_2023()
    assert f"giá khoảng {before['gia']:.0f}. Cộng 4,65 tiền lãi" in text
    assert 24 < before["tong"] - 100 < 25
    assert f"giá khoảng {number(after['gia'], 1)}" in text
    assert f"được {number(after['tong'], 1)}" in text


def test_bai_b3_vo_no():
    text = plain("03-trai-phieu-doanh-nghiep")
    assert pb.average(10, 0.05, 60) == pytest.approx(6.5)
    for p in (0.02, 0.05, 0.1):
        assert f"| {p:.0%} | {number(pb.fair_coupon(p, 60), 1)}% |" in text
    for n, risk in ((1, "5%"), (20, "7%"), (100, "gần 0%")):
        d = pb.bonds_held(n)
        assert f"| {n} | {number(d['trung_binh'], 1)} | {risk} |" in text
        assert f"{100 * d['co_lo']:.0f}%" == risk or d["co_lo"] < 0.001
    assert pb.bonds_held(20)["mot_phan_tram_xau_nhat"] == pytest.approx(-4)
    bad = pb.bonds_held(100, together=0.1)
    assert f"| {number(bad['trung_binh'], 1)} | {100 * bad['co_lo']:.0f}% |" in text
    assert 10 * 70 / 100 - 60 * 30 / 100 == pytest.approx(-11)


@needs_prices
def test_bai_b5_vn_index():
    text = plain("05-vn-index")
    w, y = pb.weights(), pb.index_2026()
    assert f"vốn hóa của {w['so_ma']} cổ phiếu" in text
    for key in ("vic", "nhom_vingroup"):
        assert f"| {100 * w[key]:.0f}% |" in text
    for key in ("10_ma_lon_nhat", "100_ma_lon_nhat"):
        assert f"| {100 * w[key]:.0f}% |" in text
    assert f"chỉ có {w['tuong_duong_bao_nhieu_ma']:.0f} mã" in text
    move = 0.07 * w["vic"]
    assert f"{number(100 * move, 1)}%, tức khoảng {move * VN[-1]:.0f} điểm" in text
    for key in ("co_trong_so", "bo_nhom_vingroup", "chia_deu", "o_giua"):
        assert signed(100 * y[key], 1).replace("{,}", ",") in text, key
    assert f"{100 * y['ty_le_tang']:.0f}% số cổ phiếu có lãi" in text
    assert f"VIC tăng {100 * y['vic']:.0f}%" in text
    assert f"có {y['so_phien']} phiên, trong đó {y['phien_tang']} phiên" in text
    assert f"{y['tang_ma_nhieu_ma_giam_hon']} phiên" in text


def test_bai_b8_bat_dong_san():
    text = plain("08-bat-dong-san")
    ten, high = pb.house(0.0, 0.10), pb.house(0.0, 0.14)
    for label, key in (
        ("Đủ trả lãi vay, không có tiền thuê", "hoa_von_chi_tinh_lai"),
        ("Đủ trả lãi vay, có tiền thuê", "hoa_von_co_tien_thue"),
        ("Bằng với đem 1 tỷ gửi tiết kiệm, có tiền thuê", "hoa_von_tinh_ca_1_ty"),
    ):
        row = " | ".join(f"{number(100 * d[key], 1)}%" for d in (ten, high))
        assert f"| {label} | {row} |" in text
    assert f"bạn mất {number(ten['con_lai'], 1)} triệu trong một năm" in text
    for rate in (0.10, 0.14):
        pay = (pb.monthly_payment(2000, rate), pb.equal_parts(2000, rate))
        row = " | ".join(f"{number(x, 1)} triệu" for x in pay)
        assert f"| {rate:.0%} | {row} |" in text
    for growth, result in ((0, -620), (0.03, -150), (0.05, 190), (0.08, 760)):
        assert round(pb.sell_after(5, growth), -1) == pytest.approx(result, abs=5)
        word = "lãi" if result > 0 else "mất"
        assert f"| {growth:.0%} | {word} khoảng {abs(result)} triệu |" in text
    low, top = (number(100 * pb.break_even(5, r), 1) for r in (0.10, 0.14))
    assert f"{low}% mỗi năm nếu vay 10%, và {top}% nếu vay 14%" in text


@needs_prices
def test_bai_b9_ty_gia():
    text = plain("09-ngoai-te-co-phieu-nuoc-ngoai")
    for stock in (8, -8):
        for usd in (3, -3):
            both = 100 * ((1 + stock / 100) * (1 + usd / 100) - 1)
            row = [signed(stock), signed(usd), signed(both, 1).replace("{,}", ",")]
            assert f"| {' | '.join(row)} |" in text
    d = pb.abroad()
    assert f"{100 * (1 + d['co_phieu_my_usd']):.0f} tính bằng USD" in text
    assert f"tiền Việt: {100 * (1 + d['co_phieu_my_vnd']):.0f}" in text
    assert f"VN-Index: {100 * (1 + d['vn_index']):.0f}." in text
    assert f"mất khoảng {number(100 * d['chenh_mua_ban'], 1)}%" in text
    assert f"lãi {number(100 * d['usd'], 1)}% cho cả năm năm" in text
    assert f"còn mất {number(100 * d['my_nam_2022_vnd'], 1)}%" in text
    assert round(100 * d["usd_nam_2026"], 1) == -2.4 and round(100 * (82.69 / 91.51 - 1)) == -10


@needs_prices
def test_bai_b11_coin():
    text = plain("11-ethereum-stablecoin")
    d = pb.coins()
    for name, label in (("btc", "Bitcoin"), ("eth", "Ethereum (ETH)"), ("sol", "Solana (SOL)")):
        row = next(x for x in text.splitlines() if x.startswith(f"| {label} |"))
        cells = [x.strip() for x in row.split("|")][2:-1]
        prices = pb.year_end(f"{name}_usd")
        moves = [*(prices[1:] / prices[:-1] - 1), prices[-1] / prices[0] - 1]
        assert cells == [signed(100 * x) for x in moves]
        assert moves[-1] == pytest.approx(d[f"{name}_usd_5_nam"])
    toy = pb.algorithmic()
    for i in (0, 2, 4, 5):
        owed, worth = (f"{x:,.0f}".replace(",", ".") for x in toy[i][:2])
        assert re.search(rf"\| {i} \| {owed} \| {worth} \|", text), i
    assert [w < u for u, w, _ in toy].index(True) == 5


@needs_prices
def test_bai_b12_phai_sinh():
    text = plain("12-phai-sinh")
    d = pb.future()
    assert f"| Giá trị một hợp đồng | {number(d['gia_tri'], 1)} triệu |" in text
    assert f"{number(d['ky_quy'], 1)} triệu" in text
    assert f"mất | {number(d['vn30_giam_3_phan_tram'], 1)} triệu |" in text
    assert signed(-100 * d["phan_ky_quy_mat"], 1).replace("{,}", ",") in text
    assert f"{round(d['thue_moi_chieu_dong'], -2):,.0f}".replace(",", ".") + " đồng mỗi lần" in text
    for price in (130, 110, 100, 80):
        cell = f"${'+' if price > 105 else '-'}{abs(pb.call_option(price)):.0f}$"
        assert re.search(rf"\| {price} \| [^|]+ \| {re.escape(cell)} \|", text), price
    assert pb.call_option(105) == 0 and pb.warrant(45_500) == 0
    assert pb.warrant(91_800) == pytest.approx(1100, abs=1)
    assert round(100 * (1 - 100 / 1100)) == 91
    # tài khoản 30 triệu xuống dưới mức 17% khi chỉ số giảm bao nhiêu
    fall = (30 - d["ky_quy"]) / (d["gia_tri"] * (1 - 0.17))
    assert f"giảm khoảng {number(100 * fall, 1)}% là tài khoản" in text


@needs_prices
def test_bai_b12_nhung_phien_giam_manh():
    text, d = plain("12-phai-sinh"), pb.vn30_falls()
    assert f"VN30 có {d['phien_giam_manh']} phiên giảm từ 3% trở lên" in text
    assert f"khoảng {d['so_phien'] / d['phien_giam_manh']:.0f} phiên có một lần" in text
    assert f"đã có {d['trong_nam_2026']} phiên, nặng nhất là ngày 9/3" in text
    assert f"mất {number(100 * d['nang_nhat_2026'], 1)}%" in text


def test_bai_b13_bao_hiem():
    text = plain("13-huu-tri-bao-hiem")
    d = pb.insurance()
    assert f"cộng lại {d['phi_ban_dau']:.0f} triệu, tức {d['phi_ban_dau'] / 25:.0f}%" in text
    for year in (2, 3, 5, 7, 10):
        cells = [250 * year, pb.CASH_HIGH[year - 1], pb.CASH_LOW[year - 1]]
        row = " | ".join(f"{x:,.0f}".replace(",", ".") for x in cells)
        assert f"| {year} | {row} |" in text
    assert d["hoa_von_nam_neu_9"] == 5
    low = signed(100 * d["irr_5_nam_neu_1_3"], 1).replace("{,}", ",")
    assert f"| Hết năm 5 | {number(100 * d['irr_5_nam_neu_9'], 1)}% | {low} |" in text
    assert sum(200 * 1.05 ** (20 - k) for k in range(10)) == pytest.approx(4300, abs=5)
    ten = f"{number(100 * d['irr_10_nam_neu_9'], 1)}%"
    low = signed(100 * d["irr_10_nam_neu_1_3"], 1).replace("{,}", ",")
    assert f"| Hết năm 10 | {ten} | {low} |" in text
    last = [number(100 * d[f"irr_20_nam_neu_{k}"], 1) for k in ("9", "1_3")]
    assert f"| {last[0]}% | {last[1]}% |" in text
    for tax in ("10", "20"):
        assert (
            f"{d[f'thue_bot_moi_nam_bac_{tax}']:.1f}".replace(".", ",").removesuffix(",0") in text
        )


@needs_prices
def test_bai_b14_so_sanh():
    raw, text = lesson("14-so-sanh-cac-kenh"), plain("14-so-sanh-cac-kenh")
    chain = 100 * (np.prod(1 + pb.by_year()["sjc"][:5]) - 1)
    assert f"khoảng {signed(chain)}, thay vì {signed(100 * pb.by_year()['sjc'][5])}" in raw
    names = {
        "tiet_kiem": "Tiết kiệm 12 tháng",
        "vn_index": "Cổ phiếu, theo VN-Index",
        "sjc": "Vàng miếng SJC",
        "usd": "USD tiền mặt",
        "btc": "Bitcoin",
        "co_phieu_my": "Cổ phiếu Mỹ, quỹ SPY",
    }
    years = pb.by_year()
    for key, label in names.items():
        row = next(x for x in raw.splitlines() if x.startswith(f"| {label} |"))
        cells = [x.strip() for x in row.split("|")][2:-1]
        assert len(cells) == len(years[key]) == 6
        for cell, x in zip(cells, 100 * years[key], strict=True):
            shown = float(re.sub(r"[^\d.+-]", "", cell.replace("{,}", ".").replace("\\mathbf", "")))
            assert shown == pytest.approx(x, abs=0.05 if "," in cell else 0.5), (key, cell)
    table = np.array([years[key] for key in names])
    first = [list(names)[i] for i in table.argmax(axis=0)]
    assert first == ["sjc", "btc", "btc", "sjc", "co_phieu_my", "sjc"]
    rank = (-table).argsort(axis=0).argsort(axis=0) + 1
    order = [int(rank[list(names).index(first[j]), j + 1]) for j in range(4)]
    assert order == [5, 1, 6, 5]
    for year, place in zip(range(2022, 2026), order, strict=True):
        assert re.search(rf"\| {year} \| [^|]+ \| {place} \|", text)
    for j in range(4):
        corr = np.corrcoef(rank[:, j], rank[:, j + 1])[0, 1]
        assert f"{'-' if corr < 0 else ''}{number(corr, 2)}" in text
    for key, label in (
        ("vn_index", "VN-Index"),
        ("vang_usd", "Vàng thế giới, tính bằng USD"),
        ("btc_usd", "Bitcoin, tính bằng USD"),
    ):
        d = pb.compare()[key]
        row = next(x for x in raw.splitlines() if x.startswith(f"| {label} | $"))
        for want in (
            signed(100 * d["moi_nam"], 1),
            f"| {100 * d['dao_dong_nam']:.0f}% |",
            signed(100 * d["nam_kem_nhat"]),
            signed(100 * d["nam_tot_nhat"]),
        ):
            assert want in row, (key, want)
    fund = month("e1vfvn30")[-1] / year_end("e1vfvn30")[1] - 1
    assert f"lãi khoảng {100 * fund:.0f}% trong cùng quãng" in text
    for i in range(4):
        btc, vn = BTC_BUY[-1] / BTC_SELL[i] - 1, VN[-1] / VN[i] - 1
        save = np.prod(1 + pb.SAVING_RATES[i:]) - 1
        row = next(x for x in text.splitlines() if x.startswith(f"| {2021 + i} | $"))
        for x in (btc, vn, save):
            assert signed(100 * x)[1:-1] in row, (2021 + i, x)


def test_phan_c_du_bai_va_noi_lien_nhau():
    pages = sorted((DOCS / "c-thi-truong").glob("*.md"))
    assert len(pages) == 7
    nav, toc = (ROOT / "mkdocs.yml").read_text(), (DOCS / "muc-luc.md").read_text()
    for i, page in enumerate(pages):
        text = page.read_text()
        assert page.name in nav and page.name in toc, page
        if i == 4:  # C5 thuộc đường nhanh: trỏ sang F1, và không nói về một kênh mua bán
            continue
        assert "Pháp lý ở Việt Nam" in text, page
        if i + 1 < len(pages):
            assert pages[i + 1].name in text.rsplit("\n---\n", 1)[1], page


def dong(text: str, start: str) -> str:
    return next(x for x in text.splitlines() if x.startswith(start))


def vn(x: float, digits: int = 0) -> str:
    """Số kiểu Việt Nam: 1.590.000 hoặc 23,7."""
    return f"{x:,.{digits}f}".translate(str.maketrans(",.", ".,"))


def test_bai_c1_so_lenh():
    text = plain("01-mua-mot-co-phieu")
    deals = pc.fill(pc.SELL_ORDERS, 1_000)
    for price, count in deals:
        assert f"| Người bán giá {vn(price)} | {count} | {vn(price * count)} |" in text
    total = sum(p * n for p, n in deals)
    assert f"| Tổng | 1.000 | {vn(total)} |" in text
    assert f"trung bình {vn(pc.average_price(deals))} đồng" in text
    part = pc.fill(pc.SELL_ORDERS[:2], 800)
    assert f"trung bình {vn(pc.average_price(part))} đồng" in text
    buys, sells = [(20_100, 500), (20_000, 400), (19_900, 600)], [(19_900, 300), (20_000, 500)]
    sells.append((20_100, 700))
    for price in (19_900, 20_000, 20_100):
        want = sum(n for p, n in buys if p >= price)
        have = sum(n for p, n in sells if p <= price)
        row = f"| {vn(price)} | {vn(want)} | {vn(have)} | {vn(min(want, have))} |"
        assert row in text
    volume = pc.auction(buys, sells)
    assert max(volume, key=volume.get) == 20_000
    ceiling, floor = pc.limits(26_300)
    assert f"lùi về {vn(ceiling)}" in text and f"Nâng lên thành {vn(floor)}" in text
    assert pc.limits(9_870)[0] == 10_550 and "lùi về 10.550" in text
    assert (20_000 - 19_950) / 20_000 == pytest.approx(0.0025)
    # Lệnh mua 100 ở giá 19.900 xếp sau 700 cổ phiếu, khi có người bán 1.000 giá nào cũng bán
    assert pc.BUY_ORDERS[0][1] + pc.BUY_ORDERS[1][1] - 1_000 == 100


@needs_prices
def test_bai_c1_thanh_khoan_va_gia_san():
    text = plain("01-mua-mot-co-phieu")
    value = np.sort(pc.december_value())
    assert f"của {len(value)} cổ phiếu trên HOSE" in text
    assert f"khoảng {number(np.median(value), 2)} tỷ đồng mỗi phiên" in text
    assert f"{(value < 1).sum()} mã khớp chưa tới 1 tỷ" in text
    assert f"khoảng {100 * value[-10:].sum() / value.sum():.0f}% giá trị" in text
    rows = list(csv.DictReader((tn.DATA / "hose-ngay-2026-03-09.csv").open()))
    right = sum(
        pc.limits(round(1000 * float(r["gia_tham_chieu"])))[1] == round(1000 * float(r["gia_san"]))
        for r in rows
    )
    assert f"của {len(rows)} cổ phiếu trên HOSE thì {right} mã ra đúng" in text


def test_bai_c2_tai_khoan_va_tong_bang_0():
    text = plain("02-ai-tren-thi-truong")
    assert 14_592_296 + 20_798 + 53_261 == 14_666_355
    assert 14_592_296 / 14_666_355 > 0.99
    assert 48_296 + 4_965 == 53_261
    assert -200 + 20 + 180 == 0
    for year, x in zip(range(2022, 2027), changes(VN), strict=True):
        assert dong(text, f"| {year}").endswith(f"| {signed(100 * x)} |"), year


@needs_prices
def test_bai_c2_khoi_ngoai():
    text = plain("02-ai-tren-thi-truong")
    net = pc.net_by_year()
    for year in range(2022, 2027):
        x = signed(net[year], 1).replace("\\%", "").strip("$")
        assert f"${x}$" in dong(lesson("02-ai-tren-thi-truong"), f"| {year}"), year
    foreign, own = 100 * pc.foreign_share("2026"), 100 * pc.own_account()["ty_trong"]
    assert f"| Khối ngoại | {number(foreign, 1)}% |" in text
    assert f"| Tự doanh | {number(own, 1)}% |" in text
    assert f"| Tất cả những người còn lại | {number(100 - foreign - own, 1)}% |" in text
    assert f"năm 2021 họ chỉ chiếm {number(100 * pc.foreign_share('2021'), 1)}%" in text
    d = pc.up_days("2026")
    for key, label in (("ban", "Ngày khối ngoại bán ròng"), ("mua", "Ngày khối ngoại mua ròng")):
        cells = f"| {100 * d[f'cung_ngay_{key}']:.0f}% | {100 * d[f'hom_sau_{key}']:.0f}% |"
        assert f"| {label} {cells}" in text
    assert f"| Mọi phiên | {100 * d['nen']:.0f}% |" in text
    assert f"({d['so_phien_ban']} phiên) và ngày họ mua ròng ({d['so_phien_mua']} phiên)" in text
    long = pc.up_days("2018")
    assert f"với {vn(long['so_phien_ban'] + long['so_phien_mua'])} phiên có số liệu" in text
    empty = [r for r in pc.read("khoi-ngoai-theo-ngay.csv") if float(r["ngoai_mua"]) == 0]
    assert len(empty) == 18 and "có 18 phiên nguồn thiếu số khối ngoại" in text
    assert sum(r["ngay"][:4] == "2026" for r in empty) == 2 and "Bỏ ra 2 phiên" in text
    for key in ("cung_ngay_mua", "hom_sau_mua", "hom_sau_ban"):
        assert f"{100 * long[key]:.0f}%" in text.split("Tính từ tháng 8/2018")[1][:300], key


def test_bai_c3_gia_tham_chieu():
    text = plain("03-co-tuc-phat-hanh-them")
    for code, day, close, event, exchange in pc.REAL:
        new = pc.reference(close, **event)
        month_day = f"{int(day[8:])}/{int(day[5:7])}"
        row = dong(text, f"| {code}, {month_day} |")
        for x in (close, exchange):
            assert vn(1000 * x) in row, (code, x)
        assert vn(round(1000 * new)) in row, code
        assert abs(new - exchange) <= 0.0201, code
    d = pc.rights()
    assert d["truoc"] == 1600
    assert d["mua_them"] == pytest.approx(d["truoc"]) == pytest.approx(d["ban_quyen"])
    assert d["gia_mot_quyen_mua"] == pytest.approx(1.2) and "mỗi quyền 1.200" in text
    assert (
        f"mất {vn(-1000 * d['mat'])} đồng, khoảng {number(-100 * d['mat'] / d['truoc'], 1)}%"
        in text
    )
    assert 58_350 * 100 == 56_500 * 100 + 1_850 * 100 and 185_000 * 0.05 == 9_250
    assert 20 * 0.30 - 100 * 0.15 == pytest.approx(-9)
    assert pc.reference(40, cash=2, free=0.2) == pytest.approx(31.667, abs=1e-3)
    assert pc.reference(30, bought=0.5, at=15) == pytest.approx(25)


@needs_prices
def test_bai_c3_so_lan_dat_lai_gia():
    rows = list(csv.DictReader((tn.DATA / "dieu-chinh-gia-2026.csv").open()))
    assert f"{len(rows)} lần đặt lại giá tham chiếu" in plain("03-co-tuc-phat-hanh-them")


def test_bai_c4_ky_quy():
    text = plain("04-margin-ban-khong")
    for fall in (10, 20, 30, 40, 50):
        value = 200 * (1 - fall / 100)
        row = f"| {fall}% | {value:.0f} | {value - 100:.0f} | {2 * fall}% |"
        assert row in text, fall
    for floor in (0.35, 0.30):
        assert f"| {100 * floor:.0f}% | {number(100 * pc.call_at(100, 100, floor), 1)}% |" in text
    for fall in (0.30, 0.35):
        ratio = number(100 * pc.own_ratio(100, 100, -fall), 1)
        add, sell = pc.top_up(100, 100, -fall, 0.3), pc.must_sell(100, 100, -fall, 0.3)
        about = "khoảng " if fall == 0.30 else ""
        row = f"| {100 * fall:.0f}% | {ratio}% | {add:.0f} triệu | {about}{sell:.0f} triệu |"
        assert row in text, fall
    assert 200 / 140 - 1 == pytest.approx(0.43, abs=0.002)
    assert 13.5 / 200 == pytest.approx(0.0675)
    assert 1 - 0.93**4 == pytest.approx(0.25, abs=0.003)
    assert 1 - 0.93**5 == pytest.approx(0.30, abs=0.005)
    assert f"giảm {number(100 * pc.call_at(100, 50, 0.30), 1)}%" in text
    for back in (70, 130, 200, 300):
        x = 100 * pc.short(100, back)
        assert f"| {back} | {'lãi' if x > 0 else 'lỗ'} {abs(x):.0f} |" in text
    # Bán rồi thì tỷ lệ phải về đúng 30%
    left = 130 - pc.must_sell(100, 100, -0.35, 0.3)
    assert (130 - 100) / left == pytest.approx(0.3)


@needs_prices
def test_bai_c4_co_phieu_that():
    text = plain("04-margin-ban-khong")
    for floor in (0.35, 0.30):
        hit, above, total = pc.touched(pc.call_at(100, 100, floor))
        assert f"{total} cổ phiếu có trên HOSE" in text
        row = dong(text, f"| Từng giảm {number(100 * pc.call_at(100, 100, floor), 1)}%")
        assert f"| {hit}," in row and f"| {above} mã |" in row
    k = pc.kos_floor_run()
    assert f"giảm sàn {k['so_phien']} phiên liên tiếp" in text
    assert (k["tu"], k["den"]) == ("2026-09-21", "2026-10-29")
    left = 200 * k["gia_cuoi"] / k["gia_dau"]
    assert round(left) == 25 and round(100 - left) == 75


def test_bai_c6_tien_quy_chi_so():
    text = plain("06-dong-von-ngoai")
    low, high = pc.passive_buying(1.5), pc.passive_buying(2.5)
    assert f"{low:.0f} tới {high:.0f} nghìn tỷ đồng" in text
    first = f"{number(0.1 * low, 1)} tới {number(0.1 * high, 1)} nghìn tỷ đồng"
    assert first in text
    assert 0.10 + 0.20 + 0.35 + 0.35 == pytest.approx(1)
    assert f"khoảng {number(pc.passive_buying(2, 0.35), 1)} nghìn tỷ" in text
    assert f"tức {number(pc.passive_buying(0.24), 1)} nghìn tỷ, đúng vào phiên này" in text


@needs_prices
def test_bai_c6_dong_von():
    text = plain("06-dong-von-ngoai")
    year = -sum(pc.net_by_month().values())
    assert f"| {number(year, 1)} |" in text
    assert 20 < year / pc.passive_buying(2.5, 0.1) < 25
    assert pc.passive_buying(2.5) / year < 0.5
    after = pc.net_between("2026-09-21", "2026-12-24")
    assert f"bán ròng {number(after, 1)} nghìn tỷ" in text
    for day, label in (
        ("2025-10-07", "7/10/2025"),
        ("2026-04-07", "7/4/2026"),
        ("2026-09-18", "18/9/2026 | Phiên"),
        ("2026-12-24", "24/12/2026"),
    ):
        assert f"| {vn(pc.index_at(day))} |" in dong(text, f"| {label}"), day
    announced, before, end = map(pc.index_at, ("2025-10-07", "2026-09-18", "2026-12-24"))
    assert f"tăng {number(100 * (before / announced - 1), 1)}%" in text
    assert f"giảm {number(100 * (end / before - 1), 1)}%" in text
    f = pc.flow()
    days = f["rong"][f["ngay"] >= "2026-09-21"]
    bought = int((days > 0).sum())
    assert f"Trong {len(days)} phiên có số liệu, chỉ có {bought} phiên" in text


def test_bai_c7_khoa():
    text = plain("07-san-crypto-vi-khoa")
    public = pc.public_from(271_828)
    assert vn(public) in text
    assert pc.guess_secret(public) == (271_828, 271_829) and "271.829" in text
    assert 1e19 < pc.years_to_guess(128) < 1.2e19 and "10 tỷ tỷ năm" in text
    assert 0.1 + 2 + 3 + 4.9 == pytest.approx(10)


def test_muc_phat_tai_san_ma_hoa_cho_ca_nhan():
    """Nghị định 284/2026, Điều 4: cá nhân bằng một nửa tổ chức (30 đến 50 triệu ở Điều 9)."""
    for page in ("phap-ly.md", "b-cac-kenh/10-bitcoin.md", "c-thi-truong/07-san-crypto-vi-khoa.md"):
        assert re.search(r"15 đến 25 triệu", (DOCS / page).read_text()), page


def test_bai_e4_khung_theo_so_tien():
    text = plain("04-kenh-trai-phep-va-an-tu")
    rows = (
        ("10 triệu", 10),
        ("60 triệu", 60),
        ("300 triệu", 300),
        ("800 triệu", 800),
        ("2 tỷ", 2_000),
    )
    for name, amount in rows:
        row = next(x for x in text.splitlines() if x.startswith(f"| {name} |"))
        cells = [c.strip() for c in row.split("|")[2:-1]]
        assert cells == [pe.fraud_band(amount, law) for law in pe.FRAUD], name
    assert 100 * 20 == 2_000  # 100 người, mỗi người 20 triệu
    assert "| Ngưỡng tội lừa đảo | 2 triệu | 5 triệu" in text
    assert [levels[0] for levels in pe.FRAUD.values()] == [2, 5]


def test_bai_e4_nguoi_cho_thue_tai_khoan():
    text = plain("04-kenh-trai-phep-va-an-tu")
    names = ("thứ nhất, Bắc Ninh", "thứ hai, Bắc Ninh", "thứ ba, Bắc Ninh", "thứ tư, TP.HCM")
    for name, (count, got, lost, prison) in zip(names, pe.LENT_ACCOUNTS, strict=True):
        cells = f"{count} | {got} triệu | {number(lost / 1000, 2)} tỷ | {prison} năm"
        assert f"| Người {name} | {cells} |" in text
        band = pe.fraud_band(lost, "hiện hành")
        low, high = map(int, re.findall(r"\d+", band)[:2])
        assert low <= prison <= high
    third, fourth = pe.LENT_ACCOUNTS[2:]
    assert fourth[1] > third[1] and fourth[3] * 3 == third[3]  # hưởng nhiều hơn, án một phần ba


def test_bai_e4_doan_len_xuong():
    text = plain("04-kenh-trai-phep-va-an-tu")
    assert pe.up_down(1, 100) == pytest.approx(-2.5) and "=-2,5" in text
    assert f"{number(100 * pe.win_rate_to_break_even(), 1)}%" in text
    assert f"{number(100 * 26 / 18_000, 2)}%" in text


def ti_le(x: float, digits: int = 0) -> str:
    """0.052 thành 5% hoặc 5,2%, không có dấu."""
    return number(100 * x, digits) + "%"


def row(text: str, *cells) -> bool:
    return "| " + " | ".join(map(str, cells)) + " |" in text


def test_bai_d1_quan_ca_phe():
    text = lesson("01-bao-cao-tai-chinh")
    assert 1000 - 850 - 250 / 5 == 100 and 500 - 250 + 700 - 850 == 100
    assert 100 + 300 + 200 == 100 + 500 == 600
    assert 18829.4 + 34483.0 == pytest.approx(53312.4)
    assert round(100 * 26209.5 / 63645.9) == 41 and round(100 * 9413.6 / 63645.9) == 15
    assert round(100 * 8668.1 / 9413.6) == 92 and round(1794.9 + 21354.4) == 23149
    assert round(100 * (6839.3 / 5686.8 - 1)) == 20 and round(100 * (63645.9 / 61782.6 - 1)) == 3
    assert "9.414" in text and "11.264" in text and "23.149" in text


def test_bai_d2_ba_con_so():
    text = lesson("02-pe-pb-roe")
    assert 1000 / 100 * 100 / 500 == 1000 / 500 == 2
    assert (100 - 40) / 500 == 0.12 and (30 - 40) / 500 == -0.02
    for pe_, pb_, roe in ((8.8, 1.4, 18), (5.6, 1.0, 20), (8.6, 2.1, 30), (42.7, 9.5, 24)):
        assert f"| {number(pe_, 1)} | {number(pb_, 1)} | {roe}% |" in text


@needs_prices
def test_bai_d2_mua_re():
    text = lesson("02-pe-pb-roe")
    pe_, pb_ = pd_.cheap_groups("pe"), pd_.cheap_groups("pb")
    low, high = (f"{-100 * g['giua']:.0f}%" for g in (pe_[0], pe_[-1]))
    assert f"nhóm thấp nhất mất {low}, nhóm cao nhất mất {high}" in text
    assert f"P/E trên {pe_[-1]['tu']:.0f}" in text and round(10 * pe_[-1]["mat_hon_nua"]) == 6
    four = [f"{-100 * g['giua']:.0f}%" for g in pb_]
    assert f"bốn nhóm mất {', '.join(four[:3])} rồi {four[3]}" in text
    order = [g["giua"] for g in pe_]
    assert order == sorted(order, reverse=True)
    lost = [x for c, x in pd_.end_result().items() if c not in pd_.ratio("pe", "2021")]
    assert len(lost) == 29 and f"{-100 * np.median(lost):.0f}%" == "57%" and "mất 57%" in text


def test_bai_d3_dong_tien():
    text = lesson("03-dong-tien")
    for growth, value in ((0, 100), (0.03, 143), (0.05, 200), (0.08, 500)):
        assert round(pd_.forever(10, 0.10, growth)) == value and f"{value} triệu" in text
    d = pd_.cafe(0.10)
    for year, (cash, now) in enumerate(zip(d["tien"], d["quy_ve"], strict=True), 1):
        assert row(text, year, round(cash), round(now))
    assert [round(d[k]) for k in ("nam_nam", "phan_sau")] == [431, 951]
    assert vn(d["tong"]) in text
    assert f"{100 * d['phan_sau'] / d['tong']:.0f}%" == "69%"
    for rate in (0.10, 0.12, 0.14):
        cells = [vn(pd_.cafe(0.10, rate, later=s)["tong"]) for s in (0.03, 0.05)]
        line = next(x for x in text.splitlines() if x.startswith(f"| {100 * rate:.0f}% |"))
        assert all(c in line for c in cells)
    part = pd_.cafe_range()
    assert f"{number(part['thap'] / 1000, 1)} tới {number(part['cao'] / 1000, 1)} tỷ" in text


@needs_prices
def test_bai_d4_rsi():
    text = lesson("04-phan-tich-ky-thuat")
    for h in (5, 20, 60):
        d = pd_.after_signal(h)
        line = next(x for x in text.splitlines() if x.startswith(f"| {h} phiên |"))
        for key in ("moi_phien", "duoi_30", "tren_70"):
            assert number(100 * d[key], 1).replace(",", "{,}") in line
    d, rule = pd_.after_signal(20), pd_.rsi_rule()
    assert d["duoi_30_lan"] == 37 and ti_le(d["duoi_30_tang"]) == "65%"
    assert ti_le(d["moi_phien_tang"]) == "59%" and ti_le(d["duoi_30_te_nhat"]) == "26%"
    cells = [ti_le(rule[k]) for k in ("truoc_phi", "sau_phi", "de_yen", "thoi_gian_giu")]
    assert cells == ["10%", "5%", "60%", "43%"] and rule["lan_mua"] == 11
    assert all(c in text for c in cells) and "**hình 3**" in text


@needs_prices
def test_bai_d5_boc_ngau_nhien():
    text, share = lesson("05-tu-chon-hay-mua-ca"), pd_.beat_index()
    line = next(x for x in text.splitlines() if x.startswith("| Số lần hơn VN-Index |"))
    assert all(f"{100 * share[n]:.0f}%" in line for n in (1, 5, 10, 20)) and share[50] < 0.01
    assert sum((-50, -20, 0, 10, 160)) / 5 == 20 and sum((-40, -10, 10, 120)) / 4 == 20


@needs_prices
def test_bai_d6_beta_va_alpha():
    text, d = lesson("06-alpha-beta-factor"), pd_.halves()
    for code in ("SSI", "VIC", "HPG", "FPT", "VNM"):
        one = pd_.one_stock(code)
        assert f"| {code} | {number(one['beta'], 1)} | {ti_le(one['r2'])} |" in text
    assert d["so_ma"] == 373
    assert row(text, "Beta", f"**{number(d['beta_lap_lai'], 2)}**")
    assert row(text, "Alpha", f"**{number(d['alpha_lap_lai'], 2)}**")
    for name in ("cao", "thap"):
        a, b = d[f"beta_{name}_truoc"], d[f"beta_{name}_sau"]
        assert f"beta trung bình | {number(a, 1)} | {number(b, 1)} |" in text
    for key in ("alpha_cao_truoc", "alpha_cao_sau", "alpha_tat_ca_sau"):
        assert signed(100 * d[key], 1) in text
    bad = pd_.worst_month()
    for key in ("vn_index", "beta_cao", "beta_thap"):
        assert ti_le(bad[key], 1) in text
    assert 25 - (5 + 1.4 * (20 - 5)) == pytest.approx(-1)


def test_bai_g7_toi_uu():
    text, d = lesson("07-phan-bo-danh-muc"), pg.known_world()
    assert f"| **{number(d['tren_giay'], 2)}** |" in text and f"| {number(d['that'], 2)} |" in text
    assert f"| **{number(d['chia_deu'], 2)}** |" in text and ti_le(d["nang_nhat"]) in text
    assert round(d["so_ma"]) == 6


@needs_prices
def test_bai_g7_tren_hose():
    text, d = lesson("07-phan-bo-danh-muc"), pg.hose_mix()
    for label, key in (
        ("Tối ưu Sharpe", "toi_uu"),
        ("Dao động thấp nhất", "it_dao_dong"),
        ("Chia đều", "chia_deu"),
    ):
        assert row(text, label, signed(100 * d[key]), ti_le(d[f"{key}_dao_dong"], 1))
    assert number(d["sharpe_tren_giay"], 1) == "1,5" and round(d["sharpe_that"], 1) == -0.1
    assert ti_le(d["toi_uu_hon_chia_deu"]) in text


@needs_prices
def test_bai_g8_rui_ro():
    text, d, back = lesson("08-do-rui-ro"), pg.tail(), pg.var_history()
    assert row(text, "VaR 95%", ti_le(d["var_95"], 1))
    assert row(text, "VaR 99%", f"**{ti_le(d['var'], 1)}**")
    assert row(text, "ES 99%", f"**{ti_le(d['es'], 1)}**")
    assert ti_le(d["te_nhat"], 1) in text and d["ngay_te_nhat"] == "2025-04-03"
    assert ti_le(d["var_chuan"], 1) in text and ti_le(d["muoi_phien_var"], 1) in text
    assert ti_le(d["muoi_phien_te_nhat"]) in text and vn(d["so_phien"]) in text
    assert (back["vuot"], back["vuot_2020"], back["vuot_2019"]) == (18, 6, 0)
    assert vn(back["so_phien"]) in text and ti_le(back["di_lien_nhau"]) in text
    assert (6.5 + 4.1 + 3.0 + 2.6 + 2.2) / 5 == pytest.approx(3.68)
    assert (65 + 4.1 + 3.0 + 2.6 + 2.2) / 5 == pytest.approx(15.38)


def test_so_bai_trong_muc_luc():
    """Số bài ghi trong mục lục phải khớp với số file đã viết và số bài trong bảng."""
    toc = (DOCS / "muc-luc.md").read_text()
    total = int(re.search(r"Tổng cộng (\d+) bài", toc)[1])
    assert total == len(LESSONS)
    codes = set(re.findall(r"^\| \[?([A-H]\d+)\]?(?:\([^)]*\))? \|", toc, re.M))
    assert total == len(codes) + 1  # cộng bài 0
    assert f"Mục lục {total} bài" in (ROOT / "mkdocs.yml").read_text()
    assert f"Lộ trình có {total} bài" in (ROOT / "README.X.md").read_text()
