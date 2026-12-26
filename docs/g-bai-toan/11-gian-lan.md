# G11. Gian lận, rửa tiền và thao túng giá

!!! abstract "Học xong bài này"
    - Hiểu vì sao model rất giỏi vẫn báo nhầm hơn chín lần trên mười.
    - Thấy model tụt điểm thế nào khi kẻ gian đổi cách làm.
    - Biết ba bài toán khác nhau hay bị gộp làm một: gian lận thẻ, rửa tiền, thao túng giá.

    **Phần G:** bài 11 trong 15. **Thời gian đọc:** khoảng 17 phút. **Cần biết trước:** [bài G10](10-tin-dung.md) và [bài E4](../e-con-nguoi/04-kenh-trai-phep-va-an-tu.md).

*Nhắc lại: ở G10, khách vay không cố đánh lừa model. Ở bài này thì có người đang làm đúng việc đó, mỗi ngày.*

## 1. Một câu hay nghe

> "Tự nhiên thẻ bị khóa lúc đang tính tiền, em có làm gì đâu."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Trong 100.000 giao dịch có 100 giao dịch gian lận. Model bắt được 90% số đó, và chỉ báo nhầm 1% giao dịch bình thường. Khi model báo động, khả năng đúng là gian lận bao nhiêu?
    2. Kẻ gian biết giao dịch từ 500 triệu thì bị báo cáo. Họ sẽ làm gì?

## 2. Báo động nhầm

Đếm từng nhóm:

| | Số giao dịch | Model báo động |
|---|---:|---:|
| Gian lận | 100 | 90 |
| Bình thường | 99.900 | 999 |
| **Cộng** | 100.000 | **1.089** |

Trong 1.089 lần báo động chỉ có 90 lần đúng: $90:1.089\approx8\%$. **Hơn chín lần trên mười là báo nhầm**, dù model bắt được 90% gian lận. Người trong câu mở đầu nằm trong nhóm 999.

Đó là đáp án cho câu đoán thứ nhất. Khi thứ cần tìm quá hiếm, chỉ một tỷ lệ báo nhầm rất nhỏ cũng tạo ra cả đống báo động sai.

Vì vậy với bài toán này, AUC thường trông đẹp mà nói rất ít về số báo động nhầm. Người ta nhìn hai con số:

- **Precision:** báo động thì đúng bao nhiêu phần trăm. Ở trên là 8%.
- **Recall:** bắt được bao nhiêu phần trăm gian lận. Ở trên là 90%.

Và một con số thứ ba do công ty quyết định: **mỗi ngày có bao nhiêu người ngồi kiểm tra**. Đủ người xem 200 giao dịch thì câu hỏi trở thành: trong 200 giao dịch đáng nghi nhất, có bao nhiêu là thật? Trong nghề gọi là *precision at k*.

## 3. Kẻ gian đổi cách làm

*(Dữ liệu trong mục này do máy giả lập, để thấy hiện tượng.)* Mỗi tháng có 20.000 giao dịch, 100 là gian lận, và đội kiểm tra xem được 200 giao dịch. Ban đầu kẻ gian chuyển số tiền lớn, lúc nửa đêm. Từ tháng thứ tư, họ chuyển sang nhiều khoản nhỏ, giữa ban ngày.

![Model train một lần rơi từ 76% xuống 45% khi kẻ gian đổi cách, model train lại mỗi tháng thì gượng dậy sau khoảng năm tháng](../assets/g11-doi-cach.svg)

- Model **train một lần** đang bắt được khoảng 76%, tụt xuống 45% và nằm luôn ở đó.
- Model **train lại mỗi tháng** cũng tụt, vì nhãn về trễ hai tháng: khách phải phát hiện, khiếu nại, rồi mới có người xác nhận. Phải khoảng năm tháng sau nó mới bắt được khoảng 70%.

