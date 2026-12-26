"""Số trong phần E, F, G9 tới G15, H và phụ lục phải khớp với kết quả tính lại."""

import re
import unicodedata

import h1_danh_muc_ao as h1
import h2_dashboard as h2
import h3_backtest as h3
import h4_tin_dung as h4
import h5_hoi_dap as h5
import numpy as np
import pytest
import tinh_phan_e as pe
import tinh_phan_g as pg
from test_bai_giang import DOCS, LESSONS, ROOT, needs_prices, number, signed


def page(name: str) -> str:
    """Chữ trong bài, bỏ ký hiệu toán và chữ đậm để so số cho dễ."""
    text = next(DOCS.glob(f"*/{name}.md")).read_text()
    for a, b in (("{,}", ","), ("$", ""), ("\\%", "%"), ("**", ""), ("\\mathbf{", ""), ("}", "")):
        text = text.replace(a, b)
    return text


def row(text: str, start: str) -> str:
    return next(x for x in text.splitlines() if x.startswith(f"| {start}"))


@pytest.mark.parametrize(
    ("folder", "count"),
    [("d-dat-hay-re", 6), ("e-con-nguoi", 4), ("g-bai-toan", 15), ("h-du-an", 5), ("phu-luc", 3)],
)
def test_du_bai_va_noi_lien_nhau(folder, count):
    pages = sorted((DOCS / folder).glob("*.md"))
    assert len(pages) == count
    nav, toc = (ROOT / "mkdocs.yml").read_text(), (DOCS / "muc-luc.md").read_text()
    for i, p in enumerate(pages):
        assert f"{folder}/{p.name}" in nav and f"{folder}/{p.name}" in toc, p
        if folder != "phu-luc":
            text = p.read_text()
            assert f"{i + 1} trong {count}" in text, p
            if i + 1 < count:
                assert pages[i + 1].name in text.rsplit("\n---\n", 1)[1], p


def test_moi_bai_deu_co_trong_menu():
    nav = (ROOT / "mkdocs.yml").read_text()
    for p in LESSONS:
        assert str(p.relative_to(DOCS)) in nav, p


def test_bai_e1_e2():
    text = page("01-tam-ly")
    loss = pe.buy_more(10, 90, 0.5, 0.3)
    assert f"Lỗ {number(100 * loss, 1)}%" in text and "73,5 triệu" in text
    assert (10 * 1.5 + 90) * 0.7 == pytest.approx(73.5)
    assert 10 * 1.01**365 == pytest.approx(378, abs=1)
    scam = page("02-nhan-dien-lua-dao")
    for years, shown, people in ((1, "31", 31), (5, "3.000", 3_000), (10, "930.000", 930_000)):
        assert pe.ponzi(0.1, 12 * years) == pytest.approx(people, rel=0.02)
        assert shown in row(scam, f"{years} năm")
    assert pe.ponzi(0.1, 180) == pytest.approx(280e6, rel=0.02) and "280 triệu" in scam


def test_bai_e3_cu_sap():
    text = page("03-nhung-cu-sap")
    fall = {name: pe.crash(name) for name, *_ in pe.CRASHES}
    want = {
        "VN-Index, 2007 tới 2009": (80, 11.0),
        "S&P 500, 2007 tới 2009": (57, 5.5),
        "VN-Index, 2022": (40, 3.6),
        "Nikkei 225, 1989": (82, 34.1),
    }
    for name, (lost, years) in want.items():
        assert round(100 * fall[name]["mat"]) == lost
        assert fall[name]["ve_dinh_nam"] == pytest.approx(years, abs=0.06)
        assert f"{lost}%" in text or name.startswith("Nikkei")
    assert round(100 * fall["VN-Index, COVID"]["mat"]) == 34
    assert round(12 * fall["VN-Index, COVID"]["ve_dinh_nam"]) == 10
    assert round(12 * fall["S&P 500, COVID"]["ve_dinh_nam"]) == 6
    assert round(100 * fall["Bitcoin, từ 10/2025"]["mat"]) == 66


