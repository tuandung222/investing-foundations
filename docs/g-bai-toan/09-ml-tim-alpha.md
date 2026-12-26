# G9. Tìm alpha bằng machine learning

!!! abstract "Học xong bài này"
    - Biến câu "chọn cổ phiếu nào" thành một bài toán học máy có feature, nhãn và metric.
    - Thấy cùng dữ liệu, cùng model mà điểm số đổi từ 0,26 xuống 0,09 chỉ vì cách chia train và test.
    - Biết điểm số đó đáng giá bao nhiêu tiền sau phí.

    **Phần G:** bài 9 trong 15. **Thời gian đọc:** khoảng 17 phút. **Cần biết trước:** [bài G6](06-backtest.md) và [bài D6](../d-dat-hay-re/06-alpha-beta-factor.md).

*Nhắc lại: ở G4, đoán giá ngày mai gần như vô ích. Ở D6, alpha là phần lãi mà thị trường không giải thích được. Bài này hỏi một câu dễ hơn đoán giá: trong 373 mã, mã nào sẽ khá hơn mã khác?*

## 1. Một câu hay nghe

> "Model chọn cổ phiếu của em có IC 0,26 trên tập test, cao gấp mấy lần trong bài báo."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. IC đi từ $-1$ tới 1. Theo bạn, một model chọn cổ phiếu tốt ngoài đời có IC cỡ nào: 0,03, 0,3 hay 0,9?
    2. Nhãn là kết quả ba tháng tới. Train tới hết tháng 6, test từ tháng 7. Như vậy đã tránh được nhìn trước tương lai chưa?

## 2. Bài toán xếp hạng

*(Ví dụ giả định.)* Đầu tháng, model chấm điểm năm cổ phiếu. Ba tháng sau xem kết quả:

| Mã | Hạng model đoán | Lãi sau ba tháng | Hạng thật |
|---|---:|---:|---:|
| V | 1 | $+8\%$ | 2 |
| W | 2 | $+12\%$ | 1 |
| X | 3 | $-1\%$ | 4 |
| Y | 4 | $+2\%$ | 3 |
| Z | 5 | $-9\%$ | 5 |

Ta không cần đoán đúng $+8\%$. Chỉ cần **xếp đúng thứ tự**, rồi mua các mã đứng đầu. Vì vậy metric là tương quan giữa hai cột hạng. Trong nghề gọi là **IC** (*information coefficient*). Ở bảng trên IC bằng 0,8.

IC tính **riêng cho từng tháng** rồi lấy trung bình. Làm vậy thì chuyện cả thị trường lên hay xuống không ảnh hưởng, chỉ còn chuyện mã nào hơn mã nào.

Ngoài đời, IC rất nhỏ. Mức hay được nhắc trong nghề là 0,03 tới 0,05, miễn là đều đặn. Đó là đáp án cho câu đoán thứ nhất, và là lý do IC 0,26 phải làm bạn giật mình.

## 3. Bộ dữ liệu

Lấy 373 mã trên HOSE có giá thay đổi đều đặn, theo tháng, từ cuối 2021 tới 24/12/2026. Mỗi dòng là **một mã trong một tháng**, tổng cộng 17.158 dòng.

| | Gồm gì |
|---|---|
| **Feature** | Kết quả 1, 3, 6, 12 tháng qua. Độ dao động sáu tháng qua. Giá hiện tại so với mức cao nhất 12 tháng |
| **Nhãn** | Kết quả ba tháng tới |
| **Chuẩn hóa** | Mọi cột đổi thành **thứ hạng trong tháng đó** |
| **Model** | Gradient boosting của scikit-learn, giữ nguyên trong mọi thí nghiệm |
| **Test** | 22 tháng cuối |

Đổi thành thứ hạng để một mã tăng 300% không kéo lệch cả model, và để tháng thị trường sập với tháng bình thường nằm trên cùng một thang.

## 4. Ba cách chia train và test

**Cách 1, trộn đều.** `KFold(shuffle=True)`, cách quen tay nhất. Tháng 5 nằm trong train, tháng 4 và tháng 6 của cùng mã đó nằm trong test.

**Cách 2, chia theo thời gian.** Train bằng các tháng trước, test các tháng sau. Nghe đã đúng. Nhưng để ý nhãn là kết quả **ba tháng tới**. Dòng của tháng 6 có nhãn tính tới cuối tháng 9. Đầu tháng 7 ngoài đời, ta chưa thể biết con số đó.

**Cách 3, chia theo thời gian và chừa một khoảng trống.** Muốn đoán từ tháng 7 thì chỉ train tới tháng 4, là tháng mà nhãn đã lộ đủ. Bỏ các dòng train có nhãn chồng lên tập test như vậy gọi là *purging*.

