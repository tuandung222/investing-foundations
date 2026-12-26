# G10. Chấm điểm tín dụng

!!! abstract "Học xong bài này"
    - Hiểu ngân hàng biến một hồ sơ vay thành một con số ra sao.
    - Tính được AUC bằng tay, và biết vì sao "đúng 82%" gần như không nói lên gì.
    - Chọn được ngưỡng duyệt bằng tiền, không bằng con số 0,5.

    **Phần G:** bài 10 trong 15. **Thời gian đọc:** khoảng 18 phút. **Cần biết trước:** [bài G1](01-ban-do.md).

*Nhắc lại: ở G1, model đúng 91% kiếm nhiều tiền hơn model đúng 97%. Bài này làm lại chuyện đó trên 30.000 người thật.*

## 1. Một câu hay nghe

> "Em trả nợ đều mà vay không được, máy chấm không đủ điểm. Hỏi vì sao thì không ai nói."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Cho vay đúng người thì lãi 5 triệu. Cho vay nhầm thì mất 40 triệu. Khách có xác suất không trả là 20%. Có nên cho vay không?
    2. Biết thêm tuổi, giới tính, học vấn, hôn nhân thì model đoán giỏi hơn được bao nhiêu?

## 2. Ngưỡng duyệt tính bằng tiền

Lấy khách ở câu đoán thứ nhất. Cho 100 người như vậy vay:

- 80 người trả: $80\times5=+400$ triệu.
- 20 người không trả: $20\times40=-800$ triệu.

Lỗ 400 triệu. Vậy **không nên cho vay**, dù 80% khả năng họ sẽ trả đàng hoàng.

Ngưỡng hòa vốn là chỗ hai bên bằng nhau. Gọi $p$ là xác suất không trả:

$$
(1-p)\times5=p\times40\quad\Rightarrow\quad p=\frac{5}{5+40}\approx11\%.
$$

Ai có $p$ dưới 11% thì duyệt, trên 11% thì từ chối. Con số 0,5 mặc định trong `predict()` không liên quan gì tới bài toán này.

Để ý một điều hơi khó chịu: người có $p=12\%$ bị từ chối, trong khi 88% khả năng họ là người trả nợ tốt. Model không nói họ là người xấu. Nó nói **khoản vay này** không đủ lãi để bù rủi ro.

## 3. AUC bằng tay

Model chấm năm người. Con số là xác suất không trả:

| Người trả tốt | Người không trả |
|---|---|
| 5%, 10%, 20% | 15%, 40% |

Ghép từng người không trả với từng người trả tốt, được $2\times3=6$ cặp. Đếm số cặp mà người không trả có điểm rủi ro **cao hơn**:

- 15% so với 5%, 10%, 20%: đúng, đúng, sai.
- 40% so với cả ba: đúng cả.

Đúng 5 trên 6 cặp, **AUC = 0,83**. Đoán bừa thì được 0,5. Xếp hoàn hảo thì được 1.

Ngành tín dụng hay dùng hai con số họ hàng với AUC:

- **Gini** $=2\times\text{AUC}-1$. Ở đây là 0,67. Đoán bừa thì bằng 0.
- **KS**: xếp khách từ an toàn tới rủi ro, cắt ở một điểm, rồi lấy phần trăm người tốt nằm bên an toàn trừ phần trăm người xấu cũng nằm bên đó. KS là hiệu **lớn nhất** trong mọi điểm cắt.

## 4. 30.000 khách thẻ tín dụng

Dữ liệu công khai của Yeh và Lien: 30.000 chủ thẻ ở Đài Loan năm 2005. Biết hạn mức, sáu tháng dư nợ, sáu tháng trả tiền, có trễ hạn không. Cần đoán: tháng tới có không trả được không. Đây là chấm điểm khách **đang có thẻ** (*behavioral scoring*). Khách mới nộp đơn thì chưa có sáu tháng lịch sử này. Mục 6 mượn dữ liệu để minh họa cách chọn ngưỡng. Trong đó 6.636 người không trả, tức **22%**.

