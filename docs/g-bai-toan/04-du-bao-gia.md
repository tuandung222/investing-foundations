# G4. Dự báo giá

!!! abstract "Học xong bài này"
    - Hiểu vì sao biểu đồ "dự báo trùng khít với giá thật" không chứng minh được gì.
    - Biết ba thứ phải hỏi khi có người khoe model đoán giá.
    - Hiểu vì sao có tín hiệu thật mà vẫn có thể lỗ.

    **Phần G:** bài 4 trong 15. **Thời gian đọc:** khoảng 17 phút. **Cần biết trước:** [bài G2](02-du-lieu-gia.md).

*Nhắc lại: G2 nói nên đưa lợi suất (mức thay đổi mỗi ngày) vào model, đừng đưa giá. Bài này cho thấy chuyện gì xảy ra khi làm ngược lại.*

## 1. Một câu hay nghe

> "Em train LSTM đoán VN-Index, R² 0,99 luôn. Anh coi biểu đồ nè, hai đường trùng khít!"

*(LSTM là một loại mạng nơ-ron cho dữ liệu theo thời gian.)* Người nói câu này thường không hề gian dối. Con số 0,99 là thật. Có điều nó không có nghĩa như họ nghĩ.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Có một "model" không học gì cả: nó đoán giá ngày mai bằng đúng giá hôm nay. R² của nó trên VN-Index là bao nhiêu?
    2. Một quy tắc mua bán biến 100 triệu thành 261 triệu, khi chưa tính phí. Tính phí và thuế vào thì còn bao nhiêu?

## 2. Đoán bằng cách chép lại

*(Ví dụ giả định.)* Giá năm ngày là 100, 102, 101, 104, 103. Đoán ngày mai bằng cách chép giá hôm nay:

| Ngày | Giá thật | Đoán | Sai |
|---|---:|---:|---:|
| 2 | 102 | 100 | 2 |
| 3 | 101 | 102 | 1 |
| 4 | 104 | 101 | 3 |
| 5 | 103 | 104 | 1 |

Sai trung bình 1,75 trên giá khoảng 102, tức chưa tới 2%. Nghe rất chính xác. Nhưng nếu hỏi "ngày mai lên hay xuống", cách này không trả lời được gì, vì nó luôn nói "bằng hôm nay".

Làm với VN-Index thật, 1.489 phiên từ đầu năm 2021: sai trung bình **0,86%** một ngày, R² bằng **0,995**. Đó là đáp án cho câu đoán thứ nhất. Một dòng code không học gì cũng đạt 0,99.

## 3. Lý do R² cao

**R²** đo xem model tốt hơn cách đoán đơn giản nhất (**baseline**) bao nhiêu:

$$
R^2=1-\frac{A}{B}.
$$

Trong đó $A$ là tổng bình phương sai số của model, $B$ là tổng bình phương sai số của baseline. Bằng 1 là đoán trúng hết. Bằng 0 là ngang baseline. Âm là còn tệ hơn.

Vậy R² phụ thuộc rất nhiều vào baseline. Theo mặc định, baseline là luôn đoán **số trung bình của cả giai đoạn**. Với giá VN-Index, nghĩa là ngày nào cũng đoán khoảng 1.360 điểm, kể cả lúc chỉ số đang ở 900 hay 1.900. Cách đó thường sai chừng 246 điểm. Chép lại giá hôm qua chỉ sai chừng 17 điểm. *(Tính bằng RMSE, căn của trung bình bình phương sai số.)* Thay vào công thức: $1-(17/246)^2\approx0{,}995$. Baseline yếu như vậy thì ai so với nó cũng ra R² đẹp.

Để chắc chắn, thử với một chuỗi giá mà ta **biết chắc không ai đoán được**: máy tính tung số ngẫu nhiên, mỗi ngày cộng trừ một chút, 2.500 ngày. Chép lại giá hôm trước:

| | VN-Index từ 2021 | Giá ngẫu nhiên |
|---|---:|---:|
| R² trên giá | 0,995 | **0,998** |

Chuỗi hoàn toàn ngẫu nhiên còn cho R² cao hơn. Vậy R² trên giá không nói được gì về khả năng dự báo.

Dân trong nghề gọi loại chuỗi này là **bước ngẫu nhiên** (*random walk*): giá ngày mai bằng giá hôm nay cộng một bước không đoán được.

## 4. Cách đo đúng

