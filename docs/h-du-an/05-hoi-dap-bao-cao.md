# H5. Hỏi đáp trên báo cáo tài chính

!!! abstract "Học xong bài này"
    - Có một công cụ nhỏ: gõ câu hỏi, nhận về **số trang** cần mở trong báo cáo.
    - Biết ghép nó với một LLM để có câu trả lời thành lời, kèm trích dẫn.
    - Có một bộ câu hỏi để chấm, trong đó có cả câu **không có đáp án**.

    **Phần H:** dự án 5 trong 5. **Thời gian:** hai buổi. **Dùng kiến thức từ:** [bài D1](../d-dat-hay-re/01-bao-cao-tai-chinh.md) và [bài G12](../g-bai-toan/12-nlp-llm.md).

## 1. Một câu hay nghe

> "Quăng cả file PDF 90 trang cho AI rồi hỏi là xong, làm gì cho cực."

Với một file và vài câu hỏi thì đúng là vậy. Nhưng muốn dùng cho công việc thì phải trả lời được hai câu: con số đó **ở trang nào**, và công cụ này **sai bao nhiêu phần trăm**.

!!! predict "Đoán thử trước khi đọc tiếp"
    Một công cụ chỉ đếm từ trùng nhau, không hiểu nghĩa gì cả. Với 9 câu hỏi về một báo cáo 10 trang, nó tìm đúng trang được mấy câu?

## 2. Ba bước

1. **Cắt** báo cáo thành từng trang. Trang là đơn vị tự nhiên nhất vì người đọc mở lại được.
2. **Tìm** vài trang liên quan nhất tới câu hỏi.
3. **Trả lời** chỉ dựa trên các trang đó, kèm số trang.

Cách làm này có tên là **RAG** (*retrieval-augmented generation*): tìm trước, viết sau. Bước 1 và 2 không cần LLM. Repo làm sẵn hai bước đó, và soạn sẵn đoạn văn bản cho bước 3.

## 3. Tìm trang bằng cách đếm từ

Ý tưởng, với ba trang rất ngắn *(ví dụ giả định)*:

| Trang | Nội dung |
|---|---|
| 1 | hàng tồn kho cuối năm |
| 2 | vay ngắn hạn cuối năm |
| 3 | doanh thu cuối năm |

Câu hỏi: "tồn kho cuối năm". Cụm "cuối năm" có ở cả ba trang nên không giúp phân biệt. Từ "tồn kho" chỉ có ở trang 1, nên đáng giá nhất.

Công thức **BM25** làm đúng việc đó: từ càng hiếm thì càng nhiều điểm, và trang dài không được lợi chỉ vì có nhiều chữ. Nó có từ thập niên 1990 và tới nay vẫn là baseline khó thắng.

Tiếng Việt có một điểm riêng: "tồn kho" là một từ nhưng viết thành hai tiếng. Chương trình tính cả từng tiếng và từng **cặp tiếng liền nhau**, nên giữ được cụm này mà không cần công cụ tách từ.

## 4. Chạy thử

```bash
uv run python du-an/h5_hoi_dap.py
```

Báo cáo mẫu là của một công ty **giả định**, 10 trang. Có 11 câu hỏi, trong đó 2 câu không có đáp án trong báo cáo. Kết quả:

| | Kết quả |
|---|---|
| Đúng trang ngay ở vị trí đầu | **8 trên 9 câu** có đáp án |
| Từ chối đúng khi không có đáp án | **1 trên 2 câu** |

Vậy đáp án là 8 trên 9. Hai câu sai đáng xem hơn tám câu đúng:

**"Công ty nợ ngân hàng bao nhiêu tiền?"** Báo cáo viết "vay ngắn hạn", "vay dài hạn", không có chữ "nợ ngân hàng". Đếm từ thì không biết hai cách nói đó là một. Đây là chỗ tìm theo **nghĩa** (*embedding*) giúp được. Cách khác rẻ hơn: một bảng từ đồng nghĩa vài chục dòng.

**"Dự báo giá cổ phiếu quý sau?"** Báo cáo không có, nhưng công cụ vẫn đưa ra trang 5, vì trang đó có chữ "giá" trong "giá vốn", chữ "sau" trong "sau thuế" và chữ "báo" trong "báo cáo". Đưa trang này cho LLM thì có nguy cơ nó cố trả lời.

**Mức điểm để từ chối.** Công cụ nói "không có" khi điểm cao nhất dưới **4,0**. Con số này được chọn cho đúng báo cáo mẫu. Báo cáo dài hơn, nhiều chữ hơn thì điểm sẽ khác. Đem dùng cho file khác thì phải thử vài câu không có đáp án rồi chọn lại.

## 5. Ghép với LLM

Hàm `prompt()` soạn sẵn đoạn văn bản gồm: quy tắc, các trang tìm được có đánh số, và câu hỏi. Chạy công cụ với một file rồi gõ câu hỏi, đoạn văn bản được ghi vào `du-an/ra/hoi-llm.txt`. Bạn dán nó vào LLM mình được phép dùng. Thử ngay trên báo cáo mẫu:

```bash
uv run python du-an/h5_hoi_dap.py du-an/bao-cao-mau.txt
```

 Bốn quy tắc trong đó đều có lý do:

| Quy tắc | Để chặn lỗi gì |
|---|---|
| Chỉ dùng các trang dưới đây | Lấy số từ trí nhớ |
| Mỗi con số phải kèm số trang và **đơn vị** | Nhầm triệu với tỷ |
| Không tự cộng trừ | Tính sai. Việc tính để Python làm |
| Không thấy thì nói "Không có trong tài liệu" | Đoán bừa |

