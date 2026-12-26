# G12. Đọc tin tức và báo cáo bằng NLP, LLM

!!! abstract "Học xong bài này"
    - Hiểu vì sao từ điển cảm xúc thông thường đọc sai tin tài chính.
    - Biết vì sao backtest một chiến lược dùng LLM dễ đẹp giả, và cách kiểm tra.
    - Biết hỏi đáp trên báo cáo tài chính hỏng ở những chỗ nào.

    **Phần G:** bài 12 trong 15. **Thời gian đọc:** khoảng 16 phút. **Cần biết trước:** [bài F2](../f-theo-kip/02-doc-ban-tin.md) và [bài G6](06-backtest.md).

## 1. Một câu hay nghe

> "Cho ChatGPT đọc tin rồi mua bán theo, backtest lãi 700% trong hơn hai năm."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. "Nợ xấu của ngân hàng giảm mạnh." Một bộ đếm từ tốt và từ xấu sẽ chấm câu này vui hay buồn?
    2. Bạn hỏi một LLM ra đời năm 2026: "Đọc tin ngày 3/2/2020 này, giá sẽ lên hay xuống?" Nó trả lời đúng. Nó đang **đoán** hay đang **nhớ**?

## 2. Đếm từ

Cách xưa nhất: có một danh sách từ tốt, một danh sách từ xấu, rồi trừ nhau. Thử trên bốn câu:

| Câu *(ví dụ giả định)* | Từ đếm được | Điểm | Đúng ra |
|---|---|---:|---|
| Nợ xấu của ngân hàng **giảm mạnh** | xấu: nợ, xấu, giảm | $-3$ | Tin tốt |
| Công ty **hết lỗ** sau ba năm | xấu: lỗ | $-1$ | Tin tốt |
| Lãi tăng 5%, **thấp hơn dự báo 20%** | tốt: lãi, tăng. Xấu: thấp | $+1$ | Thường là tin xấu |
| Hội đồng quản trị họp thường niên | không có | $0$ | Không có gì |

Ba trên bốn câu bị chấm sai. Đáp án cho câu đoán thứ nhất là: chấm **buồn**, trong khi đây là tin vui.

Chuyện này đã được đo với tiếng Anh. Loughran và McDonald (2011) lấy một từ điển cảm xúc nổi tiếng áp vào báo cáo thường niên của công ty Mỹ. Gần **ba phần tư** số lần từ điển báo "từ xấu" là những từ không hề xấu trong tài chính, ví dụ *tax* (thuế), *cost* (chi phí), *liability* (nợ phải trả). Hai người phải lập một danh sách riêng cho tài chính.

Hai điều rút ra: từ điển phải làm **riêng cho lĩnh vực**, và tin tốt xấu là so với **kỳ vọng**, thứ không nằm trong câu chữ.

## 3. Ưu điểm và giới hạn của LLM

LLM đọc được phủ định và ngữ cảnh, nên thường xử lý được những câu như trên. Lopez-Lira và Tang cho LLM chấm hơn 159 nghìn tiêu đề tin của khoảng 4.100 công ty Mỹ, từ 10/2021 tới 5/2024, là thời gian **sau** khi model học xong. Mua nhóm tin tốt, bán khống nhóm tin xấu, thì tổng cộng lãi khoảng 700% trước phí. *(Đó là khi chia tiền **đều** cho các mã, kể cả công ty rất nhỏ. Chia theo vốn hóa thì kết quả yếu hơn hẳn, và âm ngay khi tính phí 0,05%.)*

Đó đúng là con số ở câu mở đầu. Nhưng đọc tiếp cùng bài nghiên cứu đó:

| Phí cho một lượt mua và bán | Tổng lãi |
|---|---|
| 0% | khoảng 700% |
| 0,05% | trên 300% |
| 0,10% | trên 100% |
| **0,20%** | **lỗ** |

Ở Việt Nam, một lượt mua và bán mất khoảng 0,4%. Chưa kể nhà đầu tư cá nhân không bán khống được.

Và phần lãi teo rất nhanh trong lúc LLM ngày càng phổ biến. Tác giả coi hai chuyện có liên quan, nhưng không loại trừ lý do khác. Sharpe trước phí:

| 2021, quý 4 | 2022 | 2023 | 5 tháng đầu 2024 |
|---:|---:|---:|---:|
| 6,5 | 3,7 | 2,3 | 1,2 |

## 4. Model đã biết đáp án

Câu đoán thứ hai chạm vào cái bẫy lớn nhất của phần này.

LLM học từ dữ liệu tới một ngày nào đó, gọi là **ngày cắt** (*knowledge cutoff*). Hỏi nó về tháng 2/2020 thì trong đầu nó đã có cả COVID, cả cú sập tháng 3, và cả đợt hồi phục. Nó có thể trả lời đúng mà không đọc bản tin. Bạn **không phân biệt được** nó đoán hay nhớ.

