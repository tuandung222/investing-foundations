"""Vẽ các hình trong bài giảng. Chạy: ``uv run python scripts/ve_hinh.py``."""

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import thi_nghiem as tn
import tinh_phan_a as pa
import tinh_phan_b as pb
import tinh_phan_c as pc
import tinh_phan_d as pd_
import tinh_phan_e as pe
import tinh_phan_g as pg

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "assets"
BLUE, ORANGE, YELLOW, GRAY = "#257de0", "#f47230", "#d99a00", "#8a8a8a"
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update(
    {
        "svg.hashsalt": "dautu",
        "font.family": "DejaVu Sans",
        "font.size": 10,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#bbbbbb",
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "text.color": INK,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": GRID,
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        "lines.linewidth": 2,
    }
)


def load() -> dict[str, np.ndarray]:
    rows = list(csv.DictReader((ROOT / "du-lieu" / "gia-cuoi-nam.csv").open()))
    d = {k: np.array([float(r[k]) for r in rows]) for k in rows[0] if k != "ngay"}
    # Bitcoin tính ra tiền Việt: mua USD giá ngân hàng bán ra, đổi lại giá ngân hàng mua vào.
    return d | {"btc_mua": d["btc_usd"] * d["usd_mua"], "btc_ban": d["btc_usd"] * d["usd_ban"]}


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def vn(x: float) -> str:
    return f"{x:.1f}".replace(".", ",")


def four_people() -> None:
    d = load()
    rows = (
        ("Tiết kiệm (A)", 105.2, GRAY),
        ("Cổ phiếu (B)", 100 * d["vn_index"][-1] / d["vn_index"][-2], BLUE),
        ("Vàng SJC (C)", 100 * d["sjc_mua"][-1] / d["sjc_ban"][-2], YELLOW),
        ("Bitcoin (D)", 100 * d["btc_mua"][-1] / d["btc_ban"][-2], ORANGE),
    )
    fig, ax = plt.subplots(figsize=(7.4, 2.7))
    for i, (_, value, color) in enumerate(rows):
        ax.barh(i, value, color=color, height=0.58)
        ax.text(value + 1.5, i, vn(value), va="center", fontweight="bold")
    ax.plot([100, 100], [-0.42, 3.5], color=INK, lw=1.2, ls="--")
    ax.text(100, -0.5, "số tiền ban đầu", ha="center", va="bottom", color=MUTED)
    ax.set_yticks(range(4), [r[0] for r in rows], color=INK)
    ax.set(xlim=(0, 118), ylim=(3.5, -0.8), xlabel="triệu đồng còn lại, từ 100 triệu")
    ax.grid(False)
    ax.tick_params(length=0)
    save(fig, "0-bon-nguoi")


def five_years() -> None:
    d, year = load(), np.arange(2021, 2027)
    gold = 100 * d["sjc_mua"] / d["sjc_ban"][0]
    coin = 100 * d["btc_mua"] / d["btc_ban"][0]
    gold[0] = coin[0] = 100
    lines = (
        ("Vàng SJC", gold, YELLOW, 0),
        ("Tiết kiệm 5%", 100 * 1.05 ** np.arange(6), GRAY, 5),
        ("Cổ phiếu", 100 * d["vn_index"] / d["vn_index"][0], BLUE, -8),
        ("Bitcoin", coin, ORANGE, 0),
    )
    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    ax.plot([2021, 2026], [100, 100], color=INK, lw=1, ls="--")
    for name, value, color, shift in lines:
        ax.plot(year, value, color=color, marker="o", ms=5, mec="white", mew=1)
        ax.text(2026.12, value[-1] + shift, f"{name}: {value[-1]:.0f}", va="center")
    ax.set(ylabel="triệu đồng, từ 100 triệu", ylim=(0, 260), xlim=(2020.85, 2027.3))
    ax.set_xticks(year, [f"cuối\n{y}" for y in year])
    save(fig, "0-nam-nam")


def purchasing_power() -> None:
    year = np.arange(21)
    fig, ax = plt.subplots(figsize=(7.4, 3.4))
    for rate, color in ((3, BLUE), (5, YELLOW), (10, ORANGE)):
        value = 100 / (1 + rate / 100) ** year
        ax.plot(year, value, color=color)
        ax.text(20.3, value[-1], f"lạm phát {rate}%: còn {value[-1]:.0f}", va="center")
    ax.plot([0, 20], [50, 50], color=MUTED, lw=1, ls="--")
    ax.text(0.2, 47, "mất nửa sức mua", color=MUTED, va="top")
    ax.set(xlabel="số năm cất trong tủ", ylabel="sức mua, triệu đồng hôm nay")
    ax.set(ylim=(0, 104), xlim=(0, 27))
    ax.set_xticks(range(0, 21, 5))
    save(fig, "a1-suc-mua")


def monthly(name: str) -> tuple[np.ndarray, np.ndarray]:
    """Trục thời gian tính bằng năm (2022.0 là cuối tháng 12/2021) và giá cuối tháng."""
    rows = list(csv.DictReader((ROOT / "du-lieu" / "tai-ve" / "gia-cuoi-thang.csv").open()))
    years = [int(r["thang"][:4]) + int(r["thang"][5:7]) / 12 for r in rows]
    return np.array(years), np.array([float(r[name]) for r in rows])


def recover() -> None:
    lost = np.array([10, 20, 30, 40, 50, 60, 70, 80])
    need = 100 * lost / (100 - lost)
    fig, ax = plt.subplots(figsize=(7.4, 3.2))
    ax.bar(np.arange(8) - 0.2, lost, width=0.36, color=ORANGE, label="đã lỗ")
    ax.bar(np.arange(8) + 0.2, need, width=0.36, color=BLUE, label="phải lãi để về lại chỗ cũ")
    for i, value in enumerate(need):
        ax.text(i + 0.2, value + 6, f"{value:.0f}%", ha="center", fontweight="bold")
    ax.set_xticks(range(8), [f"lỗ {x}%" for x in lost])
    ax.set(ylim=(0, 440), ylabel="phần trăm")
    ax.legend(frameon=False, loc="upper left")
    ax.tick_params(axis="x", length=0)
    save(fig, "a4-go-lai")


def vn_index_falls() -> None:
    year, value = monthly("vn_index")
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.plot(year, value, color=BLUE)
    falls = (
        (2018.27, 1204, 2020.23, 659, "mất 45%"),
        (2022.02, 1529, 2022.87, 912, "mất 40%"),
        (2026.38, 1928, 2026.98, 1571, "mất 19%"),
    )
    for x0, y0, x1, y1, text in falls:
        ax.annotate(
            "", (x1, y1), (x0, y0), arrowprops={"arrowstyle": "->", "color": ORANGE, "lw": 1.6}
        )
        ax.text(x0, y0 + 45, text, ha="center", fontweight="bold")
    ax.set(ylim=(400, 2150), xlim=(2017.4, 2027.4), ylabel="VN-Index, điểm")
    ax.set_xticks(range(2018, 2028), [f"đầu\n{y}" for y in range(2018, 2028)])
    save(fig, "a4-vn-index")