Sau đó vẫn phải kiểm: con số trong câu trả lời **có xuất hiện nguyên văn** ở trang được dẫn không? Việc này viết bằng vài dòng Python. Nó bắt được số không có trong tài liệu, nhưng **không** bắt được số lấy nhầm cột, ví dụ lấy năm trước thay vì năm nay. Lỗi đó phải mở trang ra xem.

Đơn vị cũng dễ mất: nhiều báo cáo chỉ ghi "Đơn vị tính: triệu đồng" ở trang đầu. Báo cáo thật mà như vậy thì luôn đưa kèm trang đó.

!!! warning "Đừng đưa tài liệu nội bộ của công ty vào LLM công cộng"
    Báo cáo đã công bố thì được. Hồ sơ khách hàng, số liệu chưa công bố thì không, trừ khi công ty có quy định cho phép.

## 6. Chấm công cụ của mình

Bộ câu hỏi là phần quan trọng nhất của dự án này. Mỗi dòng gồm câu hỏi và trang đúng. Nên có ít nhất 30 câu, chia như sau:

- Câu dùng đúng chữ trong báo cáo.
- Câu nói theo cách khác, như "nợ ngân hàng".
- Câu cần **hai trang**, như ROE cần lợi nhuận và vốn chủ.
- Câu hỏi năm trước, dễ lấy nhầm cột.
- Câu **không có đáp án**, khoảng một phần năm.

Rồi chấm hai lần, tách riêng: **tìm có đúng trang không**, và **trả lời có đúng số không**. Gộp hai thứ lại thì khi sai không biết sửa ở đâu.

## 7. Dùng với file PDF thật

```bash
uv run --with pypdf python du-an/h5_hoi_dap.py bao-cao.pdf
```

Chỉ chạy được với PDF có chữ. Nhiều báo cáo ở Việt Nam là bản **chụp lại**, phải qua bước nhận dạng chữ (*OCR*) trước. Cách kiểm tra nhanh: mở file, thử bôi đen một dòng. Bôi được là có chữ. Công cụ cũng tự báo những trang gần như không có chữ, và dừng hẳn nếu trang nào cũng vậy.

## 8. Pháp lý ở Việt Nam

Báo cáo của công ty niêm yết là thông tin công khai, tải từ trang của công ty hoặc của sở giao dịch để đọc và phân tích thì được. Làm công cụ này thành dịch vụ khuyên người khác mua mã nào thì là chuyện khác, cần giấy phép ([bài G15](../g-bai-toan/15-nghe.md)).

## 9. Liên hệ với data science

- **Baseline đơn giản trước.** Đếm từ đúng 8 trên 9 câu. Thêm embedding thì phải chứng minh nó hơn được con số này.
- **Câu không có đáp án** cho biết công cụ có biết nói "không" hay không. Bộ chấm nào thiếu loại câu này thì điểm sẽ đẹp giả.
- **Chấm từng khâu.** Tìm sai trang thì LLM giỏi tới đâu cũng vô ích.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Tìm trang trước, trả lời sau, số nào cũng kèm số trang.
    2. Việc tính toán để Python làm, không để LLM làm.
    3. Bộ câu hỏi chấm phải có câu không có đáp án.

**Một câu để góp chuyện:** "Hỏi AI về báo cáo thì hỏi luôn số nằm ở trang mấy, rồi mở trang đó ra xem."

## 11. Tự kiểm tra

**Câu 1.** Trong báo cáo mẫu, tính ROE bằng lợi nhuận sau thuế 180 tỷ và vốn chủ cuối năm 1.320 tỷ. Cần những trang nào?

??? proof "Đáp án"
    Lợi nhuận ở trang 5, vốn chủ ở trang 4. $180:1.320\approx13{,}6\%$. Công cụ phải tìm ra cả hai trang, còn phép chia để Python làm.

**Câu 2.** Báo cáo mẫu có lợi nhuận 180 tỷ nhưng tiền từ kinh doanh chỉ 62,3 tỷ. Trang nào giúp giải thích?

??? proof "Đáp án"
    Trang 3: phải thu tăng từ 255,1 lên 410,3 tỷ. Trang 8 cho biết một khách hàng chiếm 41% số phải thu. Đây là dấu hiệu đã học ở [bài D3](../d-dat-hay-re/03-dong-tien.md).

**Câu 3.** Công cụ đúng 95% trên bộ 20 câu do chính người viết công cụ đặt ra. Tin được tới đâu?

??? proof "Đáp án"
    Không nhiều. 20 câu là ít, và người viết công cụ thường vô thức dùng đúng chữ trong báo cáo. Nhờ người khác đặt câu hỏi, chưa cho họ xem công cụ.

## 12. Bài tập mở rộng

Sửa câu sai thứ nhất bằng một bảng đồng nghĩa.

```python
import sys

sys.path.insert(0, "du-an")
import h5_hoi_dap as h5

trang = h5.read(h5.SAMPLE)
tim = h5.Search(trang)
DONG_NGHIA = {"nợ ngân hàng": "vay ngắn hạn vay dài hạn", "tiền lời": "lợi nhuận sau thuế"}


def noi_lai(cau: str) -> str:
    for cu, moi in DONG_NGHIA.items():
        cau = cau.lower().replace(cu, moi)
    return cau


cau = "Công ty nợ ngân hàng bao nhiêu tiền?"
print("trước:", tim.top(cau, 3))
print("sau:  ", tim.top(noi_lai(cau), 3))
```

---

Hết phần H. Tra cứu nhanh: [công thức](../phu-luc/01-cong-thuc.md), [thuế và phí](../phu-luc/02-thue-phi.md), [sách và nguồn dữ liệu](../phu-luc/03-nguon-hoc.md). Repo này để học, không phải lời khuyên mua bán.
