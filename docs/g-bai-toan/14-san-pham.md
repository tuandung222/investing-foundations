# G14. Dữ liệu trong app chứng khoán, ngân hàng

!!! abstract "Học xong bài này"
    - Phân biệt "đoán ai sắp rời đi" với "gọi cho ai thì có ích".
    - Hiểu uplift, và vì sao phải có thử nghiệm ngẫu nhiên mới đo được.
    - Thấy vì sao tối ưu số lần giao dịch có thể làm hại chính khách hàng.

    **Phần G:** bài 14 trong 15. **Thời gian đọc:** khoảng 14 phút. **Cần biết trước:** [bài E1](../e-con-nguoi/01-tam-ly.md) và [bài G10](10-tin-dung.md).

*Nhắc lại: các bài trước nói về giá và rủi ro. Phần lớn người làm data trong ngành này lại làm việc với **khách hàng**, và nhóm việc này ngân hàng hay app nào cũng cần.*

## 1. Một câu hay nghe

> "Model churn AUC 0,9 rồi, mà chăm sóc khách gọi hết danh sách vẫn không giữ được ai."

Churn là chuyện khách rời đi. *(AUC ở [bài G10](10-tin-dung.md).)*

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Có 4.000 cuộc gọi để giữ khách. Nên gọi cho người **dễ rời đi nhất**, đúng không?
    2. App thêm điểm thưởng cho mỗi lần giao dịch, số lần giao dịch tăng 39%. Khách được lợi hay bị hại?

## 2. Bốn loại khách

*(Ví dụ giả định.)* 1.000 khách, giả sử ta biết trước mỗi người sẽ làm gì khi có và khi không có cuộc gọi:

| Loại | Số khách | Không gọi | Có gọi |
|---|---:|---|---|
| Trung thành | 600 | Ở lại | Ở lại |
| Đã quyết đi | 200 | Rời | Rời |
| **Lưng chừng** | 100 | Rời | **Ở lại** |
| **Đừng đánh thức** | 100 | Ở lại | **Rời** |

Loại cuối có thật: người đã quên mình còn một dịch vụ trả phí, nhận cuộc gọi thì nhớ ra và hủy.

Gọi hết 1.000 người: giữ thêm 100, mất thêm 100. **Bằng không**, và tốn 1.000 cuộc gọi.

Model churn tìm người sẽ rời khi không gọi: 200 người "đã quyết đi" và 100 người "lưng chừng". Nó đoán rất đúng, AUC rất cao. Nhưng hai phần ba danh sách là người gọi cũng vô ích.

Thứ ta cần là loại lưng chừng. Phần thay đổi **do** cuộc gọi gây ra có tên là **uplift**:

$$
\text{uplift}=P(\text{ở lại}\mid\text{có gọi})-P(\text{ở lại}\mid\text{không gọi}).
$$

## 3. Đo uplift

Không ai vừa được gọi vừa không được gọi, nên không nhìn thấy uplift của một người. Chỉ đo được theo **nhóm**, bằng thử nghiệm ngẫu nhiên:

| Nhóm khách | Có gọi, ở lại | Không gọi, ở lại | Uplift |
|---|---:|---:|---:|
| Mới nghỉ dùng 2 tuần | 74% | 52% | $+22$ điểm |
| Nghỉ dùng 3 tháng | 11% | 10% | $+1$ điểm |
| Dùng lâu năm, vẫn đều | 88% | 93% | $-5$ điểm |

*(Con số giả định.)* Nhóm giữa **dễ rời nhất**, và là nhóm gọi vô ích nhất.

Cách đơn giản để làm bằng model: train một model trên những người có gọi, một model trên những người không gọi, rồi lấy hiệu hai xác suất. Gutierrez và Gérardy (2017) tổng hợp cách này và các cách khác.

**Bắt buộc phải gọi ngẫu nhiên trước.** Nếu từ trước tới giờ nhân viên chỉ gọi cho người dễ giữ, thì người được gọi ở lại nhiều hơn là do cách chọn, không phải do cuộc gọi.

## 4. Thử trên dữ liệu giả lập

Tạo ra 40.000 khách, trong đó gọi có ích với người lưng chừng, vô ích với người đã bỏ hẳn, và làm giảm 15 điểm phần trăm khả năng ở lại của 30% khách có tài khoản lâu năm nhất. Cho thử nghiệm ngẫu nhiên trên một nửa, train model, rồi dùng 4.000 cuộc gọi cho 40.000 khách mới:

