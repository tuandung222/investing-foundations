"""Tải dữ liệu giá về máy bạn, để chạy lại các phép tính trong bài.

Chạy: ``uv run python scripts/tai_du_lieu.py``.

Yahoo Finance ghi trong robots.txt là không muốn chương trình tự động truy cập, nên script bỏ qua
phần đó: thiếu giá vàng thế giới và hai quỹ của Mỹ. Đọc điều khoản của họ rồi mà vẫn muốn tải thì
thêm ``--yahoo`` ở cuối lệnh.

Repo không đăng lại các file này, vì đó là dữ liệu của VNDIRECT, Yahoo Finance và Coinbase.
Hãy dùng cho việc học của riêng bạn, và xem điều khoản của nơi cung cấp nếu định dùng vào việc khác.
Chạy mất vài phút, vì script cố ý đi chậm. Nơi nào từ chối thì dừng lại, đừng tìm cách vượt qua.
"""

import csv
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import UTC, datetime, timedelta
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "du-lieu" / "tai-ve"
FIRST, LAST = "2017-08-24", "2026-12-24"  # cố định ngày cuối để ra đúng các con số trong bài
CHART = "https://dchart-api.vndirect.com.vn/dchart/history"
PRICES = "https://api-finfo.vndirect.com.vn/v4/stock_prices"
RATIOS = "https://api-finfo.vndirect.com.vn/v4/ratios"
FOREIGN = "https://api-finfo.vndirect.com.vn/v4/foreigns"
OWN = "https://api-finfo.vndirect.com.vn/v4/proprietary_trading"
MARKET = "https://api-finfo.vndirect.com.vn/v4/vnmarket_prices"
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/"
COINBASE = "https://api.exchange.coinbase.com/products/"
WHO = {"User-Agent": "investing-foundations-lesson/1.0"}  # nói thật mình là script
WITH_YAHOO = "--yahoo" in sys.argv
YEAR_ENDS = [f"{y}-12-31" for y in range(2021, 2026)] + [LAST]
# Lợi suất trái phiếu chính phủ Mỹ 10 năm, số Fed công bố, chép từ fred.stlouisfed.org.
US_10Y = dict(zip(YEAR_ENDS, (1.52, 3.88, 3.88, 4.58, 4.18, 5.02), strict=True))


def ask(url: str, **params):
    query = urllib.parse.urlencode(params, safe=":~,")
    request = urllib.request.Request(f"{url}?{query}", headers=WHO)
    time.sleep(0.2)  # đi chậm một chút cho nhẹ máy chủ của người ta
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=30) as reply:
                return json.load(reply)
        except urllib.error.HTTPError as error:
            if error.code in (401, 403, 429) or attempt == 2:  # bị từ chối thì thôi, không thử lại
                raise
        except OSError:
            if attempt == 2:
                raise
        time.sleep(2)
    raise AssertionError


def write(name: str, header: list[str], rows: list[tuple]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / name).open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    print(f"{name}: {len(rows)} dòng")


def index_by_day(symbol: str = "VNINDEX") -> list[tuple[str, float]]:
    start = datetime.fromisoformat(FIRST).replace(tzinfo=UTC)
    end = datetime.fromisoformat(LAST).replace(tzinfo=UTC) + timedelta(days=1)
    d = ask(
        CHART,
        resolution="D",
        symbol=symbol,
        **{"from": int(start.timestamp()), "to": int(end.timestamp())},
    )
    days = [datetime.fromtimestamp(t, UTC).strftime("%Y-%m-%d") for t in d["t"]]
    return [(x, c) for x, c in zip(days, d["c"], strict=True) if FIRST <= x <= LAST]


def seconds(day: str) -> int:
    return int(datetime.fromisoformat(day).replace(tzinfo=UTC).timestamp())


