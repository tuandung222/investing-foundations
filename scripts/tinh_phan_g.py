"""Các thí nghiệm của bài G7 tới G14. Bài G1 tới G6 nằm ở ``thi_nghiem.py``.

Chạy: ``uv run python scripts/tinh_phan_g.py``. Phần dùng giá cổ phiếu cần tải dữ liệu trước.
"""

from functools import cache
from pathlib import Path

import numpy as np
import pandas as pd
import thi_nghiem as tn
import tinh_phan_a as pa
import tinh_phan_d as pd_
from scipy.optimize import nnls
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import KFold, StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

# G7


def best_mix(mean: np.ndarray, cov: np.ndarray) -> np.ndarray:
    """Tỷ lệ cho Sharpe cao nhất, không bán khống. Đặt ``mean`` toàn 1 thì ra dao động thấp nhất."""
    root = np.linalg.cholesky(cov + 1e-8 * np.eye(len(cov)))
    w, _ = nnls(root.T, np.linalg.solve(root, mean))
    return w / w.sum() if w.sum() > 0 else np.full(len(mean), 1 / len(mean))


def known_world(times: int = 500, n: int = 20, months: int = 60, seed: int = 0) -> dict[str, float]:
    """20 cổ phiếu giống hệt nhau: lãi 0,8% một tháng, dao động 9%, tương quan 0,3."""
    rng = np.random.default_rng(seed)
    mean, cov = np.full(n, 0.8), 81 * (0.3 + 0.7 * np.eye(n))
    even, out = np.full(n, 1 / n), []

    def sharpe(w: np.ndarray, m: np.ndarray, c: np.ndarray) -> float:
        return float(w @ m / np.sqrt(w @ c @ w) * 12**0.5)

    for _ in range(times):
        # cách mặc định (svd) bốc ra số khác nhau giữa các hệ điều hành
        x = rng.multivariate_normal(mean, cov, months, method="cholesky")
        m, c = x.mean(0), np.cov(x.T)
        w, calm = best_mix(m, c), best_mix(np.ones(n), c)
        out.append(
            [
                sharpe(w, m, c),
                sharpe(w, mean, cov),
                sharpe(calm, mean, cov),
                sharpe(even, mean, cov),
                w.max(),
                (w > 0.01).sum(),
            ]
        )
    names = ("tren_giay", "that", "it_dao_dong", "chia_deu", "nang_nhat", "so_ma")
    return dict(zip(names, np.mean(out, axis=0).tolist(), strict=True))


@cache
def hose_mix(times: int = 1000, n: int = 20, cut: int = 30, seed: int = 0) -> dict[str, float]:
    """Bốc 20 mã HOSE, tính tỷ lệ trên 30 tháng đầu, giữ tỷ lệ đó trong 30 tháng sau."""
    move, _ = pd_.by_month()
    move = move[(np.abs(move) > 0).mean(1) > 0.8]
    rng, even, out = np.random.default_rng(seed), np.full(n, 1 / n), []
    for _ in range(times):
        part = move[rng.permutation(len(move))[:n]]
        old, new = part[:, :cut], part[:, cut:]
        mean, cov = old.mean(1), np.cov(old)
        w = best_mix(np.maximum(mean, 1e-9), cov)
        row = [w.max(), (w > 0.01).sum()]
        for mix in (w, best_mix(np.ones(n), cov), even):
            r = mix @ new
            row += [np.prod(1 + r) - 1, r.std(ddof=1)]
        paper, real = w @ old, w @ new
        row += [x.mean() / x.std(ddof=1) * 12**0.5 for x in (paper, real)]
        out.append(row)
    names = (
        "nang_nhat so_ma toi_uu toi_uu_dao_dong it_dao_dong it_dao_dong_dao_dong "
        "chia_deu chia_deu_dao_dong sharpe_tren_giay sharpe_that"
    ).split()
    table = np.array(out)
    result = dict(zip(names, np.median(table, axis=0).tolist(), strict=True))
    result["toi_uu_hon_chia_deu"] = float((table[:, 2] > table[:, 6]).mean())
    return result


# G8


def var_history(window: int = 250, level: float = 0.01) -> dict[str, float]:
    """Mỗi phiên lấy 250 phiên trước để tính VaR 99%, rồi đếm số phiên lỗ quá mức đó.

    Cách "weibull" đặt mức 1% của 250 phiên giữa ngày tệ thứ hai và thứ ba. Cách mặc định của
    numpy đặt giữa thứ ba và thứ tư, nên tự nó đã bị vượt khoảng 1,4% số phiên.
    """
    _, day, r = tn.vn_index()
    line = np.array(
        [np.quantile(r[i - window : i], level, method="weibull") for i in range(window, len(r))]
    )
    real, days = r[window:], day[window:]
    over = real < line
    place = np.where(over)[0]
    return {
        "so_phien": len(real),
        "mong_doi": len(real) * level,
        "vuot": int(over.sum()),
        "vuot_2020": int(over[np.char.startswith(days, "2020")].sum()),
        "vuot_2019": int(over[np.char.startswith(days, "2019")].sum()),
        "di_lien_nhau": float((np.diff(place) <= 10).mean()),
        "trung_binh_var": float(line.mean()),
        "trung_binh_khi_vuot": float(real[over].mean()),
    }


