"""Mọi con số của phần D. Bài giảng, hình vẽ và test cùng lấy số từ đây.

Chạy: ``uv run python scripts/tinh_phan_d.py``. Phần dùng giá cổ phiếu cần tải dữ liệu trước.
"""

from functools import cache

import numpy as np
import pandas as pd
import thi_nghiem as tn
import tinh_phan_a as pa

# D2


def end_result() -> dict[str, float]:
    """Mỗi mã có trên HOSE cuối 2021: lãi lỗ tới 24/12/2026, tính cả cổ tức."""
    return dict(zip(pa.codes(), pa.wealth()[:, -1] - 1, strict=True))


def ratio(name: str, year: str) -> dict[str, float]:
    table = tn.rows("dinh-gia-tung-ma.csv")
    return {
        r["ma"]: float(r["gia_tri"]) for r in table if r["ten"] == name and r["ngay"][:4] == year
    }


def cheap_groups(name: str, groups: int = 4) -> list[dict[str, float]]:
    """Xếp các mã theo P/E hoặc P/B cuối 2021 từ thấp tới cao, chia đều, xem năm năm sau ra sao."""
    end, value = pd.Series(end_result()), pd.Series(ratio(name, "2021"))
    label = pd.qcut(value, groups, labels=False)
    out = []
    for i in range(groups):
        part = value[label == i]
        gain = end[part.index]
        out.append(
            {
                "so_ma": len(part),
                "tu": float(part.min()),
                "toi": float(part.max()),
                "giua": float(gain.median()),
                "trung_binh": float(gain.mean()),
                "mat_hon_nua": float((gain < -0.5).mean()),
            }
        )
    return out


def ratios_now() -> dict[str, float]:
    pe, pb = ratio("pe", "2026"), ratio("pb", "2026")
    both = np.array([pb[c] / pe[c] for c in pe if c in pb])
    return {
        "pe_giua": float(np.median(list(pe.values()))),
        "pb_giua": float(np.median(list(pb.values()))),
        "pb_duoi_1": float((np.array(list(pb.values())) < 1).mean()),
        "roe_giua": float(np.median(both)),
        "so_ma": len(pb),
    }


# D3


def forever(cash: float, rate: float, growth: float = 0.0) -> float:
    """Giá trị hôm nay của một dòng tiền nhận mãi mãi, lần đầu sau một năm."""
    return cash / (rate - growth)


def cafe(growth: float, rate: float = 0.12, cash: float = 100, later: float = 0.03) -> dict:
    """Quán cà phê: năm năm đầu tiền mặt tăng ``growth``, sau đó tăng ``later`` mãi mãi."""
    flow = [cash * (1 + growth) ** k for k in range(5)]
    now = [c / (1 + rate) ** (k + 1) for k, c in enumerate(flow)]
    tail = forever(flow[-1] * (1 + later), rate, later)
    return {
        "tien": flow,
        "quy_ve": now,
        "nam_nam": sum(now),
        "phan_sau": tail / (1 + rate) ** 5,
        "tong": sum(now) + tail / (1 + rate) ** 5,
    }


def cafe_range(times: int = 100_000, seed: int = 0) -> dict[str, float]:
    """Không chắc về các giả định thì giá trị nằm trong khoảng nào."""
    rng = np.random.default_rng(seed)
    grow, rate = rng.uniform(0.05, 0.15, times), rng.uniform(0.10, 0.14, times)
    later = rng.uniform(0.02, 0.04, times)
    value = sum(100 * (1 + grow) ** k / (1 + rate) ** (k + 1) for k in range(5))
    value += 100 * (1 + grow) ** 4 * (1 + later) / (rate - later) / (1 + rate) ** 5
    low, mid, high = np.percentile(value, [10, 50, 90])
    return {"thap": float(low), "giua": float(mid), "cao": float(high)}


# D4