*(Ví dụ giả định.)* Chia kết quả theo ngày cắt thì mới thấy:

| Tin ra vào lúc | Số câu | Đoán đúng |
|---|---:|---:|
| Trước ngày cắt | 1.000 | 68% |
| Sau ngày cắt | 200 | 51% |

Gộp lại được 65%, nghe rất tốt. Tách ra thì ở phần chưa từng thấy, nó ngang tung đồng xu.

Dặn "hãy coi như đang ở năm 2020" có được không? Nghiên cứu của Lopez-Lira, Tang và Zhu (2025) trả lời **không**: LLM vẫn nhớ chính xác các con số kinh tế trước ngày cắt, dù được dặn hay dù đã che tên công ty, vì nó tự suy ra được từ vài chi tiết.

Có thêm một tác dụng phụ ngược chiều. Glasserman và Lin (2023) thấy trong giai đoạn model đã học qua, **xóa tên công ty** khỏi tiêu đề thì kết quả lại tốt hơn, nhất là với công ty lớn. Biết tên một công ty nổi tiếng khiến model bị phân tâm bởi những gì nó đã nghĩ sẵn về công ty đó, thay vì đọc bản tin.

**Cách làm đàng hoàng:**

1. Chỉ tin kết quả ở phần dữ liệu **sau** ngày cắt.
2. Ghi lại phiên bản model và ngày chạy. Nhà cung cấp đổi model thì kết quả đổi.
3. Lưu dự đoán **ngay lúc tin ra**, có dấu thời gian, rồi vài tháng sau mới chấm.

## 5. Hỏi đáp trên báo cáo tài chính

Đây là bài toán có ích hơn cho đa số công ty: "Nợ vay của Vinamilk cuối 2025 là bao nhiêu, ở trang nào?"

Báo cáo dài cả trăm trang nên người ta dùng **RAG** (*retrieval-augmented generation*): tìm vài đoạn liên quan trước, rồi mới đưa cho LLM đọc và trả lời. Nghe đơn giản, mà FinanceBench (2023) thử 150 câu hỏi thật thì GPT-4 Turbo kèm một hệ thống tìm kiếm **sai hoặc không trả lời được 81%**, khi mọi báo cáo nằm chung một kho. Mỗi báo cáo một kho thì đúng được 50%. Biết trước đúng báo cáo và đưa **cả bản** vào thì đúng 79%. Phần khó nhất là tìm đúng chỗ. *(Đó là kết quả năm 2023. Model mới khá hơn, nhưng những chỗ hỏng dưới đây vẫn còn.)*

| Hỏng ở đâu | Ví dụ |
|---|---|
| **Tìm nhầm đoạn** | Lấy số của công ty mẹ thay vì số hợp nhất |
| **Nhầm cột** | Bảng có hai cột "số cuối năm" và "số đầu năm" |
| **Nhầm đơn vị** | Báo cáo ghi "đồng", trả lời "tỷ" |
| **Tự tính sai** | Cộng ba dòng ra số khác |
| **Trả lời cho có** | Trong báo cáo không có, vẫn đưa ra một con số nghe hợp lý |

Ba hàng rào rẻ tiền mà hiệu quả:

- **Bắt kèm số trang**, và cho người dùng bấm tới đúng trang đó.
- **Để code làm phép tính**, LLM chỉ chọn số nào cộng với số nào.
- **Có câu "không tìm thấy trong tài liệu"** là một câu trả lời đúng, và được chấm điểm như vậy.

[Bài H5](../h-du-an/05-hoi-dap-bao-cao.md) làm thử một hệ thống nhỏ như thế.

## 6. Tiếng Việt

Dữ liệu tiếng Việt cho tài chính còn ít. Có model ngôn ngữ như PhoBERT, có vài bộ dữ liệu cộng đồng gán nhãn cảm xúc tin tài chính, phần lớn nhãn do máy gán lại từ một phần nhỏ người gán. Repo này chưa tìm thấy bộ câu hỏi chuẩn nào cho báo cáo tài chính tiếng Việt.

Vài chỗ khó riêng: "lãi" vừa là lợi nhuận vừa là lãi suất. "Giảm lỗ" là tốt, "giảm lãi" là xấu, còn "giảm lãi suất" thì tùy bạn đang gửi hay đang vay. Nhóm chat thì viết "múa bên trăng", "xa bờ" ([bài F1](../f-theo-kip/01-tu-dien.md)). Nếu công ty bạn cần một việc cụ thể, vài trăm câu tự gán nhãn cẩn thận thường giúp nhiều hơn đổi sang model lớn hơn.