def fees() -> None:
    year = np.arange(21)
    fig, ax = plt.subplots(figsize=(7.4, 3.4))
    for fee, color, name in (
        (0, GRAY, "không phí"),
        (0.0065, BLUE, "phí 0,65%"),
        (0.01, YELLOW, "phí 1%"),
        (0.02, ORANGE, "phí 2%"),
    ):
        value = 100 * (1.08 - fee) ** year
        ax.plot(year, value, color=color)
        ax.text(20.3, value[-1], f"{name}: {value[-1]:.0f}", va="center")
    ax.set(xlabel="số năm", ylabel="triệu đồng, từ 100 triệu", xlim=(0, 25.5), ylim=(0, 500))
    ax.set_xticks(range(0, 21, 5))
    save(fig, "b6-phi")


def gold_premium() -> None:
    d = load()
    dates, gold = monthly("vang_usd")
    world = np.array([gold[np.isclose(dates, y + 1)][0] for y in range(2021, 2027)])
    world = world * 37.5 / 31.1035 * d["usd_ban"] / 1e6
    gap, x = d["sjc_ban"] - world, np.arange(6)
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.bar(x, world, width=0.6, color=YELLOW, label="vàng thế giới quy đổi")
    ax.bar(x, gap, width=0.6, bottom=world + 0.8, color=ORANGE, label="phần chênh trong nước")
    for i in range(6):
        text = f"+{100 * gap[i] / world[i]:.0f}%"
        ax.text(i, d["sjc_ban"][i] + 4, text, ha="center", fontweight="bold")
    ax.set_xticks(x, [f"cuối {y}" for y in range(2021, 2026)] + ["24/12/2026"])
    ax.set(ylabel="triệu đồng một lượng", ylim=(0, 185))
    ax.legend(frameon=False, loc="upper left")
    ax.tick_params(axis="x", length=0)
    save(fig, "b7-chenh")


def bitcoin_log() -> None:
    year, value = monthly("btc_usd")
    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    ax.plot(year, value, color=ORANGE)
    ax.set_yscale("log")
    falls = (
        (2017.96, 19650, 2018.96, 3183, "mất 84%"),
        (2021.86, 67555, 2022.89, 15760, "mất 77%"),
        (2025.77, 124720, 2026.93, 43021, "mất 66%"),
    )
    for x0, y0, x1, y1, text in falls:
        ax.annotate(
            "", (x1, y1), (x0, y0), arrowprops={"arrowstyle": "->", "color": BLUE, "lw": 1.6}
        )
        ax.text(x0, y0 * 1.18, text, ha="center", fontweight="bold")
    ax.set(ylim=(1500, 260000), xlim=(2017.4, 2027.4), ylabel="USD, thang log")
    ax.set_yticks([2000, 10000, 50000, 200000], ["2.000", "10.000", "50.000", "200.000"])
    ax.minorticks_off()
    ax.set_xticks(range(2018, 2028), [f"đầu\n{y}" for y in range(2018, 2028)])
    save(fig, "b10-bitcoin")


def fed_chain() -> None:
    boxes = (
        (0, 4, "Fed tăng lãi suất USD", ORANGE),
        (0, 3, "Tiền ngoại bớt ở lại Việt Nam", BLUE),
        (0, 2, "USD đắt lên so với tiền Việt", BLUE),
        (0, 1, "Lãi suất trong nước khó giảm", BLUE),
        (-3, 0, "Vàng, bitcoin\nchịu sức ép giảm", GRAY),
        (0, 0, "Lãi tiết kiệm\ngiữ ở mức cao", GRAY),
        (3, 0, "Cổ phiếu chịu\nsức ép giảm", GRAY),
    )
    fig, ax = plt.subplots(figsize=(7.4, 4.8))
    for x, y, text, color in boxes:
        style = {"boxstyle": "round,pad=0.5", "fc": "white", "ec": color, "lw": 1.8}
        ax.text(x, y, text, ha="center", va="center", bbox=style, fontsize=11)
    arrow = {"arrowstyle": "->", "color": MUTED, "lw": 1.4}
    for y in (4, 3, 2, 1):
        ax.annotate("", (0, y - 0.7 + 0.06 * (y == 1)), (0, y - 0.28), arrowprops=arrow)
    turn = arrow | {"connectionstyle": "angle,angleA=0,angleB=90,rad=8"}
    ax.annotate("", (-3, 0.38), (-1.4, 4), arrowprops=turn)
    ax.annotate("", (3, 0.38), (1.85, 3), arrowprops=turn)
    ax.annotate("", (2.3, 0.36), (1.3, 0.72), arrowprops=arrow)
    ax.text(-3.15, 2.0, "không\ntrả lãi", color=MUTED, ha="right", va="center")
    ax.text(3.15, 2.0, "quỹ ngoại\nbán bớt", color=MUTED, va="center")
    ax.set(xlim=(-4.7, 4.7), ylim=(-0.45, 4.35))
    ax.axis("off")
    save(fig, "c5-duong-day")


def years(day: np.ndarray) -> np.ndarray:
    """Đổi ngày thành số năm lẻ để đặt lên trục: 2026-07-02 thành khoảng 2026,5."""
    t = day.astype("datetime64[D]")
    first = t.astype("datetime64[Y]")
    return first.astype(int) + 1970 + (t - first.astype("datetime64[D]")).astype(int) / 365.25


def vic_split() -> None:
    table = tn.rows("vic-2025.csv")
    x = years(np.array([r["ngay"] for r in table]))
    raw = np.array([float(r["gia_tren_san"]) for r in table])
    real = np.array([float(r["gia_dieu_chinh"]) for r in table])
    cut = [r["ngay"] for r in table].index("2025-12-05")
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    ax.plot(x[:cut], raw[:cut], color=ORANGE)
    ax.plot(x[cut - 1 : cut + 1], raw[cut - 1 : cut + 1], color=ORANGE, ls=":")
    ax.plot(x, real, color=BLUE)
    ax.text(x[cut - 28], 262, "Giá trên sàn", ha="right", fontweight="bold")
    ax.text(x[cut - 40], 48, "Giá điều chỉnh", fontweight="bold")
    ax.text(x[cut] + 0.012, 206, "5/12: thưởng\ncổ phiếu 1:1", color=MUTED, va="center")
    ax.set(ylim=(0, 300), xlim=(2024.98, 2026.13), ylabel="nghìn đồng")
    ax.set_xticks([2025 + m / 12 for m in (0, 3, 6, 9)], ["1/2025", "4/2025", "7/2025", "10/2025"])
    save(fig, "g2-vic")