Giờ cho một model thật thi đấu. Repo dùng hồi quy tuyến tính, đầu vào là lợi suất của năm phiên gần nhất. Mỗi ngày nó học lại từ đầu, chỉ dùng dữ liệu tới hôm đó, rồi đoán ngày mai.

| Từ 2021, 1.489 phiên | Model | Baseline |
|---|---:|---:|
| R² trên giá | 0,995 | 0,995 (chép hôm trước) |
| R² trên lợi suất | **−0,008** | 0 (đoán số trung bình) |
| Đoán đúng lên hay xuống | 52,7% | **55,1%** (ngày nào cũng đoán "lên") |

![Nhìn theo giá thì dự báo trùng khít, nhìn theo lợi suất thì chỉ là một đám mây điểm](../assets/g4-hai-cach-nhin.svg)

Cùng một model, cùng những dự báo đó. Hình bên trái vẽ giá, nhìn rất ấn tượng. Hình bên phải vẽ lợi suất: nếu đoán đúng hết thì mọi điểm phải nằm trên đường cam, nhưng ở đây chỉ thấy một đám mây.

Hai con số cuối bảng đáng nhớ:

- **R² trên lợi suất âm.** Model đoán còn tệ hơn việc luôn nói "mai thay đổi bằng mức trung bình".
- **52,7% nghe như thắng tung đồng xu.** Nhưng VN-Index tăng trong 55,1% số phiên, nên người chỉ biết nói "mai lên" còn đúng nhiều hơn. Phải so với 55,1%, không so với 50%.

*(Đây là model đơn giản. Model khác có thể khá hơn. Điều cần nhớ là cách đo, không phải kết luận rằng không ai đoán được.)*

## 5. Có tín hiệu mà vẫn lỗ

Thật ra VN-Index có một chút dấu hiệu của quy luật. Từ đầu 2018: hôm nay tăng thì mai trung bình **+0,08%**, hôm nay giảm thì mai trung bình **−0,04%**.

??? note "Đọc thêm: quy luật này có phải tình cờ không"
    Tính **tự tương quan**, tức là tương quan giữa lợi suất hôm nay và lợi suất hôm qua, trên cả 2.329 phiên: được 0,068. Với một chuỗi ngẫu nhiên dài như vậy, con số này thường nằm trong khoảng $\pm2/\sqrt{2329}\approx\pm0{,}041$. 0,068 nằm ngoài khoảng đó.

    Nhưng công thức này coi mọi năm đều động như nhau, mà bài G2 đã cho thấy không phải vậy. Tính cả chuyện có năm êm năm động thì khoảng tình cờ rộng hơn, cỡ ±0,06. Lúc đó 0,068 chỉ vừa lọt ra ngoài. Tách từng năm thì nó cũng không đều: năm 2020 là 0,15, năm 2025 là 0,19, còn năm 2018 gần bằng 0 và năm 2024 là −0,07. Nên coi đây là một dấu hiệu yếu.

Thử biến nó thành tiền. Quy tắc: hôm nay VN-Index tăng thì ngày mai giữ, hôm nay giảm thì ngày mai **đứng ngoài**, tức là bán hết và cầm tiền mặt. Từ đầu 2018 tới 24/12/2026:

| | 100 triệu thành |
|---|---:|
| Mua rồi để yên | 160 triệu |
| Theo quy tắc, chưa tính phí | **261 triệu** |
| Theo quy tắc, tính phí và thuế | **30 triệu** |

Từ 261 xuống 30 triệu. Đó là đáp án cho câu đoán thứ hai. *(Đây là tính lại chuyện đã qua để học cách đo. Mua rồi để yên được 160 triệu sau gần chín năm, tức khoảng 5,3% một năm, chưa tính cổ tức.)*

Quy tắc này đổi ý 1.087 lần, tức khoảng 543 lượt mua rồi bán. Lấy phí 0,15% mỗi chiều và thuế bán 0,1% như [bài B4](../b-cac-kenh/04-co-phieu.md):

- Chia đều mức lãi chưa tính phí cho 543 lượt, mỗi lượt kiếm được khoảng **0,18%**.
- Mỗi lượt, phí và thuế lấy đi **0,4%**, tức là tiền chỉ còn 99,6%. Nhân 0,996 với chính nó 543 lần thì còn khoảng 0,11. Và $261\times0{,}11\approx30$.

Dù quy luật này có thật đi nữa thì nó cũng nhỏ hơn chi phí để dùng nó.