def tail(level: float = 0.01) -> dict[str, float]:
    price, day, r = tn.vn_index()
    q = np.quantile(r, level)
    ten = price[10:] / price[:-10] - 1
    return {
        "so_phien": len(r),
        "var": float(q),
        "es": float(r[r <= q].mean()),
        "te_nhat": float(r.min()),
        "ngay_te_nhat": str(day[r.argmin()]),
        "var_95": float(np.quantile(r, 0.05)),
        "var_chuan": float(r.mean() - 2.326 * r.std(ddof=1)),
        "muoi_phien_var": float(np.quantile(ten, level)),
        "muoi_phien_te_nhat": float(ten.min()),
    }


# G9

HORIZON = 3  # tháng, nhãn là kết quả ba tháng tới


def rank(x: np.ndarray) -> np.ndarray:
    return x.argsort().argsort() / (len(x) - 1) - 0.5


@cache
def panel() -> tuple[np.ndarray, ...]:
    """Mỗi dòng là một mã trong một tháng: 6 feature đã xếp hạng, nhãn, tháng, giá."""
    value = pa.wealth()
    value = value[(np.abs(value[:, 1:] / value[:, :-1] - 1) > 0).mean(1) > 0.8]
    x, y, month, level = [], [], [], []
    for t in range(12, value.shape[1] - HORIZON):
        now = value[:, t]
        swing = (value[:, t - 5 : t + 1] / value[:, t - 6 : t] - 1).std(1)
        high = now / value[:, t - 12 : t + 1].max(1)
        part = [*(now / value[:, t - k] - 1 for k in (1, 3, 6, 12)), swing, high]
        x.append(np.array([rank(f) for f in part]).T)
        y.append(rank(value[:, t + HORIZON] / now - 1))
        month.append(np.full(len(value), t))
        level.append(np.log(now))
    return tuple(map(np.concatenate, (x, y, month, level)))


def ic(guess: np.ndarray, real: np.ndarray, month: np.ndarray) -> np.ndarray:
    """Tương quan giữa hạng dự đoán và hạng thật, tính riêng trong từng tháng."""
    each = [month == t for t in np.unique(month)]
    return np.array([np.corrcoef(rank(guess[k]), rank(real[k]))[0, 1] for k in each])


def model() -> HistGradientBoostingRegressor:
    return HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, random_state=0)


@cache
def three_splits(first: int = 36) -> dict[str, float]:
    """Cùng dữ liệu, cùng model, ba cách chia train và test."""
    x, y, month, level = panel()
    wide = np.column_stack([x, level, month])  # thêm mức giá và số thứ tự tháng
    test, out = month >= first, {}
    for name, data in (("6", x), ("8", wide)):
        guess = np.zeros(len(y))
        for a, b in KFold(5, shuffle=True, random_state=0).split(data):
            guess[b] = model().fit(data[a], y[a]).predict(data[b])
        out[f"tron_{name}"] = float(ic(guess[test], y[test], month[test]).mean())
        for gap in (1, HORIZON):
            for t in range(first, month.max() + 1, 3):
                old, new = month <= t - gap, (month >= t) & (month < t + 3)
                guess[new] = model().fit(data[old], y[old]).predict(data[new])
            each = ic(guess[test], y[test], month[test])
            out[f"cach_{gap}_{name}"] = float(each.mean())
            out[f"cach_{gap}_{name}_thang_am"] = int((each < 0).sum())
    return out | {"so_dong": len(y), "so_ma": int((month == first).sum()), "so_thang": len(each)}


def one_feature(first: int = 36) -> dict[str, float]:
    x, y, month, _ = panel()
    keep = month >= first
    names = ("1_thang", "3_thang", "6_thang", "12_thang", "dao_dong", "gan_dinh")
    return {n: float(ic(x[keep, j], y[keep], month[keep]).mean()) for j, n in enumerate(names)}