def extreme_days() -> None:
    d = tn.fat_tails()
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 2.7), gridspec_kw={"wspace": 0.35})
    for ax, k in zip(axes, (3, 4), strict=True):
        guess, real = d[f"ly_thuyet_{k}"], d[f"qua_{k}"]
        ax.barh([1, 0], [guess, real], height=0.5, color=[GRAY, BLUE])
        ax.set_yticks([1, 0], ["Hình chuông\ndự đoán", "Thật"])
        ax.text(guess + real * 0.02, 1, vn(guess) if guess > 1 else "0,15", va="center")
        ax.text(real * 1.02, 0, f"{real}", va="center", fontweight="bold")
        ax.set_title(f"Lệch hơn {k} lần độ lệch chuẩn", fontsize=10, loc="left")
        ax.set(xlim=(0, real * 1.18), ylim=(-0.5, 1.5), xlabel="số ngày")
        ax.tick_params(length=0)
        ax.grid(False)
    save(fig, "g2-ngay-cuc-doan")


def left_behind() -> None:
    d = tn.survivors()
    rows = (
        (f"Còn trên HOSE ({d['con_lai']} mã)", d["con_lai_tb"], BLUE),
        (f"Tất cả ({d['tat_ca']} mã)", d["tat_ca_tb"], GRAY),
        (f"Đã rời HOSE ({d['da_roi']} mã)", d["da_roi_tb"], ORANGE),
    )
    fig, ax = plt.subplots(figsize=(7.4, 2.3))
    for i, (_, value, color) in enumerate(rows):
        ax.barh(-i, 100 * value, height=0.5, color=color)
        ax.text(100 * value - 1, -i, f"−{vn(-100 * value)}%", ha="right", va="center")
    ax.set_yticks([0, -1, -2], [r[0] for r in rows])
    ax.yaxis.tick_right()
    ax.tick_params(length=0)
    ax.spines["left"].set_visible(False)
    ax.spines["right"].set_visible(True)
    ax.set(xlim=(-72, 0), xlabel="thay đổi trung bình từ 31/12/2021 tới 24/12/2026, %")
    ax.grid(False)
    save(fig, "g3-con-song")


def two_views() -> None:
    price, guess, _, day = tn.forecast_series()
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.4, 3.5), gridspec_kw={"wspace": 0.3})
    x = years(day)[-250:]
    left.plot(x, price[1:][-250:], color=BLUE)
    left.plot(x, (price[:-1] * (1 + guess))[-250:], color=ORANGE, lw=1.1)
    left.set_title("Nhìn theo giá, 250 phiên cuối", fontsize=10, loc="left")
    left.set_xticks([2026, 2026.25, 2026.5, 2026.75], ["1/2026", "4", "7", "10"])
    left.set(ylabel="VN-Index", ylim=(1480, 1950))
    left.set_yticks([1500, 1600, 1700, 1800, 1900], ["1.500", "1.600", "1.700", "1.800", "1.900"])
    left.legend(["Thật", "Dự báo"], frameon=False, loc="lower left", fontsize=9)
    real = price[1:] / price[:-1] - 1
    right.scatter(100 * guess, 100 * real, s=9, color=BLUE, alpha=0.35, lw=0)
    right.axhline(0, color="#bbbbbb", lw=0.8)
    right.plot([-1, 1], [-1, 1], color=ORANGE, lw=1.4)
    right.text(1.05, -6.3, "đường cam: người\nđoán đúng hết", color=MUTED, fontsize=8.5, ha="right")
    right.set_xticks([-1, -0.5, 0, 0.5, 1], ["−1", "−0,5", "0", "0,5", "1"])
    right.set_title("Nhìn theo lợi suất, mọi phiên từ 2021", fontsize=10, loc="left")
    right.set(xlabel="dự báo, %", ylabel="thật, %", xlim=(-1.1, 1.1), ylim=(-7.4, 7.4))
    save(fig, "g4-hai-cach-nhin")


def clusters() -> None:
    _, day, r = tn.vn_index()
    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    ax.vlines(years(day), 0, 100 * np.abs(r), color=BLUE, lw=0.7)
    ax.axhline(2, color=ORANGE, lw=1)
    ax.text(2027.08, 2, "2%", color=MUTED, va="center")
    ax.set(ylim=(0, 7.2), xlim=(2017.55, 2027.05), ylabel="độ lớn thay đổi, %")
    ax.set_xticks(range(2018, 2028), [f"đầu\n{y}" for y in range(2018, 2028)])
    save(fig, "g5-don-cum")


def pulled_back() -> None:
    _, _, r = tn.vn_index()
    r, d = 100 * r, tn.volatility()
    at = range(20, len(r) - 19, 20)
    past = np.array([r[i - 20 : i].std() for i in at])
    future = np.array([r[i : i + 20].std() for i in at])
    line = np.array([0, 3.4])
    fig, ax = plt.subplots(figsize=(5.6, 4.2))
    ax.plot(line, line, color=GRAY, lw=1.2, ls="--")
    ax.plot(line, d["he_so_goc"] + d["he_so_doc"] * line, color=ORANGE)
    ax.scatter(past, future, s=26, color=BLUE, alpha=0.6, lw=0)
    ax.text(2.8, 3.12, "chép lại y nguyên", color=MUTED, ha="right")
    ax.text(3.4, 1.93, "công thức trộn", color=MUTED, ha="right")
    ax.set(xlim=(0, 3.45), ylim=(0, 3.45), xlabel="20 phiên trước, % một ngày")
    ax.set(ylabel="20 phiên sau, % một ngày")
    ticks = [0, 1, 2, 3]
    ax.set_xticks(ticks)
    ax.set_yticks(ticks)
    ax.grid(True, axis="both")
    save(fig, "g5-keo-ve")


def lucky_coins() -> None:
    before, after, index_before, index_after = tn.coins()
    k = before.argmax()
    fig, ax = plt.subplots(figsize=(6.4, 4))
    ax.scatter(100 * before, 100 * after, s=22, color=BLUE, alpha=0.45, lw=0)
    ax.scatter(100 * before[k], 100 * after[k], s=60, color=ORANGE, edgecolor="white", zorder=3)
    ax.scatter(100 * index_before, 100 * index_after, s=60, color=INK, edgecolor="white", zorder=3)
    ax.text(100 * before[k], 100 * after[k] - 5.5, "Đồng xu giỏi nhất", ha="right", va="center")
    ax.annotate(
        "VN-Index",
        (100 * index_before, 100 * index_after),
        (-34, 68),
        arrowprops={"arrowstyle": "-", "color": MUTED, "lw": 0.8},
    )
    ax.set(xlabel="lãi 2021 tới 2023, %", ylabel="lãi 2024 tới 24/12/2026, %")
    ax.grid(True, axis="both")
    save(fig, "g6-dong-xu")