## 7. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| **Ai cần?** | Bộ phận phân tích, chăm sóc khách, tuân thủ, và quỹ đầu tư |
| **Dữ liệu gì?** | Tin tức **có giờ đăng chính xác**, báo cáo tài chính, biên bản họp |
| **Nhãn là gì?** | Người đọc gán cảm xúc, hoặc giá sau khi tin ra, hoặc câu trả lời kèm số trang |
| **Đo bằng gì?** | Tỷ lệ đúng ở phần sau ngày cắt, tỷ lệ câu trả lời có dẫn đúng trang |
| **Hay sai ở đâu?** | Model đã nhớ kết quả, giờ đăng tin bị sai, quên phí, bỏ qua câu "không có trong tài liệu" |

## 8. Pháp lý ở Việt Nam

- **Bản quyền:** bài báo có bản quyền. Lấy về để tự phân tích khác với đăng lại hay đem bán bộ dữ liệu. Đọc điều khoản của trang trước khi thu thập.
- **Dữ liệu khách hàng:** đừng dán hồ sơ khách vào một chatbot công cộng. Đó là chuyển dữ liệu cá nhân cho bên khác.
- **Chatbot trả lời "nên mua mã nào"** cho khách hàng thì đã sang hoạt động tư vấn đầu tư, cần giấy phép. Nhiều sản phẩm chọn cách chỉ trả lời dữ kiện kèm nguồn.
- **Tin sai do máy viết** thì người đăng vẫn là người chịu trách nhiệm.

## 9. Liên hệ với data science

- **Ngày cắt là một dạng look-ahead bias nằm trong trọng số.** Chia train và test đúng tới đâu cũng không cứu được, vì model đã thấy test từ trước khi bạn bắt đầu.
- **Giờ đăng tin quyết định kết quả.** Tin ra lúc 14 giờ 50, phiên đóng cửa lúc 14 giờ 45. Ghép tin đó vào phiên cùng ngày là nhìn trước.
- **Chấm hệ thống RAG thành hai phần:** tìm đúng đoạn chưa, và trả lời đúng từ đoạn đó chưa. Gộp lại một con số thì không biết sửa chỗ nào.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Tin tốt xấu là so với kỳ vọng. Đếm từ thì đọc "nợ xấu giảm" thành tin buồn.
    2. LLM có thể nhớ quá khứ. Chỉ tin kết quả trên dữ liệu sau ngày cắt của model.
    3. Hỏi đáp trên báo cáo thì bắt kèm số trang, để code tính, và cho phép nói "không tìm thấy".

**Một câu để góp chuyện:** "Backtest bằng ChatGPT trên tin năm 2020 thì đẹp là phải, nó đọc báo năm 2021 rồi mà."

## 11. Tự kiểm tra

**Câu 1.** Model có ngày cắt là 6/2025. Bạn có tin từ 1/2023 tới 12/2026. Được dùng phần nào để chấm?

??? proof "Đáp án"
    Từ 7/2025 trở đi, và nên chừa thêm vài tháng, vì ngày cắt công bố thường không chính xác tuyệt đối.

**Câu 2.** Hệ thống trả lời đúng con số nhưng ghi sai trang. Có tính là đúng không?

??? proof "Đáp án"
    Nên tính riêng. Với người dùng, sai trang nghĩa là không kiểm tra lại được, và cũng là dấu hiệu câu trả lời có thể tới từ trí nhớ chứ không từ tài liệu.

**Câu 3.** Chiến lược lãi 0,15% mỗi lượt trước phí. Mang về Việt Nam thì sao?

??? proof "Đáp án"
    Mỗi lượt mua bán mất khoảng 0,4%, nên lỗ khoảng 0,25% một lượt, chưa kể giá bị đẩy khi đặt lệnh.

## 12. Phần thêm cho ai muốn chạy code

Bộ đếm từ ở mục 2, cộng thêm một quy tắc nhỏ cho từ đảo nghĩa.

```python
tot = ["lãi", "tăng", "vượt", "phục hồi"]
xau = ["nợ", "xấu", "lỗ", "giảm", "thấp", "rủi ro"]
dao = ["hết", "giảm", "không còn", "bớt"]  # đứng cạnh từ xấu thì thành tin tốt

cau = {
    "Nợ xấu của ngân hàng giảm mạnh": 1,
    "Công ty hết lỗ sau ba năm": 1,
    "Lãi tăng 5%, thấp hơn dự báo 20%": -1,
    "Hội đồng quản trị họp thường niên": 0,
    "Rủi ro tỷ giá giảm bớt": 1,
}


def dem(c):
    return sum(t in c for t in tot) - sum(x in c for x in xau)


def dem_co_dao(c):
    xau_that = [x for x in xau if x in c and x != "giảm"]
    if xau_that and any(d in c for d in dao):
        return 1
    return dem(c)


for c, dung in cau.items():
    thuong = c.lower()
    print(f"đúng {dung:+d}  đếm từ {dem(thuong):+d}  có đảo {dem_co_dao(thuong):+d}  {c}")
```

Quy tắc đảo sửa được mấy câu? Thử viết một câu làm nó sai.

---

Tiếp theo: [Bài G13. Khớp lệnh và tạo lập thị trường](13-khop-lenh.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