@needs_prices
def test_bai_g9_ba_cach_chia_va_tien():
    text = page("09-ml-tim-alpha")
    ic = pg.three_splits()
    for start, key in (("1. Trộn đều", "tron"), ("2. Theo", "cach_1"), ("3. Theo", "cach_3")):
        assert [number(ic[f"{key}_{n}"], 2) for n in (6, 8)] == re.findall(
            r"\d,\d+", row(text, start)
        )
    for start, value in zip(
        ("Kết quả 1 ", "Kết quả 3 ", "Kết quả 6 ", "Kết quả 12 ", "Độ dao động sáu", "Giá gần"),
        pg.one_feature().values(),
        strict=True,
    ):
        assert number(value, 3) in row(text, start), start
    m = pg.money()
    for start, key in (
        ("Nhóm được chấm cao nhất", "nhom_cao"),
        ("Nhóm cao nhất, sau phí", "nhom_cao_sau_phi"),
        ("Mua đều cả 373 mã", "tat_ca"),
        ("Nhóm được chấm thấp nhất", "nhom_thap"),
    ):
        assert f"-{abs(100 * m[key]):.0f}%" in row(text, start)
    assert (m["so_ky"], m["thang_ky"], round(100 * m["doi_hang"])) == (8, 4, 75)
    assert f"t={number(m['t'], 1)}" in text


def test_bai_g10_tin_dung():
    text, c = page("10-tin-dung"), pg.credit()
    for start, key in (
        ("Chỉ nhìn một cột", "auc_mot_cot"),
        ("Logistic regression", "auc_logistic"),
        ("Gradient boosting |", "auc_cay"),
        ("Gradient boosting, thêm", "auc_them_nhan_than"),
    ):
        assert number(c[key], 2) in row(text, start)
    assert round(100 * c["dung"]) == 82 and round(100 * c["bat_duoc"]) == 36
    assert [round(100 * c["muoi_nhom"][i]) for i in (0, -1)] == [5, 71]
    for start, cut in (("Duyệt hết", 1.1), ("50%", 0.5), ("20%", 0.2), ("15%", 0.15), ("5%", 0.05)):
        earn, share = pg.credit_profit(cut)
        assert re.search(rf"\| {start} \| {100 * share:.0f}% \| .?{number(earn, 1)} triệu", text), (
            start
        )
    cut, earn, share = pg.best_cut()
    cells = row(text, "11%")
    assert (
        cut == pytest.approx(0.11) and number(earn, 1) in cells and f"{100 * share:.0f}%" in cells
    )


def test_bai_g11_model_cu_dan():
    text = page("11-gian-lan")
    assert (0.9 * 100, 0.01 * 99_900) == pytest.approx((90, 999)) and "1.089" in text
    r = pg.cat_and_mouse()
    once, monthly = r["mot_lan"], r["hang_thang"]
    assert once[:3].mean() > 0.7 and once[3:].mean() < 0.5
    assert monthly[-4:].mean() > once[-4:].mean() + 0.15


def test_bai_g13_day_gia():
    text = page("13-khop-lenh")
    for order, impact in ((0.5, "0,2%"), (5, "0,6%"), (12.5, "1%"), (50, "2%")):
        assert 2 * (order / 50) ** 0.5 == pytest.approx(
            float(impact[:-1].replace(",", ".")), abs=0.04
        )
        assert impact in row(text, f"{order:g} tỷ".replace(".", ","))


def test_bai_g14_goi_cho_ai():
    text, r = page("14-san-pham"), pg.who_to_call()
    assert round(r["ngau_nhien"], -1) == 260 and round(r["tat_ca"], -1) == 2660
    assert round(r["de_roi_nhat"], -1) == -150 and round(r["goi_co_ich"], -1) == 1250
    for shown in ("260", "-150", "1.250", "2.660"):
        assert shown in text
    assert 100 - 100 == 0 and 200 / 300 == pytest.approx(2 / 3)


def test_bai_g15_gio_hoc():
    text = page("15-nghe")
    table = text[text.index("| Việc | Giờ") : text.index("Gần một nửa")]
    hours = [int(x) for x in re.findall(r"\| (\d+) \|", table)]
    assert sum(hours) == 26 * 5 == 130
    before_g = [p for p in LESSONS if p.parent.name[0] in "abcdef" and p.parent != DOCS]
    assert f"Đọc bài 0 và phần A tới F, {len(before_g) + 1} bài" in text