def compound() -> None:
    year = np.arange(31)
    keep, take = 100 * 1.07**year, 100 + 7 * year
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    ax.fill_between(year, take, keep, color=BLUE, alpha=0.1, lw=0)
    ax.plot(year, keep, color=BLUE)
    ax.plot(year, take, color=GRAY)
    ax.text(30.4, keep[-1], f"để lãi lại\n{keep[-1]:.0f} triệu", va="center")
    ax.text(30.4, take[-1], f"rút lãi ra\n{take[-1]:.0f} triệu", va="center")
    ax.text(24.6, 370, "lãi của lãi", color=MUTED, ha="center")
    ax.set(xlim=(0, 30), ylim=(0, 800), xlabel="số năm", ylabel="triệu đồng")
    save(fig, "a2-lai-kep")


def flat_interest() -> None:
    month, owed = np.arange(1, 13), np.arange(12, 0, -1)
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.bar(month, owed, width=0.72, color=BLUE)
    ax.axhline(12, color=ORANGE)
    ax.axhline(6.5, color=INK, lw=1.2, ls="--")
    ax.text(12.6, 12.3, "lãi tính như thể vẫn nợ 12 triệu", ha="right", va="bottom")
    ax.text(12.6, 6.7, "trung bình chỉ nợ 6,5 triệu", ha="right", va="bottom")
    ax.set(xlim=(0.4, 12.7), ylim=(0, 14), xlabel="tháng", ylabel="số tiền còn nợ, triệu")
    ax.set_xticks(month)
    save(fig, "a2-lai-phang")


def payments() -> None:
    year = np.arange(1, 21)
    today = 10 / 1.07**year
    fig, ax = plt.subplots(figsize=(6.4, 3.4))
    ax.bar(year, [10] * 20, width=0.72, color="#dddddd")
    ax.bar(year, today, width=0.72, color=BLUE)
    for i in (0, 9, 19):
        ax.text(year[i], today[i] + 0.25, vn(today[i]), ha="center", fontsize=9)
    ax.text(0.6, 10.3, "nhận 10 triệu mỗi năm", color=MUTED)
    ax.text(20.4, 4.6, "đáng giá hôm nay", ha="right")
    ax.set(xlim=(0.4, 20.6), ylim=(0, 11.4), xlabel="năm thứ", ylabel="triệu đồng")
    ax.set_xticks([1, 5, 10, 15, 20])
    save(fig, "a3-dong-tien")


def more_stocks() -> None:
    d = pa.pick_stocks()
    size = [1, 5, 20, 50, 404]
    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    for y, n in enumerate(reversed(size)):
        low, mid, high = (100 * d[n][k] for k in ("kem_may", "giua", "may_man"))
        ax.plot([low, high], [y, y], color=BLUE, lw=9, alpha=0.3, solid_capstyle="round")
        ax.plot(mid, y, "o", color=BLUE, ms=9, mec="white", mew=1.5)
        if n < 404:
            ax.text(low - 4, y, f"{low:.0f}%".replace("-", "−"), ha="right", va="center")
            end = f"{high:+.0f}%".replace("-", "−")
            ax.text(high + 4, y, end, va="center", bbox={"fc": "white", "ec": "none", "pad": 1})
        else:
            ax.text(mid + 5, y, f"{mid:.0f}%".replace("-", "−"), va="center")
    ax.axvline(0, color=INK, lw=0.8)
    ax.set_yticks(range(5), [f"{n} mã" if n < 404 else "cả 404 mã" for n in reversed(size)])
    ax.set(xlim=(-105, 85), ylim=(-0.6, 4.6), xlabel="lãi lỗ sau 5 năm, %")
    ax.grid(False)
    ax.grid(True, axis="x")
    ax.tick_params(axis="y", length=0)
    save(fig, "a5-so-ma")


def pay_card() -> None:
    slow, _ = pa.card(lambda owed: 0.05 * owed)
    fixed, _ = pa.card(lambda _: 1.0)
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.plot(np.arange(133) / 12, slow[:133], color=ORANGE)
    ax.plot(np.arange(len(fixed)) / 12, fixed, color=BLUE)
    ax.text(4.1, 9.2, "trả tối thiểu 5%")
    ax.text(2.75, 1.2, "trả đều 1 triệu")
    ax.set(xlim=(0, 11.2), ylim=(0, 21), xlabel="số năm", ylabel="còn nợ, triệu đồng")
    ax.set_xticks(range(0, 12))
    ax.set_yticks(range(0, 21, 5))
    save(fig, "a6-tra-no")


def bond_prices() -> None:
    rate = np.linspace(0.02, 0.09, 71)
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.plot([2, 9], [100, 100], color=MUTED, lw=1, ls="--")
    for years, color in ((2, GRAY), (10, BLUE), (30, ORANGE)):
        price = [pb.bond(5, years, r) for r in rate]
        ax.plot(100 * rate, price, color=color)
        ax.text(9.1, price[-1], f"còn {years} năm: {price[-1]:.0f}", va="center")
    ax.plot(7, pb.bond(5, 10, 0.07), "o", color=BLUE, ms=8, mec="white", mew=1.5)
    ax.text(7.05, 88.5, "86", ha="left", va="bottom", fontweight="bold")
    ax.set(xlim=(2, 11), ylim=(50, 172), ylabel="giá bán được, mệnh giá 100")
    ax.set_xlabel("lãi suất thị trường đang đòi, % một năm", loc="left")
    ax.set_xticks(range(2, 10))
    save(fig, "b2-gia-trai-phieu")


def bad_year() -> None:
    fig, axes = plt.subplots(2, 1, figsize=(6.4, 4.2), sharex=True, sharey=True)
    bins = np.arange(-24.35, 11, 1.4)
    for ax, together, title in (
        (axes[0], 0.0, "mỗi công ty vỡ nợ riêng lẻ"),
        (axes[1], 0.1, "cứ khoảng 10 năm có một năm xấu chung"),
    ):
        result = pb.bond_results(100, together)
        height, _ = np.histogram(result, bins)
        middle = (bins[1:] + bins[:-1]) / 2
        color = np.where(middle < 0, ORANGE, BLUE)
        ax.bar(middle, 100 * height / len(result), width=1.2, color=color)
        ax.axvline(0, color=INK, lw=0.8)
        ax.set_title(title, loc="left", fontsize=10)
        ax.set_ylabel("% số lần thử")
    axes[1].text(-14, 6, "những năm bị lỗ", ha="center", color=INK)
    axes[1].set(xlim=(-23, 11), xlabel="lãi lỗ một năm của rổ 100 trái phiếu, đồng trên mỗi 100")
    fig.tight_layout()
    save(fig, "b3-nam-xau")


