"""Dự án H5: hỏi đáp trên báo cáo tài chính, câu trả lời nào cũng kèm số trang.

Chạy: ``uv run python du-an/h5_hoi_dap.py``. Phần tìm trang tự viết, không cần LLM.
Muốn có câu trả lời thành lời thì lấy đoạn văn bản do ``prompt()`` tạo ra, đưa cho LLM bạn dùng.
Muốn đọc file PDF có chữ: ``uv run --with pypdf python du-an/h5_hoi_dap.py bao-cao.pdf``.
"""

import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

SAMPLE = Path(__file__).parent / "bao-cao-mau.txt"
OUT = Path(__file__).parent / "ra" / "hoi-llm.txt"
LEAST = 4.0  # điểm cao nhất dưới mức này thì coi như không có trong tài liệu
COMMON = set(
    "là của và các có cho tại trong bao nhiêu gì nào năm công ty thế ở được với theo".split()
)

# Câu hỏi để chấm: (câu hỏi, trang đúng). None nghĩa là trong báo cáo không có.
QUESTIONS = (
    ("Kiểm toán viên đưa ra ý kiến loại nào?", 2),
    ("Hàng tồn kho cuối năm là bao nhiêu?", 3),
    ("Vốn chủ sở hữu là bao nhiêu?", 4),
    ("Doanh thu thuần năm nay?", 5),
    ("Dòng tiền từ hoạt động kinh doanh là bao nhiêu?", 6),
    ("Khoản phải thu quá hạn bao nhiêu ngày, bao nhiêu tiền?", 8),
    ("Lãi suất các khoản vay ngắn hạn?", 9),
    ("Kế hoạch xây nhà máy mới cần bao nhiêu vốn?", 10),
    ("Công ty nợ ngân hàng bao nhiêu tiền?", 4),
    ("Lương của tổng giám đốc?", None),
    ("Dự báo giá cổ phiếu quý sau?", None),
)


def read(path: Path) -> list[str]:
    if path.suffix.lower() == ".pdf":
        from pypdf import PdfReader

        return [page.extract_text() or "" for page in PdfReader(path).pages]
    text = path.read_text(encoding="utf-8-sig")
    return [x.strip() for x in re.split(r"=== trang \d+ ===", text)[1:]] or [text]


def almost_empty(pages: list[str], least: int = 5) -> list[int]:
    """Số của những trang gần như không có chữ, thường là ảnh chụp."""
    return [n for n, p in enumerate(pages, 1) if len(re.findall(r"[^\W\d]+", p)) < least]


def words(text: str) -> list[str]:
    """Từng tiếng, và từng cặp tiếng liền nhau để giữ được cụm như "tồn kho"."""
    text = unicodedata.normalize("NFC", text.lower())  # một chữ có dấu có hai cách lưu
    one = [w for w in re.findall(r"\w+", text) if not w.isdigit()]
    return [w for w in one if w not in COMMON] + [
        f"{a} {b}" for a, b in zip(one, one[1:], strict=False)
    ]


class Search:
    """BM25: từ hiếm đáng giá hơn từ phổ biến, trang dài không được lợi chỉ vì dài."""

    def __init__(self, pages: list[str], k: float = 1.5, b: float = 0.75):
        self.count = [Counter(words(p)) for p in pages]
        self.size = [sum(c.values()) for c in self.count]
        self.mean, self.k, self.b = sum(self.size) / len(pages), k, b
        seen = Counter(w for c in self.count for w in c)
        self.rare = {w: math.log(1 + (len(pages) - n + 0.5) / (n + 0.5)) for w, n in seen.items()}

    def top(self, question: str, n: int = 3) -> list[tuple[int, float]]:
        ask, scores = set(words(question)), []
        for i, (c, size) in enumerate(zip(self.count, self.size, strict=True)):
            norm = self.k * (1 - self.b + self.b * size / self.mean)
            s = sum(self.rare[w] * c[w] * (self.k + 1) / (c[w] + norm) for w in ask if w in c)
            scores.append((i + 1, s))
        return sorted(scores, key=lambda x: -x[1])[:n]


def prompt(question: str, pages: list[str], found: list[tuple[int, float]]) -> str:
    context = "\n\n".join(f"[trang {n}]\n{pages[n - 1]}" for n, _ in found)
    return (
        "Chỉ dùng các trang dưới đây để trả lời. Mỗi con số phải kèm số trang và đơn vị. "
        "Không tự cộng trừ: chỉ nêu những số cần dùng. "
        'Không thấy thì trả lời đúng câu "Không có trong tài liệu".\n\n'
        f"{context}\n\nCâu hỏi: {question}"
    )


def grade(search: Search, least: float = LEAST) -> dict:
    """Tìm đúng trang ở vị trí đầu, trong ba trang đầu, và biết từ chối câu không có đáp án."""
    rows = []
    for question, page in QUESTIONS:
        found = search.top(question)
        said = found[0][0] if found[0][1] >= least else None
        rows.append((question, page, said, page in [n for n, _ in found], found[0][1]))
    real = [r for r in rows if r[1]]
    return {
        "dong": rows,
        "dung_ngay": sum(r[1] == r[2] for r in real) / len(real),
        "trong_ba_trang": sum(r[3] for r in real) / len(real),
        "biet_tu_choi": sum(r[2] is None for r in rows if r[1] is None),
        "khong_co_dap_an": sum(r[1] is None for r in rows),
    }


if __name__ == "__main__":
    pages = read(Path(sys.argv[1]) if len(sys.argv) > 1 else SAMPLE)
    empty = almost_empty(pages)
    if len(empty) == len(pages):
        sys.exit("Không trang nào có chữ. File này có lẽ là ảnh chụp, cần nhận dạng chữ trước.")
    if empty:
        print("Các trang gần như không có chữ, công cụ không đọc được:", empty)
    search = Search(pages)
    if len(sys.argv) > 1:
        while question := input("Hỏi (để trống là thoát): "):
            found = search.top(question)
            print("trang và điểm:", [(n, round(s, 1)) for n, s in found])
            if found[0][1] < LEAST:
                print(f"điểm cao nhất dưới {LEAST}: có thể không có trong tài liệu")
                continue
            OUT.parent.mkdir(exist_ok=True)
            OUT.write_text(prompt(question, pages, found), encoding="utf-8")
            print("đoạn văn bản để đưa cho LLM nằm ở", OUT)
    else:
        report = grade(search)
        for question, page, said, near, score in report["dong"]:
            mark = "đúng" if page == said else "gần" if near else "sai"
            print(f"{mark:5} cần trang {page}, tìm ra {said}, điểm {score:4.1f}  {question}")
        print({k: v for k, v in report.items() if k != "dong"})
        print("\n--- văn bản đưa cho LLM ---\n")
        print(prompt(QUESTIONS[1][0], pages, search.top(QUESTIONS[1][0], 1)))