def test_du_an_h1():
    text = page("01-danh-muc-ao")
    orders, prices = h1.read("so-lenh.csv"), h1.read("bang-gia.csv")
    for r in h1.replay(orders, prices):
        day = f"{int(r['ngay'][8:])}/{int(r['ngay'][5:7])}"
        cells = row(text, f"{day} |")
        assert number(r["gia_tri"] / 1e6, 2) in cells and number(r["tiet_kiem"] / 1e6, 2) in cells
    assert 500 * (27_000 - 30_000) - 22_500 - 33_750 == -1_556_250 and "1.556.250" in text
    first, last = orders[0], prices[-1]
    for wrong in (
        [{**first, "so_luong": "999999"}],
        [{**first, "viec": "mau"}],
        [{**first, "ngay": "04/01/2027"}],
        [{**first, "ngay": "2027-03-01"}],
        [{**first, "gia": "20.000"}],
    ):
        with pytest.raises(ValueError):
            h1.replay(wrong, prices)
    with pytest.raises(ValueError, match="thiếu giá"):
        h1.replay(
            orders, [p for p in prices if (p["ngay"], p["mon"]) != ("2027-01-25", last["mon"])]
        )
    assert h1.replay([{**first, "viec": " Mua "}], prices)
    cash = {**first, "viec": "bán", "so_luong": "0", "gia": "0", "phi": "-450000"}  # cổ tức
    assert h1.replay([first, cash], prices)[-1]["gia_tri"] - h1.replay([first], prices)[-1][
        "gia_tri"
    ] == pytest.approx(450_000)
    assert h1.odd_prices(orders, prices) == []
    assert len(h1.odd_prices([{**first, "gia": "2000"}], prices)) == 1


def test_du_an_h2(tmp_path):
    text = page("02-dashboard")
    days, prices = h2.from_repo()
    for name, start in (
        ("VN-Index", "VN-Index"),
        ("Vàng SJC", "Vàng SJC"),
        ("Bitcoin", "Bitcoin, đổi"),
        ("USD tiền mặt", "USD tiền mặt"),
        ("Tiết kiệm 5%", "Tiết kiệm 5%"),
    ):
        s, cells = h2.summary(days, prices[name]), row(text, start)
        assert f"| {s['thanh']:.0f} |" in cells and f"{100 * s['roi']:.0f}%" in cells, name
        assert (
            signed(100 * s["moi_nam"], 1).replace("{,}", ",").strip("$").replace("\\", "") in cells
        )
    notes = h2.check(days, prices, days[-1])
    assert [re.search(r"[+-]\d+%", n)[0] for n in notes] == ["-63%", "+163%"]
    assert "−63%" in text and "+163%" in text
    assert "<svg" in h2.page(days, prices, days[-1])
    file = tmp_path / "a.csv"
    for wrong in ("10\n2027-01-10,0", "10\n2027-01-10,", "10", "1.580\n2027-01-10,1.602"):
        file.write_text(f"ngay,x\n2027-01-03,{wrong}\n")
        with pytest.raises(ValueError):
            h2.load(file)
    file.write_text("\ufeffngay,x\n2027-01-03,1580\n2027-01-10,160\n")  # thiếu một số 0
    days, prices = h2.load(file)
    assert h2.summary(days, prices["x"])["moi_nam"] is None
    assert "chưa đủ 1 năm" in h2.page(days, prices, days[-1])
    assert "gõ nhầm" in h2.check(days, prices, days[-1])[0]
    assert "tương lai" in h2.check(days, prices, days[0])[0]


@needs_prices
def test_du_an_h3():
    text, r = page("03-backtest"), h3.honest()
    assert r["so_quy_tac_da_thu"] == 15 and r["chon"] == (2, 20)
    for start, a, b in (
        ("Quy tắc (2, 20)", r["phan_dau"], r["phan_sau"]),
        ("Mua rồi để yên", r["de_yen_dau"], r["de_yen_sau"]),
    ):
        cells = row(text, start)
        assert all(f"+{100 * x['lai']:.0f}%" in cells for x in (a, b))
    assert number(r["phan_sau"]["sharpe"], 2) in row(text, "Sharpe của quy tắc")
    assert number(r["de_yen_sau"]["sharpe"], 2) in row(text, "Sharpe của để yên")
    assert r["phan_sau"]["so_lan_mua"] == 38 and round(100 * r["hon_ngau_nhien"]) == 71
    assert r["so_cach_doi_lich"] == 989 and "989 cách dời" in text and "71% số cách dời" in text
    assert round(100 * r["phan_sau_truoc_phi"]) == 40


def test_du_an_h3_khong_nhin_truoc():
    price = np.array([10.0, 11, 12, 13, 9, 8, 7, 12, 13, 14])
    hold = h3.signal(price, 1, 2)
    changed = price.copy()
    changed[6:] = 99
    assert np.array_equal(hold[:7], h3.signal(changed, 1, 2)[:7])
    text, first, later = page("03-backtest"), 0, 0
    for seed in range(300):  # chuỗi ngẫu nhiên: cặp được chọn hơn để yên bao nhiêu lần
        r = h3.honest(seed=seed)
        first += r["phan_dau"]["lai"] > r["de_yen_dau"]["lai"]
        later += r["phan_sau"]["lai"] > r["de_yen_sau"]["lai"]
    assert (round(first / 3), round(later / 3)) == (47, 30)
    assert "47% số chuỗi" in text and "chỉ còn 30%" in text


