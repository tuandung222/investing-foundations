"""Dự án H3: một backtest trung thực cho quy tắc đường trung bình.

Chạy: ``uv run python du-an/h3_backtest.py``. Có dữ liệu tải về thì dùng VN-Index theo ngày,
không có thì dùng một chuỗi giá ngẫu nhiên, nơi không quy tắc nào có thể giỏi thật.
Thêm một số ở cuối lệnh, ví dụ ``... h3_backtest.py 7``, để thử chuỗi ngẫu nhiên số 7.
"""

import sys
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[1] / "du-lieu" / "tai-ve" / "vn-index-theo-ngay.csv"
COST = 0.002  # mỗi chiều mua hoặc bán, gồm phí và thuế, tổng cộng 0,4% một lượt
YEAR = 250
SAVING = 0.05  # lãi tiết kiệm một năm, trừ ra khi tính Sharpe
PAIRS = [(s, n) for s in (2, 5, 10, 20) for n in (20, 50, 100, 200) if s < n]


def prices(seed: int | None = None) -> tuple[np.ndarray, np.ndarray]:
    """Không ghi ``seed`` thì ưu tiên dữ liệu thật. Có ``seed`` thì luôn là chuỗi ngẫu nhiên."""
    if seed is None and DATA.exists():
        lines = [x.split(",") for x in DATA.read_text().split()[1:]]
        return np.array([x[0] for x in lines]), np.array([float(x[1]) for x in lines])
    rng = np.random.default_rng(seed or 0)
    day = np.arange("2017-08-01", "2026-12-25", dtype="datetime64[D]")
    day = day[np.is_busday(day)]
    return day.astype(str), 800 * np.exp(rng.normal(0.0002, 0.012, len(day)).cumsum())


def average(price: np.ndarray, n: int) -> np.ndarray:
    """Trung bình ``n`` phiên gần nhất, các phiên đầu chưa đủ thì để trống."""
    total = np.cumsum(np.insert(price, 0, 0.0))
    return np.concatenate([np.full(n - 1, np.nan), (total[n:] - total[:-n]) / n])


def signal(price: np.ndarray, short: int, long: int) -> np.ndarray:
    """1 là giữ. Quyết định cuối phiên hôm nay, tới phiên sau mới có tác dụng."""
    today = np.nan_to_num(average(price, short) > average(price, long)).astype(float)
    return np.insert(today[:-1], 0, 0.0)


def result(hold: np.ndarray, gain: np.ndarray, cost: float = COST) -> dict[str, float]:
    change = np.abs(np.diff(np.insert(hold, 0, 0.0)))
    net = hold * gain - cost * change
    return {
        "lai": float(np.prod(1 + net) - 1),
        "sharpe": float((net.mean() - SAVING / YEAR) / net.std() * YEAR**0.5) if net.std() else 0.0,
        "so_lan_mua": int((np.diff(np.insert(hold, 0, 0.0)) > 0).sum()),
        "thoi_gian_giu": float(hold.mean()),
    }


def choose(price: np.ndarray, gain: np.ndarray, old: np.ndarray) -> tuple[int, int]:
    """Cặp có Sharpe cao nhất, chỉ nhìn phần đầu."""
    score = {g: result(signal(price, *g)[old], gain[old])["sharpe"] for g in PAIRS}
    return max(score, key=score.get)


def honest(split: str = "2023-01-01", seed: int | None = None) -> dict:
    """Chọn tham số trên phần đầu, chấm một lần trên phần sau, so với mọi cách dời lịch."""
    day, price = prices(seed)
    gain = np.insert(price[1:] / price[:-1] - 1, 0, 0.0)
    old, new = day < split, day >= split
    best = choose(price, gain, old)
    hold = signal(price, *best)[new]
    real = result(hold, gain[new])
    # giữ nguyên hình dạng các lần mua bán, dời cả khối sang mọi chỗ khác trong lịch
    luck = [result(np.roll(hold, k), gain[new])["lai"] for k in range(1, len(hold))]
    return {
        "so_quy_tac_da_thu": len(PAIRS),
        "chon": best,
        "phan_dau": result(signal(price, *best)[old], gain[old]),
        "phan_sau": real,
        "phan_sau_truoc_phi": result(hold, gain[new], 0.0)["lai"],
        "de_yen_dau": result(np.ones(old.sum()), gain[old]),
        "de_yen_sau": result(np.ones(new.sum()), gain[new]),
        "so_cach_doi_lich": len(luck),
        "ngau_nhien_giua": float(np.median(luck)),
        "hon_ngau_nhien": float((np.array(luck) < real["lai"]).mean()),
        "that": seed is None and DATA.exists(),
    }


if __name__ == "__main__":
    report = honest(seed=int(sys.argv[1]) if len(sys.argv) > 1 else None)
    print(
        "DỮ LIỆU: " + ("VN-Index thật" if report["that"] else "CHUỖI NGẪU NHIÊN, không phải thật")
    )
    for key, value in report.items():
        print(f"{key}: {value}")
