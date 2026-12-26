# G15. Nghề và lộ trình

!!! abstract "Học xong bài này"
    - Biết các vai trò làm data trong ngành tài chính, mỗi người làm gì trong ngày.
    - Tự chấm được mình đang thiếu gì, và nên bù cái nào trước.
    - Có một kế hoạch sáu tháng tính bằng giờ, không phải bằng lời hứa.

    **Phần G:** bài 15 trong 15. **Thời gian đọc:** khoảng 13 phút. **Cần biết trước:** [bài G1](01-ban-do.md).

## 1. Một câu hay nghe

> "Muốn qua làm quant thì phải học lại giải tích ngẫu nhiên trước đã."

**Quant** là cách gọi tắt của *quantitative analyst*, người làm định lượng trong tài chính.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Trong mười bốn bài vừa rồi của phần G, bao nhiêu bài cần giải tích ngẫu nhiên?
    2. Hai người cùng xin việc chấm điểm tín dụng. Một người có AUC cao hơn 0,01. Người kia giải thích được vì sao cắt ở 11%. Ai có lợi thế?

## 2. Các vai trò

| Vai trò | Một ngày làm gì | Bài gần nhất |
|---|---|---|
| **Data scientist tín dụng** | Xây và theo dõi model chấm điểm, họp với bộ phận rủi ro về ngưỡng duyệt | [G10](10-tin-dung.md) |
| **Phân tích rủi ro** (*risk analyst*) | Đo VaR, chạy stress test, viết báo cáo mỗi sáng | [G8](08-do-rui-ro.md) |
| **Kiểm định model** (*model validation*) | Tìm chỗ sai trong model của người khác, trước khi nó được dùng | [G6](06-backtest.md), [G10](10-tin-dung.md) |
| **Phòng chống gian lận, rửa tiền** | Viết quy tắc, train model, ngồi cùng người điều tra | [G11](11-gian-lan.md) |
| **Data scientist sản phẩm** | Thử nghiệm A/B, giữ khách, đo tác động | [G14](14-san-pham.md) |
| **Quant nghiên cứu** | Tìm và kiểm tra ý tưởng đầu tư, phần lớn là bác bỏ | [G7](07-phan-bo-danh-muc.md), [G9](09-ml-tim-alpha.md) |
| **Kỹ sư dữ liệu tài chính** | Lấy giá, báo cáo, sửa chia tách, ghi đúng thời điểm biết | [G2](02-du-lieu-gia.md), [G3](03-nguon-du-lieu.md) |
| **NLP cho tài liệu tài chính** | Trích số từ báo cáo, hỏi đáp nội bộ, kiểm tra câu trả lời | [G12](12-nlp-llm.md) |

Chỉ có một dòng trong tám dòng này là "đoán cổ phiếu". Bảy dòng còn lại gần với việc bạn đang làm hơn nhiều.

Riêng kiểm định model là nghề ít người biết. Ở Mỹ, các cơ quan quản lý ngân hàng có hẳn hướng dẫn về việc này, bản mới nhất ra tháng 4/2026. Người làm việc này đọc model của người khác và trả lời: dữ liệu có đúng không, giả định có hợp lý không, khi nào thì nó hỏng. Ai thích các bài có chữ "hay sai ở đâu" trong phần G thì hợp nghề này.

## 3. Bốn nhóm kỹ năng

Đáp án cho câu đoán thứ nhất là **không bài nào**. Giải tích ngẫu nhiên cần cho việc định giá quyền chọn và các sản phẩm phái sinh phức tạp. Đó là một nhánh hẹp, và ở Việt Nam còn hẹp hơn.

Bốn nhóm dưới đây mới là thứ dùng mỗi ngày:

| Nhóm | Đủ dùng là | Học ở đâu trong repo |
|---|---|---|
| **Hiểu sản phẩm** | Giải thích được trái phiếu, margin, khoản vay cho người ngoài ngành | A, B, C |
| **Thống kê thực dụng** | Chia tập theo thời gian, kiểm định nhiều lần, hiệu chỉnh xác suất | G4 tới G10 |
| **Kỹ thuật** | SQL, Python, chạy được tự động, có test | H2, H3 |
| **Nói bằng tiền** | Đổi AUC, recall, uplift ra triệu đồng | G1, G10, G14 |