def index_and_stocks() -> None:
    d = pb.index_2026()
    rows = (
        ("có trọng số, như VN-Index", d["co_trong_so"], BLUE),
        ("có trọng số, bỏ 4 mã Vingroup", d["bo_nhom_vingroup"], GRAY),
        ("mọi mã nặng như nhau", d["chia_deu"], GRAY),
        ("mã đứng giữa", d["o_giua"], GRAY),
    )
    fig, ax = plt.subplots(figsize=(6.4, 2.6))
    for i, (_, value, color) in enumerate(rows):
        ax.barh(i, 100 * value, color=color, height=0.58)
        text = f"−{vn(abs(100 * value))}%"
        ax.text(100 * value - 0.4, i, text, ha="right", va="center", fontweight="bold")
    ax.set_yticks(range(4), [r[0] for r in rows], color=INK)
    ax.set(xlim=(-24, 0), ylim=(3.5, -0.5), xlabel="thay đổi từ đầu năm tới 24/12/2026, %")
    ax.grid(False)
    ax.tick_params(length=0)
    save(fig, "b5-bon-cach-tinh")


def house_after_five_years() -> None:
    growth = np.linspace(-0.05, 0.10, 61)
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axhline(0, color=INK, lw=0.8)
    for rate, color in ((0.10, BLUE), (0.14, ORANGE)):
        ax.plot(100 * growth, [pb.sell_after(5, g, rate) for g in growth], color=color)
        even = pb.break_even(5, rate)
        ax.plot(100 * even, 0, "o", color=color, ms=8, mec="white", mew=1.5)
        place = {"ha": "right", "va": "bottom"} if rate == 0.10 else {"ha": "left", "va": "top"}
        shift = -0.25 if rate == 0.10 else 0.25
        text = f"vay {rate:.0%}: hòa vốn khi tăng {vn(100 * even)}%"
        ax.text(100 * even + shift, 40 if rate == 0.10 else -60, text, **place)
    ax.set(xlim=(-5, 10.2), ylabel="lãi lỗ sau 5 năm, triệu đồng")
    ax.set_xlabel("giá nhà tăng bao nhiêu % mỗi năm")
    save(fig, "b8-nam-nam")


def home_and_abroad() -> None:
    spy, usd, sell = pb.year_end("spy"), pb.year_end("usd_mua"), pb.year_end("usd_ban")
    vnd = 100 * spy * usd / (spy[0] * sell[0])
    vnd[0] = 100
    index, year = pb.year_end("vn_index"), np.arange(2021, 2027)
    lines = (
        ("cổ phiếu Mỹ, tính bằng tiền Việt", vnd, ORANGE),
        ("cổ phiếu Mỹ, tính bằng USD", 100 * spy / spy[0], YELLOW),
        ("VN-Index", 100 * index / index[0], BLUE),
    )
    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    ax.plot([2021, 2026], [100, 100], color=MUTED, lw=1, ls="--")
    for name, value, color in lines:
        ax.plot(year, value, color=color, marker="o", ms=5, mec="white", mew=1)
        ax.text(2026.12, value[-1], f"{name}: {value[-1]:.0f}", va="center")
    ax.set(ylabel="từ 100 lúc cuối năm 2021", ylim=(50, 200), xlim=(2020.85, 2029.2))
    ax.set_xticks(year, [f"cuối\n{y}" for y in year])
    save(fig, "b9-trong-ngoai-nuoc")


def run_on_coin() -> None:
    owed, value, _ = np.array(pb.algorithmic()).T
    step = np.arange(len(owed))
    fig, ax = plt.subplots(figsize=(6.4, 3.5))
    ax.plot(step, value, color=ORANGE, marker="o", ms=5, mec="white", mew=1)
    ax.plot(step, owed, color=BLUE, marker="o", ms=5, mec="white", mew=1)
    ax.text(0.6, 1790, "tổng giá trị của L")
    ax.text(0.1, 640, "số U còn phải đổi")
    cross = int(np.argmax(value < owed))
    ax.annotate(
        "từ đây L không còn đủ\nđể đổi cho mọi người",
        (cross, value[cross]),
        (cross + 0.6, 1000),
        arrowprops={"arrowstyle": "->", "color": MUTED},
    )
    ax.set(ylim=(0, 2150), xlabel="vòng rút", ylabel="USD, ví dụ giả định")
    save(fig, "b11-vong-xoay")


def payoffs() -> None:
    price = np.linspace(70, 130, 121)
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axhline(0, color=INK, lw=0.8)
    ax.plot(price, price - 100, color=ORANGE)
    ax.plot(price, [pb.call_option(p) for p in price], color=BLUE)
    ax.text(83, -23, "hợp đồng tương lai", ha="left")
    ax.text(71, 2, "quyền chọn mua: mất tối đa 5", ha="left")
    ax.plot([100, 105], [0, 0], "o", color=INK, ms=5)
    ax.text(105.8, -1, "hòa vốn ở 105", va="top")
    ax.set(xlabel="giá tài sản lúc đáo hạn (hôm nay 100)", ylabel="lãi lỗ")
    save(fig, "b12-lai-lo")


def surrender() -> None:
    year = np.arange(1, 11)
    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    ax.plot(year, 250 * year, color=INK, lw=1.4, ls="--")
    ax.plot(year, pb.CASH_HIGH, color=BLUE, marker="o", ms=5, mec="white", mew=1)
    ax.plot(year, pb.CASH_LOW, color=ORANGE, marker="o", ms=5, mec="white", mew=1)
    ax.text(10.2, pb.CASH_HIGH[-1], "rút, nếu quỹ lãi 9%", va="center")
    ax.text(10.2, 2620, "tổng đã đóng", va="center")
    ax.text(10.2, 2300, "rút, nếu quỹ lãi 1,3%", va="center")
    ax.annotate("hủy sau 1 năm:\nnhận lại 0", (1, 0), (1.1, 900), arrowprops={"arrowstyle": "->"})
    ax.set(xlim=(0.6, 13.4), ylim=(-80, 3900), xlabel="cuối năm thứ", ylabel="triệu đồng")
    ax.set_xticks(year)
    save(fig, "b13-gia-tri-hoan-lai")


def risk_and_return() -> None:
    d = pb.compare()
    names = {
        "vn_index": ("VN-Index, chưa có cổ tức", BLUE),
        "vang_usd": ("Vàng thế giới, USD", YELLOW),
        "btc_usd": ("Bitcoin, USD", ORANGE),
    }
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.axhline(0, color=INK, lw=0.8)
    ax.plot(0, 5, "o", color=GRAY, ms=10, mec="white", mew=1.5)
    ax.text(1.8, 5, "Tiết kiệm, lấy tròn 5%", va="center")
    for key, (name, color) in names.items():
        x, y = 100 * d[key]["dao_dong_nam"], 100 * d[key]["moi_nam"]
        ax.plot(x, y, "o", color=color, ms=10, mec="white", mew=1.5)
        side = -1.8 if key == "btc_usd" else 1.8
        ax.text(
            x + side,
            y + (1 if key == "vn_index" else 0),
            name,
            va="center",
            ha="right" if side < 0 else "left",
        )
    ax.set(xlim=(-1.5, 60), ylim=(-3, 18), ylabel="lãi trung bình mỗi năm, %")
    ax.set_xlabel("dao động trong một năm, %")
    save(fig, "b14-lai-va-dao-dong")