| Gọi cho | Giữ thêm được |
|---|---:|
| 4.000 người ngẫu nhiên | khoảng 260 |
| 4.000 người **dễ rời nhất** | khoảng $-150$ |
| 4.000 người có **uplift cao nhất** | khoảng $\mathbf{1.250}$ |
| Cả 40.000 người | khoảng 2.660, tốn gấp 10 lần |

Gọi cho người dễ rời nhất còn **tệ hơn gọi bừa**. Đáp án cho câu đoán thứ nhất là: không nên. Ra số **âm** vì trong nhóm dễ rời nhất, cuộc gọi gần như không giữ được ai, mà vẫn làm mất bớt khách lâu năm. *(Con số cụ thể tùy vào cách tạo dữ liệu. Ý chính là hai danh sách khác hẳn nhau.)*

## 5. Tối ưu nhầm thứ

Một app chứng khoán thu phí mỗi lần khách mua bán. Đội sản phẩm được giao chỉ số "số lần giao dịch trên mỗi khách". Mọi thay đổi làm con số đó tăng đều được coi là thắng.

Nhìn từ phía khách *(ví dụ giả định)*: danh mục 100 triệu, mỗi tháng mua bán hết một lượt, mỗi lượt mất 0,4%. Một năm mất $12\times0{,}4=4{,}8$ triệu. App làm khách giao dịch gấp đôi thì khách mất 9,6 triệu. [Bài D5](../d-dat-hay-re/05-tu-chon-hay-mua-ca.md) cho thấy người mua bán nhiều nhất là người có kết quả tệ nhất.

Có bằng chứng là thiết kế app thay đổi hành vi thật:

- **Điểm thưởng.** Cơ quan quản lý chứng khoán bang Ontario, Canada, cho 2.430 người dùng một app giả lập, chia ngẫu nhiên. Nhóm được tặng điểm, dù điểm không đổi được gì, giao dịch nhiều hơn **39%**.
- **Danh sách "được mua nhiều nhất".** Trong cùng thử nghiệm đó, người xem danh sách này dễ mua bán các mã trong danh sách hơn 14%. Ở Mỹ, nghiên cứu về người dùng Robinhood (2022) thấy các cổ phiếu được mua nhiều nhất trong ngày có kết quả trong 20 ngày sau **kém hơn mức bình thường 4,7%**.

Vậy đáp án cho câu đoán thứ hai: rất có thể bị hại. Chỉ số của công ty tăng, còn khách thì trả thêm phí.

**Chỉ số nào thì hợp hơn?** Đi kèm một chỉ số bảo vệ: tỷ lệ khách lỗ nặng, số khách rút hết tiền sau ba tháng, tỷ lệ dùng margin tối đa. Con số kia tăng mà con số này xấu đi thì không được tính là thắng.

## 6. Những bài toán khác trong app

| Bài toán | Chú ý |
|---|---|
| **Gợi ý sản phẩm** | "Người giống bạn cũng mua mã này" rất nguy hiểm với cổ phiếu. Gợi ý bài học hay sổ tiết kiệm thì an toàn hơn |
| **Đoán giá trị cả đời của khách** (*customer lifetime value*) | Khách đang lỗ nặng có thể trông "giá trị" vì giao dịch nhiều, rồi biến mất |
| **Phân nhóm khách** | Nhóm theo cách dùng, không phải theo tuổi và giới tính |
| **Phát hiện khách cần giúp** | Nạp tiền liên tục sau mỗi lần lỗ, giao dịch lúc nửa đêm. Nên cảnh báo, không nên mời mua thêm |
| **Trả lời câu hỏi tự động** | Xem [bài G12](12-nlp-llm.md) |

## 7. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| **Ai cần?** | Đội sản phẩm, marketing, chăm sóc khách ở ngân hàng, công ty chứng khoán, ví |
| **Dữ liệu gì?** | Lịch sử dùng app, giao dịch, và **ai đã được gọi, vì sao** |
| **Nhãn là gì?** | Khách còn hoạt động sau 90 ngày, tách theo có và không có tác động |
| **Đo bằng gì?** | Số khách giữ thêm được trên mỗi 1.000 cuộc gọi, so với nhóm không gọi |
| **Hay sai ở đâu?** | Gọi cho người dễ rời nhất, không giữ nhóm đối chứng, tối ưu chỉ số làm hại khách |

## 8. Pháp lý ở Việt Nam