def rsi(price: np.ndarray, n: int = 14) -> np.ndarray:
    """RSI theo cách làm trơn của Wilder."""
    move = np.diff(price)
    up, down = np.maximum(move, 0), np.maximum(-move, 0)
    out = np.full(len(price), np.nan)
    a, b = up[:n].mean(), down[:n].mean()
    out[n] = 100 - 100 / (1 + a / b)
    for i in range(n, len(move)):
        a, b = (a * (n - 1) + up[i]) / n, (b * (n - 1) + down[i]) / n
        out[i + 1] = 100 - 100 / (1 + a / b)
    return out


def after_signal(h: int = 20) -> dict[str, float]:
    """VN-Index ``h`` phiên sau khi RSI vừa chạm vùng dưới 30 hoặc trên 70, so với mọi phiên."""
    price, _, _ = tn.vn_index()
    value = rsi(price)
    later = np.full(len(price), np.nan)
    later[:-h] = price[h:] / price[:-h] - 1
    ok = ~np.isnan(value) & ~np.isnan(later)

    def first(mask: np.ndarray) -> np.ndarray:
        return later[mask & ~np.insert(mask[:-1], 0, False) & ok]

    low, high, every = first(value < 30), first(value > 70), later[ok]
    return {
        "moi_phien": float(every.mean()),
        "moi_phien_tang": float((every > 0).mean()),
        "duoi_30_lan": len(low),
        "duoi_30": float(low.mean()),
        "duoi_30_tang": float((low > 0).mean()),
        "duoi_30_te_nhat": float(low.min()),
        "tren_70_lan": len(high),
        "tren_70": float(high.mean()),
        "tren_70_tang": float((high > 0).mean()),
    }


def rsi_rule(start: str = "2018-01-01") -> dict[str, float]:
    """RSI xuống dưới 30 thì mua, lên trên 70 thì bán."""
    price, day, r = tn.vn_index()
    value, hold, h = rsi(price), np.zeros(len(price)), 0.0
    for i, x in enumerate(value):
        h = 1.0 if x < 30 else 0.0 if x > 70 else h
        hold[i] = h
    hold, keep = hold[:-1], day >= start
    return {
        "truoc_phi": tn.total((hold * r)[keep]),
        "sau_phi": tn.total(tn.after_costs(hold, r)[keep]),
        "de_yen": tn.total(r[keep]),
        "thoi_gian_giu": float(hold[keep].mean()),
        "lan_mua": int((np.diff(np.insert(hold, 0, 0.0))[keep] > 0).sum()),
    }


def four_charts(seed: int = 7, n: int = 250, real: int = 2) -> list[np.ndarray]:
    """Một đoạn VN-Index thật và ba đoạn do máy bốc thăm lại các mức tăng giảm của nó."""
    price, day, r = tn.vn_index()
    i = int(np.argmax(day >= "2023-06-01"))
    part, rng = r[i : i + n], np.random.default_rng(seed)
    out = [100 * np.cumprod(1 + rng.permutation(part)) for _ in range(3)]
    out.insert(real, 100 * np.cumprod(1 + part))
    return out


# D5