def order_book() -> None:
    fig, ax = plt.subplots(figsize=(6.6, 3.5))
    rows = sorted(pc.SELL_ORDERS, reverse=True) + pc.BUY_ORDERS
    for i, (price, size) in enumerate(rows):
        color = ORANGE if price >= 20_000 else BLUE
        y = i + (0.7 if price < 20_000 else 0)
        ax.barh(y, size, color=color, height=0.62)
        ax.text(-60, y, f"{price:,}".replace(",", "."), ha="right", va="center", fontweight="bold")
        ax.text(size + 25, y, f"{size:,} cổ phiếu".replace(",", "."), va="center")
    ax.text(1_890, 1, "bên bán\nchờ bán", color=MUTED, ha="right", va="center")
    ax.text(1_890, 4.0, "bên mua\nchờ mua", color=MUTED, ha="right", va="center")
    ax.text(0, 2.85, "chỗ trống 50 đồng giữa hai bên", color=MUTED, va="center", fontsize=9)
    ax.set(xlim=(-330, 1_900), ylim=(6.2, -0.5))
    ax.axis("off")
    save(fig, "c1-so-lenh")


def flow_and_next_day() -> None:
    d = pc.up_days("2026")
    fig, ax = plt.subplots(figsize=(6.8, 3.3))
    groups = (("Ngay hôm đó", "cung_ngay"), ("Phiên hôm sau", "hom_sau"))
    for i, (_, key) in enumerate(groups):
        for shift, side, color in ((-0.19, "ban", ORANGE), (0.19, "mua", BLUE)):
            value = 100 * d[f"{key}_{side}"]
            name = "khối ngoại bán ròng" if side == "ban" else "khối ngoại mua ròng"
            ax.bar(i + shift, value, width=0.36, color=color, label=None if i else name)
            text = {"ha": "center", "color": "white", "fontweight": "bold", "fontsize": 11}
            ax.text(i + shift, 4, f"{value:.0f}%", **text)
    ax.plot([-0.5, 1.5], [100 * d["nen"]] * 2, color=INK, lw=1, ls="--")
    ax.text(1.54, 100 * d["nen"], f"tính chung mọi\nphiên: {100 * d['nen']:.0f}%", va="center")
    ax.set_xticks(range(2), [g[0] for g in groups], color=INK)
    ax.set(ylim=(0, 92), xlim=(-0.5, 2.1), ylabel="phiên VN-Index tăng, %")
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, loc="upper right")
    save(fig, "c2-hom-do-hom-sau")


def three_ways() -> None:
    d = pc.rights()
    rows = (
        ("Trước ngày không hưởng quyền", d["truoc"], 0),
        ("Nộp 250 nghìn, mua đủ 25 cổ phiếu", d["mua_them"], 0),
        ("Bán cả 100 quyền mua", 100 * d["gia_moi"], 100 * d["gia_mot_quyen_mua"]),
        ("Quên, không làm gì", d["bo_quen"], 0),
    )
    fig, ax = plt.subplots(figsize=(7.4, 2.9))
    for i, (_, shares, cash) in enumerate(rows):
        lost = i == 3
        ax.barh(i, shares, color=GRAY if i == 0 else ORANGE if lost else BLUE, height=0.56)
        if cash:
            ax.barh(i, cash - 6, left=shares + 6, color=YELLOW, height=0.56)
        text = f"{shares + cash:,.0f}".replace(",", ".")
        note = "  (120 tiền bán quyền)" if cash else "  mất 120" if lost else ""
        ax.text(shares + cash + 20, i, text, va="center", fontweight="bold")
        ax.text(shares + cash + 215, i, note, va="center", color=MUTED)
    ax.set_yticks(range(4), [r[0] for r in rows], color=INK)
    ax.set(xlim=(0, 2_900), ylim=(3.5, -0.5), xlabel="tài sản, nghìn đồng (đã trừ tiền nộp thêm)")
    ax.set_xticks([0, 500, 1_000, 1_500], ["0", "500", "1.000", "1.500"])
    ax.grid(False)
    ax.tick_params(length=0)
    save(fig, "c3-quyen-mua")


def margin() -> None:
    fall = np.linspace(0, -0.55, 200)
    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    ax.plot(-100 * fall, 100 * (1 + fall), color=BLUE)
    ax.plot(-100 * fall, 200 * (1 + fall) - 100, color=ORANGE)
    ax.axhline(0, color=INK, lw=0.8)
    ax.text(55.8, 45, "không vay", va="center")
    ax.text(55.8, -10, "vay thêm 100", va="center")
    for floor, y, text in ((0.35, 34, "tỷ lệ còn 35%"), (0.30, 12, "tỷ lệ còn 30%")):
        x = -100 * pc.call_at(100, 100, floor)
        own = 200 * (1 - x / 100) - 100
        ax.plot(x, own, "o", color=ORANGE, ms=8, mec="white", mew=1.5, zorder=3)
        ax.annotate(
            f"giảm {vn(x)}%: {text}",
            (x, own - 2),
            (1.5, y),
            va="center",
            arrowprops={"arrowstyle": "-", "color": MUTED, "lw": 0.9, "relpos": (1, 0.5)},
        )
    ax.set(
        xlabel="cổ phiếu giảm, %", ylabel="vốn của bạn, triệu đồng", xlim=(0, 66), ylim=(-15, 104)
    )
    ax.set_xticks(range(0, 51, 10))
    save(fig, "c4-margin")


def kos() -> None:
    rows, d = pc.read("kos-2026.csv"), pc.kos_floor_run()
    day = [r["ngay"] for r in rows]
    price = np.array([float(r["dong_cua"]) for r in rows])
    i, j = day.index(d["tu"]) - 1, day.index(d["den"])
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    ax.plot(range(len(day)), price, color=GRAY, lw=1.6)
    ax.plot(range(i, j + 1), price[i : j + 1], color=ORANGE, marker="o", ms=4, mec="white", mew=0.6)
    ax.text(i + 9, 19.5, "29 phiên giảm sàn liền nhau")
    ax.text(i + 1.2, price[i], "18/9: 30.050 đồng", va="center")
    ax.text(j + 0.5, 6.2, "29/10: 3.800 đồng")
    marks = [next(k for k, x in enumerate(day) if x[:7] == f"2026-{m:02d}") for m in range(9, 13)]
    ax.set_xticks(marks, [f"tháng {m}" for m in range(9, 13)])
    ax.set(ylim=(0, 35), ylabel="giá đóng cửa, nghìn đồng")
    save(fig, "c4-kos")