Vậy đáp án cho câu đoán thứ hai là **chưa**. Hai dòng liền nhau của cùng một mã có nhãn chồng lên nhau hai trong ba tháng.

Kết quả, cùng dữ liệu, cùng model:

| Cách chia | IC, 6 feature | IC, thêm mức giá và số thứ tự tháng |
|---|---:|---:|
| 1. Trộn đều | 0,12 | **0,26** |
| 2. Theo thời gian, nhãn chồng nhau | 0,08 | 0,17 |
| 3. Theo thời gian, chừa ba tháng | **0,05** | **0,09** |

Cột bên phải thêm hai feature trông vô hại: giá so với cuối 2021 và số thứ tự tháng. Chia đúng cách thì chúng thêm được 0,04. Trộn đều thì thêm tới 0,14. Phần chênh đó không phải là hiểu biết về cổ phiếu: khi trộn đều, hai cột này giúp model **nhận ra** đây là mã nào, tháng nào, rồi nhớ lại nhãn của tháng bên cạnh.

Con số 0,26 trong câu mở đầu ra từ đúng cách này.

## 5. Đổi IC 0,05 ra tiền

0,05 vẫn lớn hơn 0. Có thành tiền được không? Mô phỏng trong 24 tháng test: cứ ba tháng, mua đều một phần năm số mã được chấm cao nhất, và tính phí, thuế 0,4% cho phần thay đổi.

| Trong hai năm, 8 lần mua | Tổng kết quả |
|---|---:|
| Nhóm được chấm **cao nhất** | $-3\%$ |
| Nhóm cao nhất, **sau phí** | $\mathbf{-6\%}$ |
| Mua đều cả 373 mã | $-8\%$ |
| Nhóm được chấm **thấp nhất** | $-13\%$ |

Thứ tự đúng: nhóm cao hơn trung bình, nhóm thấp kém trung bình. Nhưng nhìn kỹ:

- Sau phí chỉ hơn khoảng 2 điểm phần trăm **trong hai năm**, và vẫn lỗ.
- Trong 8 lần, nhóm được chọn thắng **4 lần**. Kiểm định cho $t=0{,}4$, còn xa mốc 3 ở [bài G6](06-backtest.md).
- Mỗi lần phải thay khoảng 75% số mã. Phí là lý do lớn khiến phần hơn bị hao đi.

Kết luận trung thực: **chưa đủ bằng chứng** để nói model này có ích. Không phải là nó vô ích. Hai năm là quá ngắn để biết.

## 6. Đóng góp của từng feature

Thử từng feature một mình, IC trên cùng 22 tháng đó:

| Feature | IC |
|---|---:|
| Giá gần mức cao nhất 12 tháng | $+0{,}085$ |
| Độ dao động sáu tháng | $-0{,}085$ |
| Kết quả 6 tháng qua | $+0{,}038$ |
| Kết quả 12 tháng qua | $+0{,}026$ |
| Kết quả 3 tháng qua | $+0{,}008$ |
| Kết quả 1 tháng qua | $-0{,}007$ |

Hai dòng đầu nói cùng một chuyện: trong hai năm này, mã êm và ít rơi thì khá hơn mã giật mạnh. Đây là một nhận xét đã có trong nghiên cứu từ lâu. Và **một cột duy nhất** cho IC cao hơn cả model gradient boosting sáu cột.

Nhưng khoan chọn luôn cột đó: con số 0,085 đo trên chính tập test. Chọn feature theo điểm test là nhìn trước, chỉ kín đáo hơn.

## 7. Bằng chứng từ nghiên cứu

Gu, Kelly và Xiu (2020) thử nhiều loại model trên gần 60 năm dữ liệu cổ phiếu Mỹ. Cây quyết định và mạng nơ-ron cho kết quả tốt nhất, hơn hẳn hồi quy tuyến tính thường. Những feature quan trọng nhất lại là những thứ quen thuộc: đà tăng, thanh khoản, độ dao động. Phần dự báo được của từng cổ phiếu vẫn rất nhỏ, và nó có ích vì gom trên hàng nghìn cổ phiếu qua hàng trăm tháng.

HOSE có khoảng 400 mã và lịch sử ngắn hơn nhiều. Cùng một phương pháp, bằng chứng thu được mỏng hơn hẳn.

## 8. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| **Ai cần?** | Quỹ đầu tư, bộ phận tự doanh của công ty chứng khoán |
| **Dữ liệu gì?** | Giá, khối lượng, báo cáo tài chính **theo ngày công bố**, danh sách cổ phiếu kể cả mã đã rời sàn |
| **Nhãn là gì?** | Thứ hạng lợi suất trong tương lai, so với các mã khác cùng thời điểm |
| **Đo bằng gì?** | IC trung bình và độ ổn định của nó, rồi tới lợi nhuận sau phí |
| **Hay sai ở đâu?** | Trộn đều khi chia tập, nhãn chồng nhau, chọn feature bằng tập test, quên phí |