def yahoo(symbol: str, first: str, adjusted: bool = False) -> dict[str, float]:
    """Giá đóng cửa từng ngày. ``adjusted`` là giá đã cộng lại cổ tức."""
    span = {"period1": seconds(first), "period2": seconds(LAST) + 86400, "interval": "1d"}
    d = ask(YAHOO + urllib.parse.quote(symbol), **span)["chart"]["result"][0]
    quote = d["indicators"]["adjclose" if adjusted else "quote"][0]
    close = quote["adjclose" if adjusted else "close"]
    days = [datetime.fromtimestamp(t, UTC).strftime("%Y-%m-%d") for t in d["timestamp"]]
    return {x: c for x, c in zip(days, close, strict=True) if c is not None and x <= LAST}


def coinbase(pair: str, first: str) -> dict[str, float]:
    """Giá đóng cửa từng ngày theo giờ UTC. Ngày cuối lấy 23/12, ngày gần nhất đã trọn 24 giờ."""
    day, stop, out = datetime.fromisoformat(first), datetime(2026, 12, 23), {}
    while day <= stop:
        end = min(day + timedelta(days=299), stop)
        span = {"start": day.strftime("%Y-%m-%d"), "end": end.strftime("%Y-%m-%d")}
        for row in ask(f"{COINBASE}{pair}/candles", granularity=86400, **span):
            out[datetime.fromtimestamp(row[0], UTC).strftime("%Y-%m-%d")] = row[4]
        day = end + timedelta(days=1)
        time.sleep(0.2)
    return dict(sorted(out.items()))


def last_of_month(price: dict[str, float]) -> dict[str, float]:
    return {day[:7]: value for day, value in sorted(price.items())}


def month_ends() -> list[tuple]:
    """Giá cuối tháng của năm thứ, từ tháng 8/2017."""
    first = "2017-08-01"
    names = ("VNINDEX", "VN30", "E1VFVN30")
    series = [last_of_month(dict(index_by_day(n))) for n in names]
    gold = last_of_month(yahoo("GC=F", first)) if WITH_YAHOO else {}  # không tải thì để trống
    series += [gold, last_of_month(coinbase("BTC-USD", first))]
    return [(m, *(round(s[m], 2) if m in s else "" for s in series)) for m in sorted(series[0])]


def abroad() -> list[tuple]:
    """Giá cuối năm của SPY, TLT (đã cộng cổ tức), lợi suất Mỹ 10 năm, ETH và SOL."""
    first = "2021-12-01"
    series = [yahoo("SPY", first, adjusted=True), yahoo("TLT", first, adjusted=True), US_10Y]
    series += [coinbase("ETH-USD", first), coinbase("SOL-USD", first)]
    return [
        (end, *(round(s[max(d for d in s if d <= end)], 2) for s in series)) for end in YEAR_ENDS
    ]


def stocks(day: str, floor: str = "HOSE") -> dict[str, dict]:
    """Mọi cổ phiếu có trên một sàn vào ĐÚNG ngày đó, không phải danh sách của hôm nay."""
    d = ask(PRICES, q=f"date:{day}~floor:{floor}", size=2000)["data"]
    return {r["code"]: r for r in d if r["type"] == "STOCK"}


def reference_changes(days: list[str]) -> list[tuple]:
    with ThreadPoolExecutor(2) as pool:
        table = list(pool.map(stocks, days))
    out = []
    for day, before, today in zip(days[1:], table, table[1:], strict=False):
        for code in sorted(before.keys() & today.keys()):
            old, new = before[code]["close"], today[code]
            if abs(new["basicPrice"] - old) > 1e-6:
                out.append((day, code, old, new["basicPrice"], new["close"]))
    return out


