"""Dự án H4: chấm điểm tín dụng từ đầu tới cuối.

Chạy: ``uv run python du-an/h4_tin_dung.py``. In ra một tờ thuyết minh model: dữ liệu, điểm số,
độ khớp của xác suất, ngưỡng tính theo tiền, và tỷ lệ duyệt của từng nhóm khách.
"""

from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA = Path(__file__).resolve().parents[1] / "du-lieu" / "the-tin-dung-dai-loan.csv.gz"
PERSONAL = ["gioi_tinh", "hoc_van", "hon_nhan", "tuoi"]
EARN, LOSE = 5, 40  # triệu đồng, giả định


def profit(p: np.ndarray, bad: np.ndarray, cut: float) -> float:
    return float(np.where(p < cut, np.where(bad == 1, -LOSE, EARN), 0).mean())


def fit_table(p: np.ndarray, bad: np.ndarray) -> list[tuple[float, float]]:
    """Chia khách thành năm nhóm theo điểm, mỗi nhóm ghi xác suất đoán và tỷ lệ thật."""
    five = pd.qcut(p, 5, labels=False, duplicates="drop")
    return [(float(p[five == i].mean()), float(bad[five == i].mean())) for i in np.unique(five)]


def psi(old: np.ndarray, new: np.ndarray, bins: int = 10) -> float:
    """Phân phối điểm hôm nay lệch bao nhiêu so với lúc train."""
    edge = np.quantile(old, np.linspace(0, 1, bins + 1))[1:-1]
    a, b = (np.bincount(np.digitize(x, edge), minlength=bins) / len(x) for x in (old, new))
    return float(((b - a) * np.log((b + 1e-6) / (a + 1e-6))).sum())


def run() -> dict:
    d = pd.read_csv(DATA)
    y, x = d["vo_no"].to_numpy(), d.drop(columns=["vo_no", *PERSONAL])
    # ba phần: train để học, valid để chọn ngưỡng, test chỉ mở một lần ở cuối
    rest, test = train_test_split(d.index, test_size=0.2, random_state=1, stratify=y)
    train, valid = train_test_split(rest, test_size=0.25, random_state=1, stratify=y[rest])
    base = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
    trees = HistGradientBoostingClassifier(max_iter=150, learning_rate=0.05, random_state=0)
    model = CalibratedClassifierCV(trees, method="isotonic", cv=5)
    fair = CalibratedClassifierCV(base, method="isotonic", cv=5)
    p = {
        name: {
            part: m.predict_proba(x.loc[rows])[:, 1]
            for part, rows in (("train", train), ("valid", valid), ("test", test))
        }
        for name, m in (
            ("logistic", base.fit(x.loc[train], y[train])),
            ("logistic_chinh", fair.fit(x.loc[train], y[train])),
            ("cay", model.fit(x.loc[train], y[train])),
        )
    }
    cuts = np.arange(0.02, 0.6, 0.005)
    best = {
        k: float(cuts[np.argmax([profit(v["valid"], y[valid], c) for c in cuts])])
        for k, v in p.items()
    }
    cut = best["cay"]
    score, bad = p["cay"]["test"], y[test]
    ok = score < cut
    people = d.loc[test]
    group = {
        "nam": people["gioi_tinh"] == 1,
        "nữ": people["gioi_tinh"] == 2,
        "dưới 30 tuổi": people["tuoi"] < 30,
        "từ 30 tuổi": people["tuoi"] >= 30,
    }
    return {
        "so_dong": [len(train), len(valid), len(test)],
        "auc": {k: float(roc_auc_score(bad, v["test"])) for k, v in p.items()},
        "do_khop": fit_table(score, bad),
        "nguong": cut,
        "duyet": float(ok.mean()),
        "vo_no_trong_nhom_duyet": float(bad[ok].mean()),
        "lai_moi_don": profit(score, bad, cut),
        "lai_neu_duyet_het": profit(score, bad, 2.0),
        "lai_logistic": profit(p["logistic_chinh"]["test"], bad, best["logistic_chinh"]),
        "do_khop_logistic": fit_table(p["logistic"]["test"], bad),
        "nhom": {
            k: (
                float(ok[v].mean()),
                float(bad[v].mean()),
                float(bad[v & ok].mean()),
                int(sum(v & ok)),
            )
            for k, v in group.items()
        },
        "psi": psi(p["cay"]["train"], score),
    }


if __name__ == "__main__":
    r = run()
    print("train, valid, test:", r["so_dong"])
    print("AUC trên test:", {k: round(v, 3) for k, v in r["auc"].items()})
    print("đoán và thật, theo năm nhóm:", [f"{a:.0%}/{b:.0%}" for a, b in r["do_khop"]])
    print(f"ngưỡng chọn trên valid: {r['nguong']:.1%}")
    print(f"duyệt {r['duyet']:.0%}, trong đó {r['vo_no_trong_nhom_duyet']:.1%} không trả")
    print(f"lãi mỗi đơn {r['lai_moi_don']:+.2f} triệu, duyệt hết {r['lai_neu_duyet_het']:+.2f}")
    print(f"logistic, cũng hiệu chỉnh và chọn ngưỡng trên valid: {r['lai_logistic']:+.2f}")
    print("logistic chưa hiệu chỉnh:", [f"{a:.0%}/{b:.0%}" for a, b in r["do_khop_logistic"]])
    for name, (yes, all_bad, ok_bad, count) in r["nhom"].items():
        print(
            f"  {name:13} duyệt {yes:.0%}, cả nhóm {all_bad:.0%} không trả, "
            f"trong {count} người đã duyệt có {ok_bad:.1%}"
        )
    print(f"PSI giữa train và test: {r['psi']:.3f}")