Lấy 70% để train, 9.000 người còn lại để test:

| Cách đoán | AUC |
|---|---:|
| Chỉ nhìn một cột: tháng gần nhất trễ mấy tháng | 0,69 |
| Logistic regression | 0,71 |
| Gradient boosting | **0,77** |
| Gradient boosting, thêm tuổi, giới tính, học vấn, hôn nhân | 0,77 |

Hai điều đáng để ý. **Một cột** đã đi được phần lớn quãng đường: người đang trễ hạn thì dễ trễ tiếp. Và bốn cột nhân thân **không giúp thêm gì** khi đã biết lịch sử trả nợ. Đó là đáp án cho câu đoán thứ hai, trên bộ dữ liệu này.

## 5. Con số 82%

Model tốt nhất ở trên, cắt ở 0,5, đoán đúng **82%**. Nghe ổn. Nhưng nói "ai cũng trả" thì đã đúng 78%. Và trong số người thật sự không trả, model chỉ bắt được **36%**.

Bây giờ chia 9.000 người thành mười nhóm theo điểm, từ an toàn nhất tới rủi ro nhất, rồi xem mỗi nhóm thật sự có bao nhiêu người không trả:

![Nhóm an toàn nhất có 5% không trả, nhóm rủi ro nhất có 71%](../assets/g10-muoi-nhom.svg)

Đây là bức tranh có ích hơn accuracy nhiều. Nhóm đầu 5%, nhóm cuối 71%. Model không biết chắc ai sẽ không trả, nhưng **xếp hạng** được.

## 6. Từ điểm số thành tiền

Dùng lời lỗ ở mục 2, thử vài ngưỡng trên 9.000 người đó. *(Mức 5 và 40 triệu là giả định.)*

| Chỉ duyệt người có rủi ro dưới | Tỷ lệ được duyệt | Lãi trung bình trên mỗi đơn |
|---|---:|---:|
| Duyệt hết | 100% | $-5{,}0$ triệu |
| 50% | 88% | $-1{,}9$ triệu |
| 20% | 65% | $-0{,}1$ triệu |
| 15% | 51% | $+0{,}3$ triệu |
| **11%** | **31%** | $\mathbf{+0{,}6}$ **triệu** |
| 5% | 4% | $+0{,}1$ triệu |

Dòng 11% được chọn bằng cross-validation trên **phần train**, rồi mới đem ra 9.000 người này. Nó trùng với 11% tính bằng tay. Đừng dò ngưỡng trên chính tập test: con số sẽ đẹp hơn thật. Cắt chặt quá thì an toàn nhưng gần như không cho ai vay, cũng không có lãi.

Cách này chỉ đúng khi model **hiệu chỉnh tốt** (*calibrated*): nói 11% thì trong 100 người như vậy phải có khoảng 11 người không trả. Vì vậy ngân hàng kiểm tra cả AUC lẫn độ khớp của xác suất.

## 7. Ba cái bẫy riêng của tín dụng

**Chỉ có nhãn của người đã được duyệt.** Người bị từ chối thì không bao giờ biết họ có trả hay không. Model mới học từ dữ liệu do model cũ lọc sẵn, và dễ tin rằng một nhóm khách là tệ chỉ vì chưa ai cho họ vay. Trong nghề gọi việc xử lý chuyện này là **reject inference**. Crook và Banasik, hai nhà nghiên cứu ở Edinburgh, thử nhiều mẹo tính toán và thấy chúng giúp được ít. Cách chắc nhất là chấp nhận cho một phần nhỏ khách sát ngưỡng vay để lấy dữ liệu, và coi phần lỗ là tiền mua thông tin.