Còn hai rào cản nữa. VN-Index là một con số, không mua trực tiếp được, phải mua qua quỹ ETF ([bài B6](../b-cac-kenh/06-quy-mo-etf.md)). Và cổ phiếu hay ETF mua hôm nay phải tới phiên chiều hai ngày làm việc sau mới bán được, nên "mua hôm nay, mai bán" không làm được.

Tới đây đã đủ ba câu cần hỏi khi có người khoe model đoán giá:

1. Đo trên **giá** hay trên **lợi suất**?
2. So với **baseline** nào?
3. Trừ **phí** rồi còn bao nhiêu?

## 6. Người trong nghề

Vẫn có người sống bằng nghề dự báo. Họ dự báo chuyện khác, ở quy mô khác.

Ba nhà nghiên cứu Gu, Kelly và Xiu (2020) thử nhiều loại model, từ hồi quy tới mạng nơ-ron, trên gần 30.000 cổ phiếu Mỹ trong 60 năm. Với lợi suất **theo tháng** của từng cổ phiếu, các model tốt nhất đạt R² khoảng 0,33% tới **0,40%**. *(So với cách đoán lợi suất bằng 0.)*

Đọc kỹ đơn vị: 0,40 **phần trăm**, tức là R² bằng **0,004**. Dữ liệu 60 năm, gần 30.000 cổ phiếu, và con số tốt nhất là 0,004. Ai khoe 0,99 thì gần như chắc là đang đo trên giá.

Con số nhỏ vậy vẫn có ích vì họ làm nhiều lần. *(Ví dụ giả định.)* Có một đồng xu hơi lệch, ngửa 51%:

| Số lần tung | Khả năng ngửa nhiều hơn sấp |
|---|---:|
| 1 | 51% |
| 100 | 54% |
| 10.000 | **98%** |

Lợi thế nhỏ xíu mà lặp lại đủ nhiều thì gần như chắc thắng, **với điều kiện tung miễn phí**. Nếu mỗi lần tung mất phí lớn hơn lợi thế thì tung càng nhiều càng lỗ, đúng như mục 5. Quỹ lớn có thể đoán hàng nghìn cổ phiếu cùng một lúc. Người chỉ đoán một chỉ số thì mỗi ngày mới có một lần tung.

Còn một điều kiện hay bị quên: các lần tung phải **độc lập**. Ở bài G2, 366 trong 403 cổ phiếu cùng rơi trong một ngày. Đó không phải 403 lần tung riêng.

## 7. Ngày mai và nhiều năm tới

Giải Nobel Kinh tế năm 2013 trao cho Fama, Hansen và Shiller, đúng về chuyện này. Tóm tắt của ban tổ chức có hai vế:

- Gần như không có cách nào đoán giá cổ phiếu và trái phiếu trong **vài ngày hay vài tuần** tới.
- Nhưng có thể thấy trước hướng đi chung trong khoảng **ba tới năm năm**, chẳng hạn khi giá đang quá cao so với cổ tức.

Vế đầu có tên là **giả thuyết thị trường hiệu quả**: tin ai cũng biết thì đã nằm trong giá rồi. Vế sau không có nghĩa là dễ kiếm tiền. Đoán được hướng của năm năm thì trong mười năm chỉ kiểm tra được hai lần.

## 8. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| Ai cần? | Quỹ, bộ phận tự doanh của công ty chứng khoán |
| Dữ liệu gì? | Giá, khối lượng, báo cáo tài chính, tin tức |
| Nhãn là gì? | Lợi suất của kỳ tới, hoặc thứ hạng so với các cổ phiếu khác |
| Đo bằng gì? | R² **trên lợi suất**, tỷ lệ đúng chiều so với "luôn đoán lên", và tiền còn lại sau phí |
| Người mới hay sai ở đâu? | Đo trên giá; chia train và test ngẫu nhiên; quên phí |

Nói thêm về lỗi thứ hai. Nếu chia ngẫu nhiên, ngày 10 và 12 nằm trong tập train, còn ngày 11 nằm trong tập test. Biết giá trước và sau thì đoán ngày ở giữa quá dễ. Ngoài đời không ai biết ngày 12 khi đang ở ngày 11. Dữ liệu theo thời gian phải chia **theo thời gian**: quá khứ để học, tương lai để thử.

## 9. Liên hệ với data science