@cache
def money(first: int = 36, cost: float = 0.004) -> dict[str, float]:
    """Cứ ba tháng mua đều một phần năm số mã được chấm cao nhất, so với mua đều tất cả."""
    x, y, month, _ = panel()
    value = pa.wealth()
    value = value[(np.abs(value[:, 1:] / value[:, :-1] - 1) > 0).mean(1) > 0.8]
    top, everyone, low, turn, held = [], [], [], [], set()
    for t in range(first, value.shape[1] - HORIZON, HORIZON):
        old = month <= t - HORIZON
        guess = model().fit(x[old], y[old]).predict(x[month == t])
        gain = value[:, t + HORIZON] / value[:, t] - 1
        order, k = guess.argsort(), len(guess) // 5
        pick = set(order[-k:])
        turn.append(1 - len(pick & held) / k)
        top.append(gain[order[-k:]].mean())
        low.append(gain[order[:k]].mean())
        everyone.append(gain.mean())
        held = pick
    top, everyone, low, turn = map(np.array, (top, everyone, low, turn))
    after = (1 + top) * (1 - cost * turn) - 1
    gap = after - everyone
    return {
        "so_ky": len(top),
        "nhom_cao": float(np.prod(1 + top) - 1),
        "nhom_cao_sau_phi": float(np.prod(1 + after) - 1),
        "tat_ca": float(np.prod(1 + everyone) - 1),
        "nhom_thap": float(np.prod(1 + low) - 1),
        "doi_hang": float(turn[1:].mean()),
        "thang_ky": int((gap > 0).sum()),
        "t": float(gap.mean() / gap.std(ddof=1) * len(gap) ** 0.5),
    }


# G10

CREDIT = Path(__file__).resolve().parents[1] / "du-lieu" / "the-tin-dung-dai-loan.csv.gz"


@cache
def credit() -> dict[str, object]:
    """Đoán khách không trả được thẻ tháng tới, dữ liệu Đài Loan năm 2005."""
    d = pd.read_csv(CREDIT)
    y = d.pop("vo_no").to_numpy()
    fair = [c for c in d if c not in ("gioi_tinh", "hoc_van", "hon_nhan", "tuoi")]
    a, b = train_test_split(np.arange(len(y)), test_size=0.3, random_state=0, stratify=y)
    trees = HistGradientBoostingClassifier(max_iter=150, learning_rate=0.05, random_state=0)
    line = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    every = trees.fit(d.iloc[a], y[a]).predict_proba(d.iloc[b])[:, 1]
    straight = line.fit(d[fair].iloc[a], y[a]).predict_proba(d[fair].iloc[b])[:, 1]
    p = trees.fit(d[fair].iloc[a], y[a]).predict_proba(d[fair].iloc[b])[:, 1]
    five = StratifiedKFold(5, shuffle=True, random_state=0)
    inside = cross_val_predict(trees, d[fair].iloc[a], y[a], cv=five, method="predict_proba")[:, 1]
    real, order = y[b], p.argsort()
    bad = np.cumsum(real[order]) / real.sum()
    good = np.cumsum(1 - real[order]) / (1 - real).sum()
    return {
        "so_dong": len(y),
        "so_vo_no": int(y.sum()),
        "so_test": len(real),
        "ty_le_vo_no": float(real.mean()),
        "auc_logistic": float(roc_auc_score(real, straight)),
        "auc_cay": float(roc_auc_score(real, p)),
        "auc_them_nhan_than": float(roc_auc_score(real, every)),
        "auc_mot_cot": float(roc_auc_score(real, d["tre_9"].iloc[b])),
        "ks": float(np.abs(bad - good).max()),
        "dung": float(((p > 0.5) == real).mean()),
        "bat_duoc": float(real[p > 0.5].sum() / real.sum()),
        "muoi_nhom": [float(real[i].mean()) for i in np.array_split(order, 10)],
        "p": p,
        "real": real,
        "train": (d[fair].iloc[a], y[a], inside),
    }


def credit_profit(cut: float, earn: float = 5, lose: float = 40) -> tuple[float, float]:
    """Lãi trung bình mỗi đơn và tỷ lệ duyệt, khi chỉ duyệt người có xác suất dưới mức cắt."""
    d = credit()
    ok = d["p"] < cut
    return float(np.where(ok, np.where(d["real"], -lose, earn), 0).mean()), float(ok.mean())


@cache
def best_cut(earn: float = 5, lose: float = 40) -> tuple[float, float, float]:
    """Chọn mức cắt bằng cross-validation trên phần train, rồi mới chấm trên phần test."""
    x, y, p = credit()["train"]
    cuts = np.arange(0.02, 1.0, 0.005)
    got = [np.where(p < c, np.where(y, -lose, earn), 0).mean() for c in cuts]
    best = float(cuts[int(np.argmax(got))])
    return best, *credit_profit(best)


# G11, dữ liệu giả lập