- Dùng dữ liệu cá nhân để quảng cáo cần **sự đồng ý** của khách, và khách có quyền yêu cầu dừng. Đây là quy định của Luật Bảo vệ dữ liệu cá nhân, có hiệu lực từ 1/1/2026.
- App gợi ý mã cổ phiếu cụ thể cho từng khách có thể bị coi là tư vấn đầu tư, là việc của đơn vị được cấp phép. Hỏi bộ phận pháp chế **trước khi** làm, không phải sau khi xong.

## 9. Liên hệ với data science

- **Dự báo và tác động là hai bài toán.** Model churn trả lời "chuyện gì sẽ xảy ra". Uplift trả lời "chuyện gì thay đổi nếu mình làm". Rất nhiều dự án thất bại vì dùng cái đầu để trả lời cái sau.
- **AUC cao không cứu được quyết định sai.** Ở mục 2, model churn hoàn hảo vẫn gửi hai phần ba cuộc gọi tới chỗ vô ích.
- **Luôn giữ lại một nhóm không tác động**, dù nhỏ. Bỏ nhóm đó đi thì từ sau không đo được gì nữa.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Người dễ rời nhất thường không phải người nên gọi. Tìm người mà cuộc gọi thay đổi được.
    2. Muốn biết tác động thì phải có nhóm đối chứng chọn ngẫu nhiên.
    3. Chỉ số của app phải có một chỉ số bảo vệ khách đi kèm.

**Một câu để góp chuyện:** "Model churn đoán đúng ai sắp đi, nhưng người đã quyết đi thì gọi cũng vậy thôi. Phải tìm người còn lưng chừng."

## 11. Tự kiểm tra

**Câu 1.** Có gọi: 720 trên 1.000 người ở lại. Không gọi: 680 trên 1.000. Uplift là bao nhiêu? Gọi 5.000 người như vậy thì giữ thêm được mấy người?

??? proof "Đáp án"
    $72\%-68\%=4$ điểm phần trăm. $5.000\times4\%=200$ người.

**Câu 2.** Mỗi cuộc gọi tốn 20 nghìn đồng, mỗi khách giữ được đem lại 300 nghìn. Uplift phải trên bao nhiêu thì mới đáng gọi?

??? proof "Đáp án"
    $20:300\approx6{,}7\%$. Uplift 4 điểm ở câu 1 là lỗ, dù cuộc gọi "có tác dụng".

**Câu 3.** Đội marketing nói: "Khách nhận tin nhắn khuyến mãi giao dịch gấp ba khách không nhận, vậy tin nhắn rất hiệu quả." Hỏi lại gì?

??? proof "Đáp án"
    Ai được nhận tin nhắn? Nếu chỉ gửi cho khách đang hoạt động thì họ vốn đã giao dịch nhiều hơn. Cần gửi ngẫu nhiên cho một nửa trong cùng một nhóm khách.

## 12. Phần thêm cho ai muốn chạy code

```python
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

rng = np.random.default_rng(0)
n, so_goi = 40_000, 4_000


def tao(n):
    x = rng.random((n, 2))  # số ngày chưa mở app, tuổi tài khoản, đều đưa về 0 tới 1
    o_lai = 0.95 - 0.8 * x[:, 0]
    tac_dung = 0.35 * np.exp(-(((x[:, 0] - 0.45) / 0.18) ** 2)) - 0.15 * (x[:, 1] > 0.7)
    return x, o_lai, np.clip(o_lai + tac_dung, 0, 1) - o_lai


x, o_lai, tac_dung = tao(n)
goi = rng.random(n) < 0.5  # thử nghiệm ngẫu nhiên
ket_qua = rng.random(n) < o_lai + tac_dung * goi
co = HistGradientBoostingClassifier(max_iter=80, random_state=0).fit(x[goi], ket_qua[goi])
khong = HistGradientBoostingClassifier(max_iter=80, random_state=0).fit(x[~goi], ket_qua[~goi])

moi, _, that = tao(n)
p_co, p_khong = co.predict_proba(moi)[:, 1], khong.predict_proba(moi)[:, 1]
print("dễ rời nhất:", round(that[(1 - p_khong).argsort()[-so_goi:]].sum()))
print("uplift cao nhất:", round(that[(p_co - p_khong).argsort()[-so_goi:]].sum()))
print("gọi hết:", round(that.sum()))
```

---

Tiếp theo: [Bài G15. Nghề và lộ trình](15-nghe.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