Người từ ngành khác chuyển sang thường mạnh nhóm hai và ba, yếu nhóm một và bốn. Thói quen sai phổ biến là học **thêm** thứ mình đã mạnh, vì học cái đó dễ chịu hơn.

Với câu đoán thứ hai: chênh 0,01 AUC có thể là thật, nhưng thường đáng giá ít hơn việc chọn đúng ngưỡng. Với tập test nhỏ thì nó còn có thể do may. Người giải thích được ngưỡng bằng tiền cho thấy mình hiểu công việc, nên nhiều khả năng được chọn hơn.

## 4. Tự chấm điểm

Cho mỗi câu 0, 1 hoặc 2 điểm: chưa biết, biết lơ mơ, giải thích được cho người khác.

| | Câu hỏi | Nhóm |
|---|---|---|
| 1 | Vì sao lãi suất tăng thì giá trái phiếu giảm? | Sản phẩm |
| 2 | Công ty có lãi mà hết tiền là vì sao? | Sản phẩm |
| 3 | Vì sao không trộn đều khi chia dữ liệu theo thời gian? | Thống kê |
| 4 | Thử 200 chiến lược rồi chọn cái tốt nhất thì sai ở đâu? | Thống kê |
| 5 | Viết được câu SQL lấy giá trị **gần nhất trước** một ngày? | Kỹ thuật |
| 6 | Có một dự án nhỏ người khác tải về chạy được? | Kỹ thuật |
| 7 | Tính được ngưỡng duyệt từ lãi và lỗ? | Tiền |
| 8 | Đổi được "recall tăng 5 điểm" ra tiền? | Tiền |

Nhóm nào thấp điểm nhất thì bắt đầu từ nhóm đó.

## 5. Kế hoạch sáu tháng

*(Ví dụ giả định.)* Mỗi tuần 5 giờ, trong 26 tuần, là **130 giờ**. Chia như sau:

| Việc | Giờ | Kết quả cầm được |
|---|---:|---|
| Đọc bài 0 và phần A tới F, 41 bài | 25 | Nghe hiểu và giải thích lại được |
| Phần G | 15 | Biết mình thích nhóm bài toán nào |
| **Một** dự án làm tới nơi | 60 | Repo công khai, có README, có test, có phần "hạn chế" |
| Nói chuyện với 6 người trong nghề | 10 | Biết việc thật khác mô tả ở chỗ nào |
| Luyện giải thích bằng lời | 10 | Nói về dự án trong ba phút, không dùng thuật ngữ |
| Dự phòng | 10 | Vì tuần nào cũng có chuyện |

Gần một nửa số giờ dành cho **một** dự án. Một dự án làm kỹ, có chỗ thừa nhận hạn chế, nói được nhiều hơn năm notebook chép từ Kaggle. [Phần H](../h-du-an/01-danh-muc-ao.md) có năm đề bài.

Coi chừng một thứ: **kết quả đẹp quá**. Một backtest lãi 300% mà không nói về phí, về số lần đã thử, sẽ bị nghi ngay. Một backtest hòa vốn với phần kiểm tra cẩn thận đáng tin hơn.

## 6. Chứng chỉ

*Tra ngày 26/12/2026. Lệ phí và điều kiện đổi thường xuyên, xem ở trang chính thức trước khi đăng ký.*

| Chứng chỉ | Là gì | Hợp với ai |
|---|---|---|
| **CFA** | Ba kỳ thi về đầu tư và phân tích tài chính. Muốn nhận danh hiệu còn cần 4.000 giờ làm việc liên quan | Phân tích, quản lý quỹ |
| **FRM** | Hai kỳ thi về quản trị rủi ro, và hai năm kinh nghiệm | Rủi ro, kiểm định model |
| **Chứng chỉ hành nghề chứng khoán** của Việt Nam | Ba loại: môi giới, phân tích tài chính, quản lý quỹ. Do Ủy ban Chứng khoán Nhà nước cấp | Người làm nghiệp vụ ở công ty chứng khoán, quản lý quỹ |

Làm data trong công ty chứng khoán không nhất thiết phải có chứng chỉ hành nghề. **Tư vấn, môi giới, phân tích đưa ra cho khách** thì phải có. Các kỳ thi CFA, FRM giúp nói chung ngôn ngữ, nhưng mất vài trăm giờ mỗi cấp. Chưa chắc nghề nào thì làm dự án trước, thi sau.