def since_2021() -> list[tuple]:
    start = stocks("2021-12-31")
    now = {f: stocks(LAST, f) for f in ("HNX", "UPCOM", "HOSE")}
    latest = {code: r for floor in now.values() for code, r in floor.items()}

    def last_price(code: str) -> dict:
        if code in latest:
            return latest[code]
        d = ask(PRICES, q=f"code:{code}~date:lte:{LAST}", size=1, sort="date:desc")["data"]
        return d[0]

    with ThreadPoolExecutor(2) as pool:
        final = list(pool.map(last_price, sorted(start)))
    return [
        (code, start[code]["adClose"], r["date"], r["floor"], r["adClose"])
        for code, r in zip(sorted(start), final, strict=True)
    ]


def by_month(days: list[str]) -> list[tuple]:
    """Giá điều chỉnh cuối mỗi tháng của các cổ phiếu có trên HOSE vào cuối năm 2021."""
    ends = sorted({d[:7]: d for d in days if d >= "2021-12"}.values())
    start = stocks("2021-12-31")
    jobs = [(day, floor) for day in ends for floor in ("HNX", "UPCOM", "HOSE")]
    with ThreadPoolExecutor(2) as pool:
        table = list(pool.map(lambda job: stocks(*job), jobs))
    return sorted(
        (day[:7], code, r["adClose"])
        for (day, _), found in zip(jobs, table, strict=True)
        for code, r in found.items()
        if code in start
    )


def every_day(days: list[str]) -> list[tuple]:
    """Giá đóng cửa, giá tham chiếu và giá điều chỉnh của mọi cổ phiếu HOSE, từng phiên."""
    with ThreadPoolExecutor(2) as pool:
        table = list(pool.map(stocks, days))
    return [
        (day, code, r["close"], r["basicPrice"], r["adClose"])
        for day, found in zip(days, table, strict=True)
        for code, r in sorted(found.items())
    ]


def foreign_flow() -> list[tuple]:
    """Mỗi phiên của HOSE: khối ngoại mua, bán, và giá trị giao dịch cả sàn, đều là tỷ đồng."""
    q = f"code:STOCK_HOSE~tradingDate:gte:{FIRST}~tradingDate:lte:{LAST}"
    flow = {r["tradingDate"]: r for r in ask(FOREIGN, q=q, size=5000)["data"]}
    q = f"code:VNINDEX~date:gte:{FIRST}~date:lte:{LAST}"
    market = {r["date"]: r["accumulatedVal"] for r in ask(MARKET, q=q, size=5000)["data"]}
    return [
        (d, *(round(x / 1e9, 3) for x in (flow[d]["buyVal"], flow[d]["sellVal"], market[d])))
        for d in sorted(flow.keys() & market.keys())
    ]


def own_account() -> list[tuple]:
    """Tự doanh của các công ty chứng khoán trên HOSE trong năm 2026, tỷ đồng."""
    q = f"code:VNINDEX~date:gte:2026-01-01~date:lte:{LAST}"
    rows = ask(OWN, q=q, size=400)["data"]
    return sorted(
        (r["date"], round(r["buyingVal"] / 1e9, 3), round(r["sellingVal"] / 1e9, 3)) for r in rows
    )


def traded_value(days: list[str]) -> list[tuple]:
    """Giá trị khớp lệnh trung bình một phiên của từng cổ phiếu HOSE, tỷ đồng."""
    with ThreadPoolExecutor(2) as pool:
        table = list(pool.map(stocks, days))
    codes = sorted(table[-1])
    return [
        (c, round(sum(t[c]["nmValue"] for t in table if c in t) / len(days) / 1e9, 4))
        for c in codes
    ]


def valuations(day: str) -> list[tuple]:
    """P/E và P/B của từng cổ phiếu HOSE vào một ngày. Công ty đang lỗ thì không có P/E."""
    codes, out = sorted(stocks(day)), []
    for item, name in ((51006, "pe"), (51012, "pb")):
        for i in range(0, len(codes), 100):
            q = f"code:{','.join(codes[i : i + 100])}~itemCode:{item}~reportDate:{day}"
            out += [(day, r["code"], name, r["value"]) for r in ask(RATIOS, q=q, size=500)["data"]]
    return sorted(out)