def flow_2026() -> None:
    flow = pc.net_by_month()
    rows = [r for r in pc.read("vn-index-theo-ngay.csv") if r["ngay"] >= "2025-12-31"]
    day = years(np.array([r["ngay"] for r in rows]))
    fig, (top, low) = plt.subplots(
        2, 1, figsize=(7.4, 5.0), sharex=True, height_ratios=(1.25, 1), layout="constrained"
    )
    top.plot(day, [float(r["vn_index"]) for r in rows], color=BLUE, lw=1.6)
    top.set(ylabel="VN-Index", ylim=(1_450, 1_980))
    middle = 2026 + (np.arange(12) + 0.5) / 12
    box = {"fontsize": 9, "bbox": {"fc": "white", "ec": "none", "pad": 0.8}, "zorder": 5}
    low.bar(middle, list(flow.values()), width=0.06, color=ORANGE)
    for x, value in zip(middle, flow.values(), strict=True):
        low.text(x, value - 0.6, vn(value).replace("-", "−"), ha="center", va="top", **box)
    low.axhline(0, color=INK, lw=0.8)
    low.set(ylabel="khối ngoại mua ròng,\nnghìn tỷ đồng", ylim=(-28, 2))
    start = years(np.array(["2026-09-21"]))[0]
    for ax in (top, low):
        ax.axvline(start, color=INK, lw=1, ls="--")
    top.text(start + 0.012, 1_935, "21/9: nâng hạng\ncó hiệu lực", va="center")
    low.set_xticks(middle, [f"T{m}" for m in range(1, 13)])
    low.tick_params(axis="x", length=0)
    save(fig, "c6-dong-von")


def key_chain() -> None:
    fig, ax = plt.subplots(figsize=(7.4, 3.5))
    boxes = (
        (0, "12 tới 24 từ\nkhôi phục", ORANGE),
        (3.1, "Khóa riêng", ORANGE),
        (6.3, "Khóa công khai", BLUE),
        (9.3, "Địa chỉ ví", BLUE),
    )
    for x, text, color in boxes:
        style = {"boxstyle": "round,pad=0.55", "fc": "white", "ec": color, "lw": 1.8}
        ax.text(x, 1, text, ha="center", va="center", bbox=style, fontsize=11)
    arrow = {"arrowstyle": "->", "color": MUTED, "lw": 1.4}
    for a, b in ((1.1, 2.1), (4.15, 4.9), (7.75, 8.35)):
        ax.annotate("", (b, 1), (a, 1), arrowprops=arrow)
    back = {"arrowstyle": "->", "color": MUTED, "lw": 1.2, "ls": "--"}
    ax.annotate("", (3.1, 0.7), (9.3, 0.7), arrowprops=back | {"connectionstyle": "arc3,rad=-0.12"})
    ax.text(6.2, 0.26, "đi ngược lại: không ai làm nổi", ha="center", color=MUTED)
    ax.text(1.5, 1.72, "GIỮ KÍN", ha="center", color=INK, fontweight="bold")
    ax.text(1.5, 1.5, "ai có thì chuyển được tiền đi", ha="center", color=MUTED)
    ax.text(7.5, 1.72, "CHO NGƯỜI KHÁC XEM ĐƯỢC", ha="center", color=INK, fontweight="bold")
    ax.text(7.5, 1.5, "dùng để nhận tiền", ha="center", color=MUTED)
    ax.set(xlim=(-1.3, 10.5), ylim=(0.2, 1.85))
    ax.axis("off")
    save(fig, "c7-khoa")


def prison_ranges() -> None:
    fig, ax = plt.subplots(figsize=(7.4, 4.3), layout="constrained")
    for i, (_, low, high, life) in enumerate(pe.PRISON):
        player = "người chơi" in pe.PRISON[i][0]
        ax.barh(i, high - low, left=low, color=ORANGE if player else BLUE, height=0.5)
        start = "6 tháng" if low < 1 else f"{low}"
        label = f"{start} tới {high} năm" + (",\nhoặc chung thân" if life else "")
        ax.text(high + 0.35, i, label, va="center", fontsize=9)
    ax.set_yticks(range(len(pe.PRISON)), [row[0] for row in pe.PRISON], color=INK, fontsize=9)
    ax.set(xlim=(0, 26), ylim=(len(pe.PRISON) - 0.5, -0.5), xlabel="số năm tù theo điều luật")
    ax.set_xticks(range(0, 21, 5))
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    ax.tick_params(length=0)
    save(fig, "e4-khung-tu")


def cheap_and_dear() -> None:
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3), sharey=True)
    for ax, name, title, d in zip(axes, ("pe", "pb"), ("P/E", "P/B"), (0, 1), strict=True):
        groups = pd_.cheap_groups(name)
        for i, g in enumerate(groups):
            y = 100 * g["giua"]
            ax.bar(i, y, width=0.62, color=BLUE)
            ax.text(i, y - 2, f"−{abs(y):.0f}%", ha="center", va="top", fontweight="bold")
        ends = [
            f"dưới {vn(groups[0]['toi']) if d else round(groups[0]['toi'])}",
            *(
                f"{vn(a['toi']) if d else round(a['toi'])} tới\n"
                f"{vn(b['toi']) if d else round(b['toi'])}"
                for a, b in zip(groups, groups[1:-1], strict=False)
            ),
            f"trên {vn(groups[-2]['toi']) if d else round(groups[-2]['toi'])}",
        ]
        ax.set_xticks(range(4), ends, color=INK)
        ax.set_title(f"Xếp theo {title} cuối 2021", loc="left", fontsize=10)
        ax.set(ylim=(-75, 0))
        ax.set_yticks([-60, -40, -20, 0], ["−60%", "−40%", "−20%", "0"])
        ax.spines["bottom"].set_visible(False)
        ax.tick_params(length=0)
    axes[0].set_ylabel("mã đứng giữa nhóm, sau 5 năm")
    fig.tight_layout()
    save(fig, "d2-re-va-dat")


def cafe_value() -> None:
    rows = [(f"{100 * g:.0f}%", pd_.cafe(g)) for g in (0.0, 0.05, 0.10)]
    fig, ax = plt.subplots(figsize=(7.4, 2.5))
    for i, (_, d) in enumerate(rows):
        ax.barh(i, d["nam_nam"], color=BLUE, height=0.56, label="năm năm đầu" if i == 0 else None)
        ax.barh(
            i,
            d["phan_sau"],
            left=d["nam_nam"] + 6,
            color=YELLOW,
            height=0.56,
            label="từ năm thứ sáu trở đi" if i == 0 else None,
        )
        text = f"{d['tong']:,.0f}".replace(",", ".")
        ax.text(d["tong"] + 20, i, text, va="center", fontweight="bold")
    ax.set_yticks(range(3), [f"tăng {r[0]} một năm" for r in rows], color=INK)
    ax.set(xlim=(0, 1600), ylim=(2.6, -0.9), xlabel="giá trị quán cà phê hôm nay, triệu đồng")
    ax.legend(frameon=False, ncol=2, loc="upper left", bbox_to_anchor=(0, 1.08))
    ax.grid(False)
    ax.tick_params(length=0)
    save(fig, "d3-quan-ca-phe")