Trong khoảng trống đó, thứ cứu công ty thường không phải là model. Đó là một nhân viên thấy lạ, viết một quy tắc tạm, và chạy ngay chiều hôm đó. Vì vậy hệ thống thật luôn có cả hai: **quy tắc** để phản ứng nhanh, **model** để bắt những thứ khó viết thành quy tắc.

## 4. Rửa tiền

Gian lận thẻ có người bị mất tiền kêu lên. Rửa tiền thì **không ai kêu**. Tiền phạm pháp đi qua nhiều tài khoản để trông như tiền sạch, nên gần như không có nhãn.

*(Ví dụ giả định.)* Bốn tài khoản trong một ngày:

| Tài khoản | Nhận từ | Tổng nhận | Chuyển đi sau | Còn lại |
|---|---|---:|---|---:|
| A | công ty trả lương | 25 triệu | cả tháng, nhiều nơi | 9 triệu |
| B | 42 người lạ | 310 triệu | **6 phút**, tới một người | 0 |
| C | 38 khách mua hàng | 95 triệu | hai ngày, tới nhà cung cấp | 20 triệu |
| D | 1 người | 40 triệu | 5 ngày | 3 triệu |

B đáng nghi nhất: nhiều người lạ gửi vào, tiền ra gần như ngay lập tức, không giữ lại gì. C cũng có nhiều người gửi vào, nhưng tiền ở lại lâu hơn và có người bán hàng ở đầu kia. Mỗi cột một mình thì chưa đủ, ghép lại thì thấy.

Điểm quan trọng: dấu hiệu nằm ở **đường đi giữa các tài khoản**, không nằm ở từng giao dịch. Vì vậy đây là bài toán trên **đồ thị**. Mỗi tài khoản là một điểm, mỗi lần chuyển tiền là một mũi tên.

**Chia nhỏ để né mức báo cáo.** Theo quy định ở Việt Nam, chuyển tiền trong nước từ **500 triệu đồng** trở lên thì ngân hàng phải báo cáo. Kẻ gian sẽ chuyển ba lần 499 triệu. Đó là đáp án cho câu đoán thứ hai. Nhưng chính việc đó tạo ra dấu vết mới: rất nhiều khoản nằm sát dưới 500 triệu. Vẽ biểu đồ số tiền sẽ thấy một cái gai. Luật Phòng, chống rửa tiền cũng coi việc làm nhiều giao dịch nằm sát mức phải báo cáo là một dấu hiệu đáng ngờ. Mà giao dịch **đáng ngờ thì phải báo cáo dù chỉ vài triệu**, nên chia nhỏ không tránh được gì.

## 5. Thao túng giá

Tháng 10/2026, Ủy ban Chứng khoán Nhà nước xử phạt ba người đã dùng **61 tài khoản**, phần nhiều là mượn của người khác, để mua bán liên tục một mã cổ phiếu trong tám tháng. Mỗi người bị phạt 1,5 tỷ đồng và cấm giao dịch hai năm. Mười bảy người cho mượn tài khoản cũng bị cấm giao dịch. Theo kết quả tính toán của Ủy ban, vụ này không cho thấy khoản thu trái pháp luật nào.

Vì sao người thao túng cần nhiều tài khoản? *(Dưới đây là một nhóm tưởng tượng, không phải vụ vừa kể.)* Nhóm đó có tài khoản M và N. M bán 100.000 cổ phiếu, N mua đúng 100.000 cổ phiếu đó. Làm lại mười lần. Bảng giá ghi khối lượng **một triệu** cổ phiếu, trông rất sôi động. Còn cả nhóm thì vẫn giữ đúng số cổ phiếu như trước. Người ngoài thấy "tiền vào", nhảy vào mua, giá lên, và nhóm bán ra.

Người làm giám sát tìm những thứ như:

| Dấu hiệu | Cách tính |
|---|---|
| Hai tài khoản hay khớp với nhau | Tỷ lệ khối lượng mua của N đến từ M, so với khi ghép ngẫu nhiên |
| Nhiều tài khoản đặt lệnh cùng lúc, cùng máy | Trùng giờ, trùng thiết bị, trùng địa chỉ mạng |
| Lệnh lớn đặt rồi hủy ngay | Tỷ lệ hủy, và giá đi đâu trong vài giây sau đó |
| Đẩy giá đúng phút cuối phiên | Phần thay đổi giá trong phiên đóng cửa, so với cả ngày |

Từng dấu hiệu đều có lời giải thích vô tội. Quỹ lớn cũng chia lệnh ra nhiều lần. Vì vậy model chỉ chọn ra **ai cần được xem kỹ**, còn kết luận là việc của người có thẩm quyền.

## 6. Dữ liệu trên blockchain

Blockchain là một sổ cái ai cũng đọc được ([bài B10](../b-cac-kenh/10-bitcoin.md)), nên đây là đồ thị tiền hiếm hoi mà người ngoài ngành có thể tải về để học. Bộ dữ liệu **Elliptic** có hơn 203 nghìn giao dịch bitcoin và 234 nghìn mũi tên nối chúng.

Nhìn nhãn thì thấy ngay chỗ khó: chỉ **2%** được gán là phạm pháp, 21% là hợp pháp, còn lại **77% không biết**. Đa số dữ liệu trong ngành này là như vậy.

*(Bộ này chỉ cho dùng phi thương mại và không được đăng lại bản đã sửa. Repo này không chép lại dữ liệu đó.)*

## 7. Năm câu hỏi cho bài toán này

| Câu hỏi | Gian lận thẻ | Rửa tiền | Thao túng giá |
|---|---|---|---|
| **Ai cần?** | Ngân hàng, ví điện tử | Bộ phận phòng chống rửa tiền | Sở giao dịch, cơ quan quản lý, công ty chứng khoán |
| **Dữ liệu gì?** | Giao dịch, thiết bị, vị trí | Đồ thị chuyển tiền, hồ sơ khách | Từng lệnh đặt, hủy, khớp |
| **Nhãn là gì?** | Khách khiếu nại đã xác nhận | Rất ít, tới trễ, từ kết luận điều tra | Quyết định xử phạt, chỉ vài vụ mỗi năm |
| **Đo bằng gì?** | Tiền cứu được, precision ở mức kiểm tra được | Tỷ lệ báo cáo có ích | Số vụ đáng xem trên số cảnh báo |
| **Hay sai ở đâu?** | Khoe accuracy 99,9% | Coi "chưa bị phát hiện" là "sạch" | Kết luận có tội từ một con số |

## 8. Pháp lý ở Việt Nam

*Tra ngày 26/12/2026.*

- Nộp, rút **tiền mặt** cộng lại từ 400 triệu đồng trong một ngày thì ngân hàng phải báo cáo là giao dịch giá trị lớn. Chuyển khoản trong nước từ 500 triệu, ra vào Việt Nam từ 1.000 USD thì báo cáo chuyển tiền điện tử. Giao dịch đáng ngờ thì báo cáo ở mọi mức tiền. Bị báo cáo **không** có nghĩa là bạn làm gì sai. Mua xe trả 600 triệu cũng nằm trong danh sách.
- Cho thuê, cho mượn tài khoản có thể bị phạt nặng và kéo mình vào vụ án, xem [bài E4](../e-con-nguoi/04-kenh-trai-phep-va-an-tu.md).
- Dữ liệu giao dịch là dữ liệu cá nhân. Làm bài tập thì dùng dữ liệu công khai hoặc tự giả lập. Đừng đem dữ liệu khách hàng của công ty ra ngoài, kể cả đã xóa tên.

## 9. Liên hệ với data science