**Nhãn tới rất trễ.** Vay hôm nay, một năm sau mới biết. Khi nền kinh tế xấu đi thì model học từ năm tốt không còn đúng. Ngân hàng theo dõi **PSI**, một con số đo xem khách hôm nay có còn giống khách lúc train không. Quy ước hay dùng: dưới 0,1 là ít thay đổi.

**Phải giải thích được.** Khách hỏi vì sao bị từ chối, cơ quan quản lý hỏi model chạy thế nào. Đó là lý do logistic regression vẫn sống khỏe dù thua vài điểm AUC.

## 8. Tín dụng ở Việt Nam

*Tra ngày 26/12/2026.*

- **CIC** là Trung tâm Thông tin tín dụng Quốc gia, thuộc Ngân hàng Nhà nước. Ngân hàng gửi thông tin khoản vay, thẻ, tài sản bảo đảm của khách về đây. Từ 1/6/2026, CIC dùng thang điểm cá nhân mới. Bạn được xem báo cáo về chính mình miễn phí mỗi năm một lần.
- **Năm nhóm nợ**, theo số ngày trễ: dưới 10 ngày, tới 90, 91 tới 180, 181 tới 360, trên 360. **Nợ xấu** là nhóm 3 tới 5. Thông tin xấu được cung cấp thêm tối đa 5 năm sau khi đã xử lý xong. Tức là một lần quên trả thẻ có thể theo mình rất lâu.
- **Tỷ lệ nợ xấu** toàn ngành cuối tháng 9/2026: 1,6% nếu không tính các ngân hàng yếu kém, 3,37% nếu tính cả nhóm đang bị kiểm soát đặc biệt. Đọc báo thấy hai con số khác nhau thì nhiều khả năng là do phạm vi.

## 9. Pháp lý

- **Phải có sự đồng ý.** Luật Bảo vệ dữ liệu cá nhân, có hiệu lực từ 1/1/2026, không cho dùng thông tin tín dụng của một người để chấm điểm, xếp hạng khi chưa có đồng ý của họ, và chỉ được thu thập dữ liệu cần thiết.
- **Phải nói cho khách biết** khi có hệ thống tự động xử lý dữ liệu của họ, giải thích cách nó hoạt động, và có cách để từ chối. Đây là yêu cầu của nghị định hướng dẫn.
- **AI tự quyết định cấp tín dụng nằm trong danh mục rủi ro cao** theo quyết định của Thủ tướng có hiệu lực từ 15/8/2026, đi kèm nhiều nghĩa vụ hơn.
- Công ty fintech muốn làm chấm điểm tín dụng thì có **cơ chế thử nghiệm** của Ngân hàng Nhà nước, tối đa hai năm và có thể được gia hạn. Được vào thử nghiệm không có nghĩa là có giấy phép kinh doanh.

Đọc trộm dữ liệu liên hệ, tin nhắn trong điện thoại để chấm điểm, như một số app vay từng làm, đi ngược lại tất cả những điều trên. Cho vay với lãi từ 100% một năm trở lên và thu lợi từ 30 triệu đồng thì còn có thể phạm tội ([bài A2](../a-nen-tang/02-lai-kep.md)).

## 10. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| **Ai cần?** | Ngân hàng, công ty tài chính, ví điện tử có cho vay |
| **Dữ liệu gì?** | Hồ sơ vay, lịch sử trả nợ, dữ liệu CIC, dòng tiền trong tài khoản, khi khách đồng ý |
| **Nhãn là gì?** | Trễ hạn quá 90 ngày trong vòng 12 tháng, là định nghĩa hay gặp |
| **Đo bằng gì?** | AUC hoặc Gini, KS, độ khớp của xác suất, rồi tới lãi lỗ theo ngưỡng |
| **Hay sai ở đâu?** | Khoe accuracy, cắt ở 0,5, quên người bị từ chối, dùng feature chỉ có sau khi đã cho vay |

## 11. Liên hệ với data science