def candles() -> None:
    rows = ((20.0, 21.0, 21.5, 19.8, "Ngày tăng"), (21.0, 20.2, 21.3, 19.9, "Ngày giảm"))
    fig, ax = plt.subplots(figsize=(7.4, 3))
    for x, (start, end, high, low, name), color in zip((1, 3.4), rows, (BLUE, ORANGE), strict=True):
        ax.plot([x, x], [low, high], color=color, lw=2)
        ax.bar(x, abs(end - start), bottom=min(start, end), width=0.5, color=color)
        for y, text in (
            (high, f"cao nhất {vn(high)}"),
            (start, f"mở cửa {vn(start)}"),
            (end, f"đóng cửa {vn(end)}"),
            (low, f"thấp nhất {vn(low)}"),
        ):
            ax.plot([x + 0.28, x + 0.45], [y, y], color="#bbbbbb", lw=0.8)
            ax.text(x + 0.5, y, text, va="center")
        ax.text(x, 21.85, name, ha="center", fontweight="bold")
    ax.set(xlim=(0.3, 5.3), ylim=(19.6, 22.05))
    ax.axis("off")
    save(fig, "d4-nen")


def which_is_real() -> None:
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 4.2), sharex=True)
    for ax, y, name in zip(axes.flat, pd_.four_charts(), "1234", strict=True):
        ax.plot(y, color=INK, lw=1.2)
        ax.set_title(f"Hình {name}", loc="left", fontsize=10)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.grid(False)
    fig.tight_layout()
    save(fig, "d4-hinh-nao-that")


def two_betas() -> None:
    move, index = pd_.by_month()
    code = pd_.pa.codes()
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.3), sharey=True)
    for ax, name in zip(axes, ("SSI", "VNM"), strict=True):
        y = move[code.index(name)]
        beta, alpha = pd_.line(index, y)
        x = np.array([-0.13, 0.17])
        ax.axhline(0, color="#bbbbbb", lw=0.8)
        ax.axvline(0, color="#bbbbbb", lw=0.8)
        ax.scatter(100 * index, 100 * y, s=16, color=BLUE, alpha=0.75, linewidths=0)
        ax.plot(100 * x, 100 * (alpha + beta * x), color=ORANGE)
        ax.set_title(f"{name}: beta {beta:.1f}".replace(".", ","), loc="left", fontsize=10)
        ax.set(xlabel="VN-Index trong tháng, %", ylim=(-45, 45))
    axes[0].set_ylabel("cổ phiếu trong tháng, %")
    fig.tight_layout()
    save(fig, "d6-hai-beta")


def ten_groups() -> None:
    part = [100 * v for v in pg.credit()["muoi_nhom"]]
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    ax.bar(range(1, 11), part, width=0.75, color=BLUE)
    for i, v in enumerate(part, 1):
        ax.text(i, v + 1.6, f"{v:.0f}", ha="center", color=INK, zorder=5,
                bbox={"fc": "white", "ec": "none", "pad": 0.8})  # fmt: skip
    ax.axhline(100 * 5 / 45, color=ORANGE, lw=1.6, ls="--")
    ax.text(0.6, 21, "ngưỡng hòa vốn 11%", color=INK)
    ax.set(ylim=(0, 82), xlim=(0.4, 10.6), ylabel="% không trả được",
           xlabel="nhóm theo điểm, 1 là an toàn nhất")  # fmt: skip
    ax.set_xticks(range(1, 11))
    save(fig, "g10-muoi-nhom")


def cat_and_mouse() -> None:
    d = pg.cat_and_mouse()
    month = np.arange(1, len(d["mot_lan"]) + 1)
    fig, ax = plt.subplots(figsize=(7.4, 3.4))
    for key, color, text in (
        ("hang_thang", BLUE, "train lại\nmỗi tháng"),
        ("mot_lan", ORANGE, "train\nmột lần"),
    ):
        ax.plot(month, 100 * d[key], color=color)
        ax.text(month[-1] + 0.15, 100 * d[key][-3:].mean(), text, va="center", color=INK)
    turn = d["doi"] - 6 + 0.5
    ax.axvline(turn, color=GRAY, lw=1.2, ls="--")
    ax.text(turn + 0.1, 92, "kẻ gian đổi cách làm", color=MUTED)
    ax.set(ylim=(0, 100), xlim=(0.8, 13.6), xlabel="tháng", ylabel="% gian lận bắt được")
    ax.set_xticks(range(1, 13))
    save(fig, "g11-doi-cach")


def crashes() -> None:
    names = [c[0] for c in pe.CRASHES][::-1]
    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    for i, name in enumerate(names):
        one = pe.crash(name)
        ax.barh(i, 100 * one["mat"], height=0.62, color=BLUE)
        ax.text(100 * one["mat"] - 1.5, i, f"−{100 * one['mat']:.0f}%", va="center", ha="right",
                color="white", fontweight="bold")  # fmt: skip
        back = one["ve_dinh_nam"]
        if back is None:
            text = "chưa về lại"
        elif back < 1:
            text = f"{12 * back:.0f} tháng"
        else:
            text = f"{vn(back)} năm"
        ax.text(100, i, text, va="center", color=INK)
    ax.text(100, len(names) - 0.25, "về lại đỉnh sau", color=MUTED)
    ax.set_yticks(range(len(names)), names)
    ax.set(xlim=(0, 122), ylim=(-0.6, len(names) + 0.1))
    ax.set_xticks([])
    ax.grid(visible=False)
    ax.spines["bottom"].set_visible(False)
    save(fig, "e3-cu-sap")


if __name__ == "__main__":
    for draw in (
        four_people,
        five_years,
        purchasing_power,
        recover,
        vn_index_falls,
        fees,
        gold_premium,
        bitcoin_log,
        fed_chain,
        vic_split,
        extreme_days,
        left_behind,
        two_views,
        clusters,
        pulled_back,
        lucky_coins,
        compound,
        flat_interest,
        payments,
        more_stocks,
        pay_card,
        bond_prices,
        bad_year,
        index_and_stocks,
        house_after_five_years,
        home_and_abroad,
        run_on_coin,
        payoffs,
        surrender,
        risk_and_return,
        order_book,
        flow_and_next_day,
        three_ways,
        margin,
        kos,
        flow_2026,
        key_chain,
        prison_ranges,
        cheap_and_dear,
        cafe_value,
        candles,
        which_is_real,
        two_betas,
        crashes,
        ten_groups,
        cat_and_mouse,
    ):
        draw()