def market_caps(day: str) -> list[tuple]:
    codes = sorted(stocks(day))
    out = []
    for i in range(0, len(codes), 100):
        q = f"code:{','.join(codes[i : i + 100])}~itemCode:51003~reportDate:{day}"
        out += [(day, r["code"], r["value"]) for r in ask(RATIOS, q=q, size=500)["data"]]
    return sorted(out)


if __name__ == "__main__":
    index = index_by_day()
    write("vn-index-theo-ngay.csv", ["ngay", "vn_index"], index)
    write("vn30-theo-ngay.csv", ["ngay", "vn30"], index_by_day("VN30"))
    head = ["thang", "vn_index", "vn30", "e1vfvn30", "vang_usd", "btc_usd"]
    write("gia-cuoi-thang.csv", head, month_ends())
    head = ["ngay", "spy", "tlt", "my_10_nam", "eth_usd", "sol_usd"]
    if WITH_YAHOO:
        write("gia-nuoc-ngoai-cuoi-nam.csv", head, abroad())
    else:
        print("bỏ qua phần của Yahoo Finance, xem ghi chú ở đầu file")
    q = "code:VIC~date:gte:2025-01-01~date:lte:2025-12-31"
    vic = sorted(ask(PRICES, q=q, size=400)["data"], key=lambda r: r["date"])
    head = ["ngay", "gia_tren_san", "gia_dieu_chinh"]
    write("vic-2025.csv", head, [(r["date"], r["close"], r["adClose"]) for r in vic])
    crash = stocks("2026-03-09")
    head = ["ma", "gia_tham_chieu", "gia_dong_cua", "gia_san"]
    rows = [(c, r["basicPrice"], r["close"], r["floorPrice"]) for c, r in sorted(crash.items())]
    write("hose-ngay-2026-03-09.csv", head, rows)
    head = ["ma", "gia_dieu_chinh_2021", "ngay_cuoi", "san_cuoi", "gia_dieu_chinh_cuoi"]
    write("hose-cuoi-2021.csv", head, since_2021())
    this_year = [d for d, _ in index if d >= "2025-12-31"]
    head = ["ngay", "ma", "gia_hom_truoc", "gia_tham_chieu", "gia_dong_cua"]
    write("dieu-chinh-gia-2026.csv", head, reference_changes(this_year))
    head = ["thang", "ma", "gia_dieu_chinh"]
    write("hose-2021-theo-thang.csv", head, by_month([d for d, _ in index]))
    head = ["ngay", "ma", "dong_cua", "tham_chieu", "dieu_chinh"]
    write("hose-2026-theo-ngay.csv", head, every_day(this_year))
    caps = market_caps("2025-12-31") + market_caps(LAST)
    write("von-hoa-hose.csv", ["ngay", "ma", "von_hoa"], caps)
    head = ["ngay", "ma", "ten", "gia_tri"]
    write("dinh-gia-tung-ma.csv", head, valuations("2021-12-31") + valuations(LAST))
    head = ["ngay", "ngoai_mua", "ngoai_ban", "ca_san"]
    write("khoi-ngoai-theo-ngay.csv", head, foreign_flow())
    write("tu-doanh-2026.csv", ["ngay", "mua", "ban"], own_account())
    head = ["ma", "gia_tri_mot_phien"]
    write("thanh-khoan-thang-12.csv", head, traded_value([d for d in this_year if d >= "2026-12"]))
    q = f"code:KOS~date:gte:2026-09-01~date:lte:{LAST}"
    kos = sorted(ask(PRICES, q=q, size=400)["data"], key=lambda r: r["date"])
    head = ["ngay", "dong_cua", "gia_tran", "gia_san", "khoi_luong"]
    rows = [(r["date"], r["close"], r["ceilingPrice"], r["floorPrice"], r["nmVolume"]) for r in kos]
    write("kos-2026.csv", head, rows)