- **Ngưỡng là quyết định kinh doanh.** Model đưa xác suất. Lãi và lỗ quyết định cắt ở đâu. Khi chi phí thay đổi thì đổi ngưỡng, không cần train lại.
- **Bỏ cột nhạy cảm chưa chắc đã công bằng.** Nơi ở, loại điện thoại có thể đoán ra thu nhập hay giới tính. Phải đo tỷ lệ duyệt và tỷ lệ sai theo từng nhóm.
- **Một cột mạnh bất thường thì kiểm tra rò rỉ.** Cột "số lần gọi nhắc nợ" đoán rất giỏi, vì chỉ có sau khi khách đã trễ.

## 12. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Ngưỡng duyệt tính từ lãi và lỗ: lãi 5, lỗ 40 thì cắt quanh 11%, không phải 50%.
    2. Accuracy vô nghĩa khi hai nhóm lệch nhau. Xem AUC, KS, và bảng mười nhóm.
    3. Dữ liệu chỉ có người đã được duyệt, và chấm điểm phải có sự đồng ý của khách.

**Một câu để góp chuyện:** "Bị từ chối không có nghĩa là máy nói mình xấu. Lãi 5 mà lỗ 40 thì chỉ cần 11% rủi ro là họ đã không cho vay rồi."

## 13. Tự kiểm tra

**Câu 1.** Lãi 10 triệu nếu khách trả, mất 30 triệu nếu không. Ngưỡng hòa vốn là bao nhiêu?

??? proof "Đáp án"
    $10:(10+30)=25\%$. Lãi suất cao hơn thì chấp nhận được khách rủi ro hơn. Đó là cách các công ty cho vay tiêu dùng làm việc.

**Câu 2.** Người tốt có điểm rủi ro 10% và 30%. Người xấu có 20% và 50%. AUC bằng bao nhiêu? Gini?

??? proof "Đáp án"
    Bốn cặp: 20 với 10 đúng, 20 với 30 sai, 50 với 10 đúng, 50 với 30 đúng. AUC là $3:4=0{,}75$, Gini là $0{,}5$.

**Câu 3.** Model mới có AUC 0,95 trong khi model cũ 0,75. Việc đầu tiên nên làm là gì?

??? proof "Đáp án"
    Nghi ngờ rò rỉ. Xem feature nào mạnh nhất, và hỏi: lúc khách nộp đơn thì đã biết con số này chưa?

## 14. Phần thêm cho ai muốn chạy code

Dữ liệu đã có sẵn trong repo.

```python
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split

d = pd.read_csv("du-lieu/the-tin-dung-dai-loan.csv.gz")
y = d.pop("vo_no")
x = d.drop(columns=["gioi_tinh", "hoc_van", "hon_nhan", "tuoi"])
x1, x2, y1, y2 = train_test_split(x, y, test_size=0.3, random_state=0, stratify=y)
model = HistGradientBoostingClassifier(max_iter=150, learning_rate=0.05, random_state=0)
p = model.fit(x1, y1).predict_proba(x2)[:, 1]
print("AUC:", round(roc_auc_score(y2, p), 2), " đúng:", f"{((p > 0.5) == y2).mean():.0%}")
print("mười nhóm:", (y2.groupby(pd.qcut(p, 10, labels=False)).mean() * 100).round().to_list())

lai, lo = 5, 40  # triệu đồng, giả định
for cat in (1.0, 0.5, 0.2, lai / (lai + lo), 0.05):
    duyet = p < cat
    tien = np.where(duyet, np.where(y2 == 1, -lo, lai), 0).mean()
    print(f"cắt ở {cat:.2f}: duyệt {duyet.mean():.0%}, lãi mỗi đơn {tien:+.2f} triệu")
```

Đổi `lo` thành `10`. Ngưỡng và tỷ lệ duyệt thay đổi thế nào?

---

Tiếp theo: [Bài G11. Gian lận, rửa tiền và thao túng giá](11-gian-lan.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