**Lỗ hổng của chính bài này:** 373 mã được chọn vì giao dịch đều đặn trong suốt năm năm. Người ngồi ở cuối 2021 chưa thể biết mã nào sẽ như vậy. Nên mọi con số ở trên đều hơi đẹp hơn thực tế.

## 9. Pháp lý ở Việt Nam

Dùng model để tự mình quyết định thì được. Bán tín hiệu mua bán cho người khác là hoạt động tư vấn đầu tư chứng khoán, cần giấy phép. Để máy tự đặt lệnh thì xem [bài G13](13-khop-lenh.md): tới 26/12/2026, repo này chưa thấy văn bản nào cho phép việc đó với nhà đầu tư cá nhân.

## 10. Liên hệ với data science

- **Hai dòng có nhãn chồng nhau thì không độc lập.** Dự báo khách rời đi trong 90 ngày tới, dự báo hỏng máy trong 30 ngày tới cũng vậy. Khoảng trống giữa train và test phải ít nhất bằng độ dài của nhãn.
- **Feature định danh là lỗ rò.** Mã khách hàng, mức giá, số thứ tự ngày cho phép model nhớ thay vì hiểu. Thử bỏ chúng ra, điểm tụt mạnh thì có vấn đề.
- **17.158 dòng không phải 17.158 mẫu.** Trong cùng một tháng, mọi mã chịu chung một thị trường. Số mẫu thật gần với số tháng hơn, tức vài chục.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Với cổ phiếu, bài toán vừa sức là xếp hạng, và IC 0,05 đã là đáng kể.
    2. Chia theo thời gian chưa đủ. Phải chừa một khoảng trống bằng độ dài của nhãn.
    3. Metric đẹp chưa phải là tiền. Tính tới lãi sau phí, rồi hỏi bao nhiêu phần là may.

**Một câu để góp chuyện:** "IC mà 0,26 thì khoan mừng, xem lại cách chia train test đã. Trộn đều là model nhớ bài đấy."

## 12. Tự kiểm tra

**Câu 1.** Nhãn là kết quả 5 ngày tới. Muốn test từ ngày 100 thì train được tới ngày nào?

??? proof "Đáp án"
    Tới ngày 95. Nhãn của ngày 95 dùng giá ngày 100, vừa kịp biết. Nhãn của ngày 96 cần giá ngày 101.

**Câu 2.** Bạn thử 50 feature, lấy cái có IC cao nhất trên tập test, rồi báo cáo con số đó. Sai ở đâu?

??? proof "Đáp án"
    Tập test đã bị dùng để chọn, nên con số là của cái may nhất trong 50. Phải chọn bằng tập validation, rồi chấm một lần trên dữ liệu chưa đụng tới.

**Câu 3.** Model có IC 0,05 ổn định, nhưng mỗi ngày phải đổi hết danh mục. Mỗi lượt mất 0,4%. Có dùng được không?

??? proof "Đáp án"
    Gần như không. 250 phiên một năm nhân 0,4% là 100% tiền phí. Cần nhãn dài hơn, hoặc chỉ đổi khi điểm số thay đổi nhiều.

## 13. Phần thêm cho ai muốn chạy code

Cần tải dữ liệu trước bằng `uv run python scripts/tai_du_lieu.py`. Đoạn này chạy khoảng mười giây.

```python
import sys

import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.model_selection import KFold

sys.path.insert(0, "scripts")  # dùng lại bảng feature của repo, dữ liệu ở du-lieu/tai-ve
from tinh_phan_g import panel

x, y, thang, _ = panel()
print(x.shape, "từ tháng", thang.min(), "tới tháng", thang.max())


def ic(doan, that, thang):
    return np.mean([np.corrcoef(doan[thang == t], that[thang == t])[0, 1] for t in set(thang)])


test, doan = thang >= 36, np.zeros(len(y))
for a, b in KFold(5, shuffle=True, random_state=0).split(x):
    doan[b] = HistGradientBoostingRegressor(random_state=0).fit(x[a], y[a]).predict(x[b])
print("trộn đều:", round(ic(doan[test], y[test], thang[test]), 3))

for trong in (1, 3):
    for t in range(36, thang.max() + 1, 3):
        cu, moi = thang <= t - trong, (thang >= t) & (thang < t + 3)
        doan[moi] = HistGradientBoostingRegressor(random_state=0).fit(x[cu], y[cu]).predict(x[moi])
    print(f"theo thời gian, cách {trong} tháng:", round(ic(doan[test], y[test], thang[test]), 3))
```

---

Tiếp theo: [Bài G10. Chấm điểm tín dụng](10-tin-dung.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