- **Baseline "như hôm qua"** nên có trong mọi bài toán theo thời gian: doanh số, lượt truy cập, tồn kho. Model không thắng nổi nó thì chưa có ích.
- **R² tùy vào baseline.** Đổi baseline là đổi R². Luôn hỏi "so với cái gì".
- **Lợi thế nhỏ khác với lợi nhuận.** Giống một model gợi ý tăng tỷ lệ mua thêm 0,1%, mà mỗi lần gọi model tốn nhiều hơn số tiền kiếm thêm.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. R² 0,99 trên giá không có nghĩa gì. Chép lại giá hôm qua cũng được 0,99.
    2. Đo trên lợi suất, so với baseline, và chia dữ liệu theo thời gian.
    3. Tín hiệu dù có thật vẫn lỗ nếu nhỏ hơn phí.

**Một câu để góp chuyện:** "Mấy cái biểu đồ dự báo trùng khít đó, thử dời đường dự báo lùi lại một ngày xem. Trùng hẳn với giá hôm trước là nó đang chép bài."

## 11. Tự kiểm tra

**Câu 1.** Một bạn khoe: "Model đoán đúng chiều VN-Index 54% trong năm vừa rồi." Cần hỏi gì trước khi khen?

??? proof "Đáp án"
    "Năm đó VN-Index tăng bao nhiêu phần trăm số phiên?" Nếu là 55% thì model còn thua cách luôn đoán lên. Sau đó hỏi tiếp: đo trên dữ liệu model chưa từng thấy không, và trừ phí thì còn bao nhiêu.

**Câu 2.** Model có R² trên lợi suất ngày là 0,30. Nên mừng hay nên lo?

??? proof "Đáp án"
    Nên lo. Bài báo ở mục 6 chỉ đạt 0,004 trên lợi suất tháng. 0,30 cao gấp 75 lần, nên khả năng lớn nhất là có rò rỉ dữ liệu. Kiểm tra xem có cột nào chứa thông tin của ngày cần đoán không, ví dụ giá cao nhất trong ngày.

**Câu 3.** Quy tắc A lãi trung bình 0,3% mỗi lượt mua bán, 200 lượt một năm. Quy tắc B lãi 3% mỗi lượt, 10 lượt một năm. Phí mỗi lượt là 0,4%. Chọn quy tắc nào?

??? proof "Đáp án"
    A còn $0{,}3\%-0{,}4\%=-0{,}1\%$ mỗi lượt, càng làm càng lỗ. B còn $2{,}6\%$ mỗi lượt, mười lượt khoảng 26%. Trước phí, A có tổng lãi 60%, gấp đôi B. Sau phí thì ngược lại. *(Cộng đơn giản, chưa tính lãi chồng lãi.)*

## 12. Phần thêm cho ai muốn chạy code

Chạy từ thư mục gốc của repo. Lần đầu cần tải dữ liệu về máy bằng `uv run python scripts/tai_du_lieu.py`, mất khoảng một phút.

```python
import csv

import numpy as np

bang = list(csv.DictReader(open("du-lieu/tai-ve/vn-index-theo-ngay.csv")))
gia = np.array([float(d["vn_index"]) for d in bang if d["ngay"] >= "2020-12-31"])
r = gia[1:] / gia[:-1] - 1


def r2(that, doan, baseline):
    return 1 - ((that - doan) ** 2).sum() / ((that - baseline) ** 2).sum()


print(f"chép giá hôm trước, R2 trên giá: {r2(gia[1:], gia[:-1], gia[1:].mean()):.3f}")
print(f"chép lợi suất hôm trước, R2 trên lợi suất: {r2(r[1:], r[:-1], r[1:].mean()):.3f}")

ngau_nhien = 1000 * np.exp(np.cumsum(np.random.default_rng(0).normal(0, 0.012, 2500)))
print(f"giá ngẫu nhiên: {r2(ngau_nhien[1:], ngau_nhien[:-1], ngau_nhien[1:].mean()):.3f}")
```

Dòng thứ hai in ra khoảng −0,86: cũng cách chép lại đó, đo trên lợi suất thì tệ hơn hẳn đoán số trung bình.

Model hồi quy ở mục 4 và quy tắc mua bán ở mục 5 nằm trong file `scripts/thi_nghiem.py`, hai hàm `forecast` và `follow_yesterday`. Chạy `uv run python scripts/thi_nghiem.py` để in lại mọi con số.

---

Tiếp theo: [Bài G5. Dự báo độ dao động](05-dao-dong.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