- **Nhãn 0 không có nghĩa là sạch.** Nó nghĩa là chưa ai phát hiện. Đây là bài toán *positive and unlabeled*, và precision đo được thường **thấp hơn** sự thật.
- **Chia tập theo thời gian là bắt buộc**, vì đối thủ thay đổi theo thời gian. Trộn đều sẽ cho model thấy trước cách làm mới.
- **Theo dõi khi không có nhãn.** Nhãn về trễ hai tháng, nên phải xem phân phối điểm số và số lần báo động mỗi ngày. Hôm nay báo động ít đi một nửa cũng đáng lo như nhiều lên gấp đôi.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Thứ cần tìm quá hiếm thì phần lớn báo động là nhầm. Nhìn precision và số người kiểm tra được, đừng nhìn accuracy.
    2. Kẻ gian đọc được quy tắc và đổi cách. Cần cả quy tắc nhanh lẫn model train lại.
    3. Rửa tiền và thao túng giá là bài toán về quan hệ giữa các tài khoản, và gần như không có nhãn.

**Một câu để góp chuyện:** "Thẻ bị khóa oan là vì gian lận hiếm quá. Chỉ cần báo nhầm 1% giao dịch bình thường là mười lần báo đã nhầm chín."

## 11. Tự kiểm tra

**Câu 1.** 10.000 giao dịch, 50 gian lận. Model bắt được 40, báo nhầm 160. Precision và recall là bao nhiêu? Accuracy?

??? proof "Đáp án"
    Precision $40:200=20\%$. Recall $40:50=80\%$. Đoán sai $10+160=170$, nên accuracy là 98,3%. Trong khi nói "không có gian lận nào" thì accuracy đã là 99,5%.

**Câu 2.** Sau khi có quy định báo cáo từ 500 triệu, một ngân hàng thấy số giao dịch từ 480 tới 499 triệu tăng gấp năm. Có kết luận tất cả là rửa tiền được không?

??? proof "Đáp án"
    Không. Có người né vì ngại giấy tờ, có người chỉ tình cờ. Nhưng nhóm đó đáng được ưu tiên xem, nhất là khi cùng một người chuyển nhiều lần liên tiếp tới cùng một nơi.

**Câu 3.** Model chống gian lận mới giảm báo động từ 1.000 xuống 200 mỗi ngày. Sếp rất mừng. Bạn hỏi thêm điều gì?

??? proof "Đáp án"
    Recall có giảm không, tức bỏ lọt thêm bao nhiêu, tính ra tiền là mấy. Giảm báo động thì dễ: chỉ cần không báo gì cả.

## 12. Phần thêm cho ai muốn chạy code

```python
def bao_dong(so_giao_dich, gian_lan, bat_duoc, bao_nham):
    dung = gian_lan * bat_duoc
    sai = (so_giao_dich - gian_lan) * bao_nham
    return dung / (dung + sai), dung + sai


for bao_nham in (0.01, 0.001, 0.0001):
    dung, tong = bao_dong(100_000, 100, 0.9, bao_nham)
    print(f"báo nhầm {bao_nham:.2%}: {tong:,.0f} báo động, đúng {dung:.0%}")

# Đồ thị chuyển tiền nhỏ xíu: ai nhận từ nhiều người rồi chuyển đi hết?
chuyen = [("k1", "B", 40), ("k2", "B", 35), ("k3", "B", 50), ("k4", "B", 45), ("B", "M", 170)]
chuyen += [("cty", "A", 25), ("A", "chợ", 9), ("A", "điện", 2)]
for tk in ("A", "B"):
    vao = [(tu, tien) for tu, toi, tien in chuyen if toi == tk]
    ra = [(toi, tien) for tu, toi, tien in chuyen if tu == tk]
    tong_vao, tong_ra = sum(t for _, t in vao), sum(t for _, t in ra)
    print(f"{tk}: nhận từ {len(vao)} người, chuyển đi {tong_ra / tong_vao:.0%} số tiền")
```

---

Tiếp theo: [Bài G12. Đọc tin tức và báo cáo bằng NLP, LLM](12-nlp-llm.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
