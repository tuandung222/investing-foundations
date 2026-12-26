"""Các thí nghiệm của phần G. Bài giảng, hình vẽ và test cùng lấy số từ đây.

Tải dữ liệu một lần bằng ``uv run python scripts/tai_du_lieu.py``, rồi chạy
``uv run python scripts/thi_nghiem.py`` để in lại mọi con số.
"""

import csv
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "du-lieu" / "tai-ve"
FEE, TAX = 0.0015, 0.001  # phí mỗi chiều, thuế lúc bán


def rows(name: str) -> list[dict[str, str]]:
    if not (DATA / name).exists():
        raise SystemExit("Chưa có dữ liệu. Chạy trước: uv run python scripts/tai_du_lieu.py")
    return list(csv.DictReader((DATA / name).open()))


def vn_index() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Giá đóng cửa, ngày của từng mức thay đổi, và mức thay đổi so với phiên trước."""
    table = rows("vn-index-theo-ngay.csv")
    price = np.array([float(r["vn_index"]) for r in table])
    day = np.array([r["ngay"] for r in table])
    return price, day[1:], price[1:] / price[:-1] - 1


def total(x: np.ndarray) -> float:
    return float(np.prod(1 + x) - 1)


def r2(actual: np.ndarray, guess: np.ndarray, baseline: np.ndarray | float) -> float:
    return float(1 - ((actual - guess) ** 2).sum() / ((actual - baseline) ** 2).sum())


def lag_corr(x: np.ndarray, k: int = 1) -> float:
    return float(np.corrcoef(x[k:], x[:-k])[0, 1])


def splits() -> dict[str, float]:
    """G2: những lần sở điều chỉnh giá tham chiếu trong năm 2026."""
    table = rows("dieu-chinh-gia-2026.csv")
    raw = np.array([float(r["gia_dong_cua"]) / float(r["gia_hom_truoc"]) - 1 for r in table])
    real = np.array([float(r["gia_dong_cua"]) / float(r["gia_tham_chieu"]) - 1 for r in table])
    fake = raw < -0.075
    return {
        "lan": len(table),
        "ma": len({r["ma"] for r in table}),
        "roi_gia": int(fake.sum()),
        "roi_gia_ma_that_ra_tang": int((fake & (real > 0)).sum()),
        "that_su_qua_bien_do": int((fake & (real < -0.071)).sum()),
    }


def vic_2025() -> dict[str, float]:
    table = rows("vic-2025.csv")
    out = {}
    for name in ("gia_tren_san", "gia_dieu_chinh"):
        p = np.array([float(r[name]) for r in table])
        out[name] = total(p[1:] / p[:-1] - 1)
        out[name + "_dao_dong"] = float((p[1:] / p[:-1] - 1).std())
    return out


def fat_tails() -> dict[str, float]:
    _, _, r = vn_index()
    z = np.abs((r - r.mean()) / r.std())
    n = len(r)
    return {
        "so_phien": n,
        "do_lech_chuan": float(r.std()),
        "qua_3": int((z > 3).sum()),
        "qua_4": int((z > 4).sum()),
        "ly_thuyet_3": n * 0.0026998,
        "ly_thuyet_4": n * 0.00006334,
    }


def survivors() -> dict[str, float]:
    """G3: mua đều mọi mã có trên HOSE ngày 31/12/2021."""
    table = rows("hose-cuoi-2021.csv")
    gain = np.array(
        [float(r["gia_dieu_chinh_cuoi"]) / float(r["gia_dieu_chinh_2021"]) - 1 for r in table]
    )
    alive = np.array([r["ngay_cuoi"] == "2026-12-24" and r["san_cuoi"] == "HOSE" for r in table])
    out = {"tat_ca": len(table), "con_lai": int(alive.sum()), "da_roi": int((~alive).sum())}
    for name, mask in (("tat_ca", alive | ~alive), ("con_lai", alive), ("da_roi", ~alive)):
        out[f"{name}_tb"] = float(gain[mask].mean())
        out[f"{name}_giua"] = float(np.median(gain[mask]))
    return out


def random_walk(seed: int = 0, n: int = 2500) -> dict[str, float]:
    """G4: giá đi hoàn toàn ngẫu nhiên, dự báo bằng cách chép lại giá hôm trước."""
    price = 1000 * np.exp(np.cumsum(np.random.default_rng(seed).normal(0, 0.012, n)))
    r = price[1:] / price[:-1] - 1
    return {
        "r2_gia": r2(price[1:], price[:-1], price[1:].mean()),
        "dung_chieu": float((np.sign(r[1:]) == np.sign(r[:-1])).mean()),
    }


def forecast_series(lags: int = 5, start: str = "2021-01-01") -> tuple[np.ndarray, ...]:
    """G4: hồi quy tuyến tính trên 5 phiên trước, mỗi ngày học lại, chỉ dùng quá khứ.

    Trả về giá (dài hơn một phần tử), lợi suất dự báo, trung bình quá khứ, và ngày.
    """
    price, day, r = vn_index()
    x = np.column_stack([r[lags - k - 1 : -k - 1] for k in range(lags)])
    y, first = r[lags:], int(np.argmax(day[lags:] >= start))
    guess, mean = np.zeros(len(y)), np.zeros(len(y))
    for i in range(first, len(y)):
        a = np.column_stack([np.ones(i), x[:i]])
        w = np.linalg.lstsq(a, y[:i], rcond=None)[0]
        guess[i], mean[i] = w[0] + x[i] @ w[1:], y[:i].mean()
    return price[lags + first :], guess[first:], mean[first:], day[lags + first :]


def forecast() -> dict[str, float]:
    price, guess, mean, _ = forecast_series()
    today, tomorrow = price[:-1], price[1:]
    y = tomorrow / today - 1
    return {
        "so_phien": len(y),
        "r2_gia": r2(tomorrow, today * (1 + guess), tomorrow.mean()),
        "r2_gia_chep": r2(tomorrow, today, tomorrow.mean()),
        "sai_chep": float(np.abs(y).mean()),
        "rmse_chep": float(np.sqrt(((tomorrow - today) ** 2).mean())),
        "rmse_trung_binh": float(tomorrow.std()),
        "gia_trung_binh": float(tomorrow.mean()),
        "r2_loi_suat": r2(y, guess, mean),
        "dung_chieu": float(((guess > 0) == (y > 0)).mean()),
        "luon_doan_tang": float((y > 0).mean()),
    }


def after_costs(hold: np.ndarray, r: np.ndarray) -> np.ndarray:
    move = np.diff(np.insert(hold, 0, 0.0))
    return hold * r - (move > 0) * FEE - (move < 0) * (FEE + TAX)


def follow_yesterday(start: str = "2018-01-01") -> dict[str, float]:
    """G4: hôm nay tăng thì mai giữ, hôm nay giảm thì mai đứng ngoài."""
    _, day, r = vn_index()
    hold = np.insert((r > 0).astype(float)[:-1], 0, 0.0)
    c, years = r - r.mean(), np.array([d[:4] for d in day])
    keep = day >= start
    return {
        "chua_phi": total((hold * r)[keep]),
        "sau_phi": total(after_costs(hold, r)[keep]),
        "vn_index": total(r[keep]),
        "lan_mua_ban": int((np.diff(np.insert(hold, 0, 0.0))[keep] != 0).sum()),
        "sau_ngay_tang": float(r[keep][hold[keep] == 1].mean()),
        "sau_ngay_giam": float(r[keep][hold[keep] == 0].mean()),
        "tu_tuong_quan": lag_corr(r),
        "nguong": 2 / len(r) ** 0.5,
        "nguong_noi": 2 * float((c[1:] ** 2 * c[:-1] ** 2).sum() ** 0.5 / (c**2).sum()),
        **{f"rieng_{y}": lag_corr(r[years == y]) for y in ("2018", "2020", "2024", "2025")},
    }


def volatility(h: int = 20, start: str = "2021-01-01") -> dict[str, float]:
    """G5: đoán độ dao động của 20 phiên tới. Đơn vị là phần trăm một ngày."""
    _, day, r = vn_index()
    r, n = 100 * r, len(r)
    ends = range(h, n - h + 1)
    past = np.array([r[i - h : i].std() for i in ends])
    future = np.array([r[i : i + h].std() for i in ends])
    ret_past = np.array([r[i - h : i].sum() for i in ends])
    ret_future = np.array([r[i : i + h].sum() for i in ends])
    when = day[h : n - h + 1]
    out = {"doan": len(past[::h])}
    p, f = past[::h], future[::h]
    for name, group in zip(("em", "vua", "dong"), np.array_split(np.argsort(p), 3), strict=True):
        out[f"{name}_truoc"], out[f"{name}_sau"] = float(p[group].mean()), float(f[group].mean())
    out["tuong_quan_dao_dong"] = float(np.corrcoef(p, f)[0, 1])
    out["tuong_quan_chieu"] = float(np.corrcoef(ret_past[::h], ret_future[::h])[0, 1])
    out["tu_tuong_quan_do_lon"] = lag_corr(np.abs(r))
    ewma = np.zeros(n + 1)
    ewma[h] = r[:h].var()
    for i in range(h, n):
        ewma[i + 1] = 0.94 * ewma[i] + 0.06 * r[i] ** 2
    first = int(np.argmax(when >= start))
    mix, usual = np.full(len(past), np.nan), np.full(len(past), np.nan)
    for j in range(first, len(past)):
        k = j - h + 1  # chỉ học từ những đoạn đã kết thúc trước ngày đứng dự báo
        w = np.linalg.lstsq(np.column_stack([np.ones(k), past[:k]]), future[:k], rcond=None)[0]
        mix[j], usual[j] = w[0] + w[1] * past[j], future[:k].mean()
    out["muc_chung"] = float(usual[-1])
    starts = [slice(i, None, h) for i in range(h)]
    vol = [np.corrcoef(past[s], future[s])[0, 1] for s in starts]
    way = [np.corrcoef(ret_past[s], ret_future[s])[0, 1] for s in starts]
    out["dao_dong_thap"], out["dao_dong_cao"] = float(min(vol)), float(max(vol))
    out["chieu_thap"], out["chieu_cao"] = float(min(way)), float(max(way))
    out["he_so_goc"], out["he_so_doc"] = float(w[0]), float(w[1])
    guesses = {
        "hang_so": usual,
        "chep": past,
        "ewma": np.sqrt(ewma[h : n - h + 1]),
        "tron": mix,
    }
    cut = slice(first, None)
    for name, guess in guesses.items():
        out[f"{name}_sai"] = float(np.abs(future[cut] - guess[cut]).mean())
        out[f"{name}_r2"] = r2(future[cut], guess[cut], guesses["hang_so"][cut])
    return out


def big_days(limit: float = 0.02) -> dict[str, float]:
    """G5: sau một ngày động và sau một ngày êm, hôm sau VN-Index lệch bao nhiêu."""
    _, _, r = vn_index()
    size = np.abs(r)
    big = size[:-1] > limit
    calm = size[:-1] < 0.005
    return {
        "ngay_dong": int(big.sum()),
        "ngay_em": int(calm.sum()),
        "hom_sau_ngay_dong": float(size[1:][big].mean()),
        "hom_sau_ngay_em": float(size[1:][calm].mean()),
        "tang_sau_ngay_dong": float((r[1:][big] > 0).mean()),
        "tang_sau_ngay_em": float((r[1:][calm] > 0).mean()),
    }


def one_percent_line(start: str = "2021-01-01") -> dict[str, float]:
    """G5: đường "99% số ngày sẽ không tệ hơn mức này" nếu tin vào phân phối chuẩn."""
    _, day, r = vn_index()
    var = np.zeros(len(r) + 1)
    var[20] = r[:20].var()
    for i in range(20, len(r)):
        var[i + 1] = 0.94 * var[i] + 0.06 * r[i] ** 2
    first = int(np.argmax(day >= start))
    flat = np.array([r[:i].std() for i in range(first, len(r))])
    x = r[first:]
    return {
        "so_phien": len(x),
        "du_kien": 0.01 * len(x),
        "hang_so": int((x < -2.326 * flat).sum()),
        "ewma": int((x < -2.326 * np.sqrt(var[first:-1])).sum()),
    }


def small_edge(p: float = 0.51) -> dict[str, float]:
    """G4: đồng xu ngửa 51%, khả năng ngửa nhiều hơn sấp sau n lần tung."""
    out = {}
    for n in (1, 100, 10_000):
        k = np.arange(1, n + 1)
        log_choose = np.concatenate([[0.0], np.cumsum(np.log((n - k + 1) / k))])
        heads = np.arange(n + 1)
        prob = np.exp(log_choose + heads * np.log(p) + (n - heads) * np.log(1 - p))
        out[f"tung_{n}"] = float(prob[heads > n / 2].sum())
    return out


def sharpe(x: np.ndarray) -> float:
    """Sharpe một năm, chưa trừ lãi suất tiết kiệm."""
    return float(x.mean() / x.std() * 250**0.5)


def coin_flips(seed: int = 2026, n: int = 200) -> tuple[np.ndarray, ...]:
    """G6: mỗi tháng tung đồng xu, ngửa thì giữ VN-Index, sấp thì đứng ngoài."""
    _, day, r = vn_index()
    month = np.unique([d[:7] for d in day], return_inverse=True)[1]
    hold = np.random.default_rng(seed).integers(0, 2, (n, month.max() + 1))[:, month]
    old, new = (day >= "2021-01-01") & (day < "2024-01-01"), day >= "2024-01-01"
    return hold * r, r, old, new


def coins() -> tuple[np.ndarray, np.ndarray, float, float]:
    gain, r, old, new = coin_flips()
    before = np.array([total(g[old]) for g in gain])
    after = np.array([total(g[new]) for g in gain])
    return before, after, total(r[old]), total(r[new])


def coin_sharpe() -> dict[str, float]:
    gain, r, old, new = coin_flips()
    best = gain[int(np.argmax([total(g[old]) for g in gain]))]
    return {
        "xu_truoc": sharpe(best[old]),
        "xu_sau": sharpe(best[new]),
        "vn_index_truoc": sharpe(r[old]),
        "vn_index_sau": sharpe(r[new]),
    }


def coins_repeated(times: int = 500, n: int = 200) -> dict[str, float]:
    _, day, r = vn_index()
    month = np.unique([d[:7] for d in day], return_inverse=True)[1]
    log_month = np.log1p(r)
    old = np.array(
        [
            (day[month == m][0] >= "2021") & (day[month == m][0] < "2024")
            for m in range(month.max() + 1)
        ]
    )
    new = np.array([day[month == m][0] >= "2024" for m in range(month.max() + 1)])
    by_month = np.array([log_month[month == m].sum() for m in range(month.max() + 1)])
    rng, best, later, average = np.random.default_rng(1), [], [], []
    for _ in range(times):
        hold = rng.integers(0, 2, (n, len(by_month)))
        a, b = hold[:, old] @ by_month[old], hold[:, new] @ by_month[new]
        best.append(np.expm1(a.max()))
        later.append(np.expm1(b[a.argmax()]))
        average.append(np.expm1(b).mean())
    return {
        "may_nhat": float(np.mean(best)),
        "may_nhat_sau_do": float(np.mean(later)),
        "trung_binh_sau_do": float(np.mean(average)),
    }


def moving_average(x: np.ndarray, w: int) -> np.ndarray:
    c, out = np.cumsum(np.insert(x, 0, 0.0)), np.full(len(x), np.nan)
    out[w - 1 :] = (c[w:] - c[:-w]) / w
    return out


def crossover(fast: int, slow: int, delay: int = 1) -> np.ndarray:
    """Giữ khi trung bình ngắn nằm trên trung bình dài. ``delay=0`` là lỗi nhìn trước."""
    price, _, r = vn_index()
    signal = (moving_average(price, fast) > moving_average(price, slow)).astype(float)
    return signal[1:] if delay == 0 else signal[:-1]


def one_line_bug(start: str = "2018-08-01") -> dict[str, float]:
    _, day, r = vn_index()
    keep = day >= start
    right, wrong = crossover(2, 20), crossover(2, 20, delay=0)
    late = np.insert(right[:-1], 0, 0.0)  # mua bán ở giá đóng cửa của phiên sau
    return {
        "nhin_truoc": total((wrong * r)[keep]),
        "dung": total((right * r)[keep]),
        "dung_sau_phi": total(after_costs(right, r)[keep]),
        "cham_them_mot_phien": total((late * r)[keep]),
        "cham_sau_phi": total(after_costs(late, r)[keep]),
        "vn_index": total(r[keep]),
        "lan_mua": int((np.diff(np.insert(right, 0, 0.0))[keep] > 0).sum()),
    }


def grid_search() -> dict[str, float]:
    _, day, r = vn_index()
    old, new = (day >= "2018-08-01") & (day < "2022-01-01"), day >= "2022-01-01"
    grid = [(f, s) for f in range(2, 31, 2) for s in range(20, 201, 10) if f < s]
    before = np.array([total((crossover(f, s) * r)[old]) for f, s in grid])
    after = np.array([total((crossover(f, s) * r)[new]) for f, s in grid])
    k = int(before.argmax())
    return {
        "so_bo": len(grid),
        "ngan": grid[k][0],
        "dai": grid[k][1],
        "truoc": float(before[k]),
        "sau": float(after[k]),
        "hang": int((after > after[k]).sum()) + 1,
        "tuong_quan": float(np.corrcoef(before, after)[0, 1]),
        "vn_index_truoc": total(r[old]),
        "vn_index_sau": total(r[new]),
    }


if __name__ == "__main__":
    for run in (
        splits,
        vic_2025,
        fat_tails,
        survivors,
        random_walk,
        forecast,
        follow_yesterday,
        volatility,
        big_days,
        one_percent_line,
        small_edge,
        coin_sharpe,
        coins_repeated,
        one_line_bug,
        grid_search,
    ):
        print(f"\n{run.__name__}")
        for key, value in run().items():
            print(f"  {key}: {value:.4f}" if isinstance(value, float) else f"  {key}: {value}")
    before, after, index_before, index_after = coins()
    k = before.argmax()
    print("\ncoins", before[k], after[k], index_before, index_after, (after > after[k]).sum() + 1)
    print(
        "  trung binh", before.mean(), after.mean(), "tuong quan", np.corrcoef(before, after)[0, 1]
    )