def test_du_an_h4():
    text, r = page("04-tin-dung"), h4.run()
    assert r["so_dong"] == [18_000, 6_000, 6_000]
    assert number(r["auc"]["logistic"], 2) in row(text, "Logistic regression |")
    assert number(r["auc"]["cay"], 2) in row(text, "Gradient boosting, đã")
    for i, (guess, real) in enumerate(r["do_khop"], 1):
        assert re.search(rf"\| {i}\b.*\| {100 * guess:.0f}% \| {100 * real:.0f}% \|", text), i
    assert r["nguong"] == pytest.approx(0.13)
    assert round(100 * r["duyet"]) == 39 and "39% số đơn" in text
    assert f"{number(100 * r['vo_no_trong_nhom_duyet'], 1)}% không trả" in text
    for start, key in (
        ("Duyệt hết", "lai_neu_duyet_het"),
        ("Logistic, cũng", "lai_logistic"),
        ("Model cuối", "lai_moi_don"),
    ):
        assert number(r[key], 2) in row(text, start)
    for start, key in (
        ("Nam", "nam"),
        ("Nữ", "nữ"),
        ("Dưới 30", "dưới 30 tuổi"),
        ("Từ 30", "từ 30 tuổi"),
    ):
        *rates, count = r["nhom"][key]
        assert [f"{100 * x:.0f}%" for x in rates] == re.findall(r"\d+%", row(text, start))
        assert "tuổi" not in key or f"{count:,}".replace(",", ".") in text
    for i, at in ((0, "nhóm 1 đoán 7% mà thật 12%"), (2, "nhóm 3 đoán 20% mà thật 11%")):
        guess, real = r["do_khop_logistic"][i]
        assert (
            at == f"nhóm {i + 1} đoán {100 * guess:.0f}% mà thật {100 * real:.0f}%" and at in text
        )
    assert r["psi"] < 0.01


def test_du_an_h5():
    text = page("05-hoi-dap-bao-cao")
    pages = h5.read(h5.SAMPLE)
    r = h5.grade(h5.Search(pages))
    good = sum(a == b for _, a, b, *_ in r["dong"] if a)
    total = sum(a is not None for _, a, *_ in r["dong"])
    assert len(pages) == 10 and f"{good} trên {total} câu" in text
    assert f"{r['biet_tu_choi']} trên {r['khong_co_dap_an']} câu" in text
    for _, right, *_ in r["dong"]:
        assert right is None or 1 <= right <= 10
    # báo cáo mẫu phải tự khớp: tài sản bằng nguồn vốn, và cộng các dòng ra đúng tổng
    rows = [
        [int(x.replace(".", "")) for x in re.findall(r"\d[\d.]*\d", y)]
        for y in pages[2].splitlines()
    ]
    assert [sum(x[i] for x in rows[2:7]) for i in (0, 1)] == rows[7] == [2_116_550, 2_006_300]
    rows = [
        [int(x.replace(".", "")) for x in re.findall(r"\d[\d.]*\d", y)]
        for y in pages[3].splitlines()
    ]
    assert [sum(x[i] for x in rows[2:6]) for i in (0, 1)] == rows[6] == [2_116_550, 2_006_300]
    flow = [int(re.search(r"([\d.]+);", y)[1].replace(".", "")) for y in pages[5].splitlines()[2:]]
    run, buy, back, debt, dividend, change = flow
    assert run - buy + back + debt - dividend == change == 120_500 - 98_200
    assert h5.almost_empty(["", *pages[:1]]) == [1]
    nfd = unicodedata.normalize("NFD", "Vốn chủ sở hữu là bao nhiêu?")
    assert h5.Search(pages).top(nfd)[0][0] == 4
    assert 180 / 1_320 == pytest.approx(0.136, abs=0.001)


def test_phu_luc_2_khop_voi_bai():
    text = page("02-thue-phi")
    assert "350 triệu đồng" in text and "350 triệu" in page("01-tiet-kiem")
    for name, part in (
        ("07-vang", "chưa thu"),
        ("08-bat-dong-san", "183 ngày"),
        ("13-huu-tri-bao-hiem", "3 triệu một tháng"),
        ("08-bat-dong-san", "1 tỷ đồng một năm"),
    ):
        assert part in page(name), (name, part)