def month_of_trades(old_way: float, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """20.000 giao dịch, 100 gian lận. ``old_way`` là phần kẻ gian còn làm theo cách cũ.

    Cột: số tiền (log), giờ có khuya không, người nhận có mới không, số lần chuyển trong ngày.
    """
    ok = np.column_stack(
        [rng.normal(0, 1, 19_900), rng.random(19_900) < 0.05, rng.random(19_900) < 0.2]
        + [rng.poisson(1.5, 19_900)]
    )
    old = (
        rng.random(100) < old_way
    )  # cách cũ: tiền lớn, lúc khuya. Cách mới: nhỏ, ban ngày, nhiều lần
    bad = np.column_stack(
        [
            np.where(old, rng.normal(2.5, 0.7, 100), rng.normal(0.3, 0.8, 100)),
            rng.random(100) < np.where(old, 0.7, 0.05),
            rng.random(100) < 0.9,
            rng.poisson(np.where(old, 1.5, 7.0)),
        ]
    )
    return np.vstack([ok, bad]), np.repeat([0, 1], [19_900, 100])


@cache
def cat_and_mouse(months: int = 18, change: int = 9, late: int = 2, seeds: int = 5) -> dict:
    """Tháng ``change`` kẻ gian đổi cách. So model train một lần với model train lại hằng tháng.

    Mỗi tháng chỉ đủ người để kiểm tra 200 giao dịch. Nhãn về trễ ``late`` tháng.
    """
    once, again = np.zeros((seeds, months)), np.zeros((seeds, months))
    for s in range(seeds):
        rng = np.random.default_rng(s)
        data = [month_of_trades(0.95 if m < change else 0.1, rng) for m in range(months)]

        def fit(part: list) -> HistGradientBoostingClassifier:
            x, y = map(np.concatenate, zip(*part, strict=True))
            clf = HistGradientBoostingClassifier(max_iter=60, random_state=0)
            return clf.fit(x, y)

        first = fit(data[:4])
        for m in range(6, months):
            x, y = data[m]
            newest = fit(data[max(0, m - late - 4) : m - late])
            for out, clf in ((once, first), (again, newest)):
                out[s, m] = y[clf.predict_proba(x)[:, 1].argsort()[-200:]].mean() * 2
    return {"mot_lan": once.mean(0)[6:], "hang_thang": again.mean(0)[6:], "doi": change}


# G14, dữ liệu giả lập


@cache
def who_to_call(n: int = 40_000, calls: int = 4_000, seed: int = 0) -> dict[str, float]:
    """Gọi cho khách dễ rời đi nhất, hay gọi cho khách mà cuộc gọi có tác dụng nhất?

    Hai cột: số ngày chưa mở app (0 tới 1) và tuổi tài khoản (0 tới 1).
    """
    rng = np.random.default_rng(seed)

    def group(size: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        x = rng.random((size, 2))
        stay = 0.95 - 0.8 * x[:, 0]  # càng lâu không mở app càng dễ rời
        # gọi có ích nhất với người lưng chừng, vô ích với người đã bỏ, phản tác dụng với khách cũ
        effect = 0.35 * np.exp(-(((x[:, 0] - 0.45) / 0.18) ** 2)) - 0.15 * (x[:, 1] > 0.7)
        return x, stay, np.clip(stay + effect, 0, 1) - stay

    x, stay, effect = group(n)
    called = rng.random(n) < 0.5  # thử nghiệm: gọi ngẫu nhiên một nửa
    result = rng.random(n) < stay + effect * called

    def fit(part: np.ndarray) -> HistGradientBoostingClassifier:
        return HistGradientBoostingClassifier(max_iter=80, random_state=0).fit(
            x[part], result[part]
        )

    yes, no = fit(called), fit(~called)
    new, _, real = group(n)
    leave = 1 - no.predict_proba(new)[:, 1]
    lift = yes.predict_proba(new)[:, 1] - no.predict_proba(new)[:, 1]
    gain = {
        "ngau_nhien": rng.permutation(n)[:calls],
        "de_roi_nhat": leave.argsort()[-calls:],
        "goi_co_ich": lift.argsort()[-calls:],
        "tat_ca": np.arange(n),
    }
    return {k: float(real[v].sum()) for k, v in gain.items()} | {"so_cuoc_goi": calls, "n": n}


if __name__ == "__main__":
    for run in (
        known_world,
        hose_mix,
        var_history,
        tail,
        three_splits,
        one_feature,
        money,
        who_to_call,
    ):
        print(f"\n{run.__name__}")
        for key, value in run().items():
            print(f"  {key}: {value:.4f}" if isinstance(value, float) else f"  {key}: {value}")
    print("\ncredit")
    print({k: v for k, v in credit().items() if k not in ("p", "real", "train")})
    print("mức cắt tốt nhất, lãi mỗi đơn, tỷ lệ duyệt:", best_cut())
    print("cắt ở 0,5:", credit_profit(0.5), " duyệt hết:", credit_profit(1.1))
    print("\ncat_and_mouse")
    for name, value in cat_and_mouse().items():
        print(f"  {name}: {np.round(value, 2)}")