def beat_index(times: int = 40_000, seed: int = 0) -> dict[int, float]:
    """Bốc ngẫu nhiên n mã cuối 2021 rồi giữ nguyên: bao nhiêu phần trăm số lần hơn VN-Index."""
    end, rng = pa.wealth()[:, -1] - 1, np.random.default_rng(seed)
    index = month_index()
    goal, out = index[-1] / index[0] - 1, {1: 0.0}
    out[1] = float((end > goal).mean())
    for n in (5, 10, 20, 50):
        pick = [
            end[rng.random((2000, len(end))).argpartition(n, axis=1)[:, :n]].mean(1)
            for _ in range(times // 2000)
        ]
        out[n] = float((np.concatenate(pick) > goal).mean())
    return out


# D6


def month_index() -> np.ndarray:
    """VN-Index phiên cuối mỗi tháng, từ 12/2021 tới 12/2026."""
    last = {r["ngay"][:7]: float(r["vn_index"]) for r in tn.rows("vn-index-theo-ngay.csv")}
    return np.array([last[m] for m in sorted(last) if m >= "2021-12"])


def line(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    """Hồi quy y theo x: (beta, alpha)."""
    beta = float(np.cov(x, y, ddof=1)[0, 1] / np.var(x, ddof=1))
    return beta, float(y.mean() - beta * x.mean())


def by_month() -> tuple[np.ndarray, np.ndarray]:
    table, index = pa.wealth(), month_index()
    return table[:, 1:] / table[:, :-1] - 1, index[1:] / index[:-1] - 1


def one_stock(code: str) -> dict[str, float]:
    move, index = by_month()
    y = move[pa.codes().index(code)]
    beta, alpha = line(index, y)
    return {
        "beta": beta,
        "alpha": alpha,
        "r2": float(np.corrcoef(index, y)[0, 1] ** 2),
    }


@cache
def halves(cut: int = 30) -> dict[str, float]:
    """Beta và alpha đo ở 30 tháng đầu có lặp lại ở 30 tháng sau không."""
    move, index = by_month()
    move = move[(np.abs(move) > 0).mean(1) > 0.8]  # bỏ các mã hiếm khi giao dịch
    one = np.array([line(index[:cut], y[:cut]) for y in move])
    two = np.array([line(index[cut:], y[cut:]) for y in move])
    fifth, by_alpha = len(move) // 5, np.argsort(-one[:, 1])
    by_beta = np.argsort(-one[:, 0])
    top, high, low = by_alpha[:fifth], by_beta[:fifth], by_beta[-fifth:]
    return {
        "so_ma": len(move),
        "beta_lap_lai": float(np.corrcoef(one[:, 0], two[:, 0])[0, 1]),
        "alpha_lap_lai": float(np.corrcoef(one[:, 1], two[:, 1])[0, 1]),
        "alpha_cao_truoc": float(one[top, 1].mean()),
        "alpha_cao_sau": float(two[top, 1].mean()),
        "alpha_tat_ca_sau": float(two[:, 1].mean()),
        "beta_cao_truoc": float(one[high, 0].mean()),
        "beta_cao_sau": float(two[high, 0].mean()),
        "beta_thap_truoc": float(one[low, 0].mean()),
        "beta_thap_sau": float(two[low, 0].mean()),
        "beta_tat_ca_truoc": float(one[:, 0].mean()),
        "beta_tat_ca_sau": float(two[:, 0].mean()),
    }


def worst_month(cut: int = 30) -> dict[str, float]:
    """Tháng 3/2026: nhóm beta cao và nhóm beta thấp, xếp bằng dữ liệu của 30 tháng đầu."""
    move, index = by_month()
    move = move[(np.abs(move) > 0).mean(1) > 0.8]
    beta = np.array([line(index[:cut], y[:cut])[0] for y in move])
    order, fifth, i = np.argsort(-beta), len(move) // 5, cut + int(index[cut:].argmin())
    return {
        "thang_thu": i + 1,
        "vn_index": float(index[i]),
        "beta_cao": float(move[order[:fifth], i].mean()),
        "beta_thap": float(move[order[-fifth:], i].mean()),
    }


if __name__ == "__main__":
    for name in ("pe", "pb"):
        print("\ncheap_groups", name)
        for g in cheap_groups(name):
            print("  ", {k: round(v, 3) for k, v in g.items()})
    for g in (0.10, 0.05, 0.0):
        d = cafe(g)
        print("cafe", g, {k: np.round(v, 1) for k, v in d.items()})
    print("cafe_range", cafe_range())
    for r in (0.10, 0.12, 0.14):
        print(
            "cafe lai suat",
            r,
            round(cafe(0.10, r)["tong"]),
            round(cafe(0.10, r, later=0.05)["tong"]),
        )
    for h in (5, 20, 60):
        print("after_signal", h, {k: round(v, 4) for k, v in after_signal(h).items()})
    print("rsi_rule", rsi_rule())
    print("beat_index", beat_index())
    for c in "VCB FPT VNM HPG MWG VIC SSI REE".split():
        print(c, {k: round(v, 4) for k, v in one_stock(c).items()})
    print("ratios_now", ratios_now(), "\nhalves", halves(), "\nworst_month", worst_month())