## 7. Điều nên biết trước khi chuyển

- **Quy định nhiều hơn.** Một model phải qua kiểm định, giải trình, lưu hồ sơ. Từ ý tưởng tới lúc chạy thật có thể mất nhiều tháng.
- **Bị hạn chế giao dịch cá nhân.** Làm ở công ty chứng khoán, quỹ, ngân hàng thì có thể phải khai báo tài khoản, hoặc không được mua bán một số mã.
- **Dữ liệu cũ và lộn xộn.** Hệ thống lõi của ngân hàng có khi già hơn bạn.
- **Phần thưởng là bài toán có tiền ở cuối.** Đo được mình làm lợi hay làm hại bao nhiêu, nhanh hơn nhiều ngành khác.

## 8. Pháp lý ở Việt Nam

Hành nghề môi giới, tư vấn, phân tích, quản lý quỹ chứng khoán cho khách phải làm trong công ty có giấy phép và có chứng chỉ hành nghề. Tự mở kênh bán tín hiệu hay nhận tiền đầu tư hộ không phải là "làm quant tự do", mà là hoạt động trái phép ([bài E4](../e-con-nguoi/04-kenh-trai-phep-va-an-tu.md)). Dự án cá nhân thì dùng dữ liệu công khai, tôn trọng giấy phép của dữ liệu, và ghi rõ đây là bài học, không phải lời khuyên.

## 9. Liên hệ với data science

- **Kiến thức ngành là feature tốt nhất.** Biết quý 4 công bố vào cuối tháng 1 giúp bạn tránh một lỗi mà không model nào tự phát hiện.
- **Chọn việc theo nhãn.** Bài toán có nhãn nhanh và rõ, như gian lận thẻ, thì học được nhanh. Bài toán có nhãn chậm và nhiễu, như chọn cổ phiếu, thì vài năm vẫn chưa biết mình giỏi hay may.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Phần lớn việc data trong tài chính là tín dụng, rủi ro, gian lận, khách hàng. Đoán cổ phiếu chỉ là một góc.
    2. Bù nhóm mình yếu nhất trước, thường là hiểu sản phẩm và nói bằng tiền.
    3. Một dự án làm tới nơi, có phần hạn chế, hơn năm dự án dở dang.

**Một câu để góp chuyện:** "Tám vai trò làm data trong ngành này thì chắc chỉ một là đi đoán cổ phiếu."

## 11. Tự kiểm tra

**Câu 1.** Bạn có 4 giờ mỗi tuần trong 20 tuần. Dành 45% cho một dự án thì được bao nhiêu giờ?

??? proof "Đáp án"
    $4\times20=80$ giờ, 45% là 36 giờ. Đủ cho một dự án nhỏ, nên chọn đề bài hẹp.

**Câu 2.** Một dự án "dự đoán VN-Index bằng LSTM, $R^2=0{,}99$" có gì sai? Dùng lại điều gì ở G4?

??? proof "Đáp án"
    Đoán giá ngày mai bằng giá hôm nay cũng được $R^2$ khoảng 0,99. Phải so với baseline đó, và đo trên mức thay đổi thay vì mức giá.

**Câu 3.** Bạn thích tìm lỗi trong model của người khác hơn là xây model mới. Vai trò nào hợp?

??? proof "Đáp án"
    Kiểm định model. Cũng hợp với quản trị rủi ro.

## 12. Phần thêm cho ai muốn chạy code

Điền điểm của mình vào rồi chạy.

```python
diem = {  # 0: chưa biết, 1: lơ mơ, 2: giải thích được
    "sản phẩm": [1, 1],
    "thống kê": [2, 1],
    "kỹ thuật": [2, 0],
    "tiền": [0, 0],
}
gio = 60  # số giờ học còn lại sau khi trừ dự án và dự phòng
thieu = {nhom: 4 - sum(d) for nhom, d in diem.items()}
tong = sum(thieu.values()) or 1
for nhom, t in sorted(thieu.items(), key=lambda kv: -kv[1]):
    print(f"{nhom:10} có {sum(diem[nhom])}/4 điểm, dành {gio * t / tong:.0f} giờ")
```

---

Hết phần G. Tiếp theo: [Bài H1. Danh mục giả lập](../h-du-an/01-danh-muc-ao.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
