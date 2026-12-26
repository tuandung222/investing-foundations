# G8. Đo rủi ro

!!! abstract "Học xong bài này"
    - Hiểu VaR là gì, tính được từ một cột số, và biết nó **không** nói gì.
    - Biết Expected Shortfall bù cho chỗ VaR bỏ trống.
    - Biết kiểm tra một model rủi ro, và làm một stress test đơn giản.

    **Phần G:** bài 8 trong 15. **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài A4](../a-nen-tang/04-rui-ro.md) và [bài G5](05-dao-dong.md).

*Nhắc lại: G5 đoán xem thời gian tới giá sẽ lắc mạnh cỡ nào. Bài này đổi con số đó thành tiền: "ngày xấu thì mất bao nhiêu".*

## 1. Một câu hay nghe

> "VaR 99% một ngày của danh mục là 4 tỷ, trong hạn mức."

Bộ phận quản trị rủi ro ở ngân hàng, quỹ, công ty chứng khoán nói câu này mỗi ngày.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. "VaR 99% là 4 tỷ" nghĩa là nhiều nhất chỉ mất 4 tỷ. Đúng hay sai?
    2. Một model VaR 99% chạy đúng thì trong 2.079 phiên, số phiên lỗ quá mức nên vào khoảng 21. Nếu đếm được 18, trong đó 6 phiên rơi vào cùng một năm, model này có ổn không?

## 2. VaR bằng tay

*(Ví dụ giả định.)* Danh mục 100 triệu, 100 ngày gần nhất. Xếp kết quả từng ngày từ tệ nhất tới tốt nhất:

| Thứ hạng | 1 | 2 | 3 | 4 | 5 | 6 | ... | 100 |
|---|---:|---:|---:|---:|---:|---:|---|---:|
| Kết quả (triệu) | $-6{,}5$ | $-4{,}1$ | $-3{,}0$ | $-2{,}6$ | $-2{,}2$ | $-1{,}9$ | ... | $+5{,}0$ |

Có 5 ngày lỗ từ 2,2 triệu trở lên, còn 95 ngày thì nhẹ hơn. Ta nói: **VaR 95% một ngày là khoảng 2,2 triệu**.

**VaR** (*value at risk*) trả lời câu hỏi: "Trong một ngày bình thường, mức lỗ nào hiếm khi bị vượt qua?" Nó chỉ là một phân vị (*quantile*) của kết quả, đọc theo chiều lỗ. *(Gõ `np.quantile` cho ví dụ này thì ra khoảng 1,9, vì numpy lấy một điểm nằm giữa ngày thứ năm và thứ sáu. Ít dữ liệu thì đổi cách tính là con số xê dịch.)*

Đáp án cho câu đoán thứ nhất là **sai**. VaR 95% nói 95 ngày không lỗ quá 2,2 triệu. Về 5 ngày còn lại, nó không cho biết gì. Đổi con số 6,5 thành 65 thì VaR vẫn y nguyên.

## 3. Phần VaR bỏ trống

**Expected Shortfall** (viết tắt ES) lấp chỗ trống đó: trung bình của những ngày tệ hơn VaR.

$$
\text{ES 95\%}=\frac{6{,}5+4{,}1+3{,}0+2{,}6+2{,}2}{5}=3{,}7\text{ triệu}.
$$

Câu nói đầy đủ thành: "Ngày xấu thì lỗ từ 2,2 triệu trở lên, và khi đã xấu thì trung bình mất 3,7 triệu". Nếu con số 6,5 thành 65 thì ES nhảy lên 15,4 triệu, tức là nó **có** báo động.

Bộ chuẩn mực quốc tế về vốn ngân hàng, thường gọi là **Basel**, đã chuyển từ VaR 99% sang ES 97,5% để tính vốn cho rủi ro thị trường.

## 4. Số thật của VN-Index

Tính trên 2.329 phiên, từ tháng 8/2017 tới 24/12/2026:

| | Một ngày |
|---|---:|
| VaR 95% | 2,0% |
| VaR 99% | **4,1%** |
| ES 99% | **5,2%** |
| Ngày tệ nhất (3/4/2025) | 6,7% |

Với 100 triệu bỏ theo VN-Index, cứ 100 phiên thì có khoảng một phiên mất từ 4,1 triệu trở lên, và những phiên như vậy trung bình mất 5,2 triệu.

Nếu giả định lợi suất theo phân phối chuẩn thì VaR 99% chỉ ra **2,8%**. Thấp hơn thực tế gần một phần ba, vì đuôi của dữ liệu thật dày hơn, như [bài G2](02-du-lieu-gia.md) đã thấy.

**Nhiều ngày liền.** Ngày xấu hay đi thành chuỗi, nên nhìn từng ngày là chưa đủ. Trong 10 phiên liên tiếp, VaR 99% là 11,5%, còn lần tệ nhất mất **21%** (tháng 3/2020).

## 5. Kiểm tra model

Cách làm: mỗi phiên, dùng 250 phiên trước đó để tính VaR 99%, rồi xem phiên ấy có lỗ vượt mức không. Làm vậy cho 2.079 phiên:

| | |
|---|---:|
| Số phiên vượt mức mong đợi (1%) | 21 |
| Số phiên vượt mức thật | **18** |
| Riêng năm 2020 | 6 |
| Riêng năm 2019 | 0 |

Tổng số trông ổn, 18 so với 21. Nhưng các lần vượt **dồn cục**: 41% số lần cách lần trước không quá 10 phiên, trong khi nếu các lần độc lập với nhau thì chỉ khoảng 10%. Cả năm 2019 không vượt lần nào, rồi năm 2020 vượt 6 lần.

Đáp án cho câu đoán thứ hai: đúng về **tổng**, sai về **thời điểm**. Đúng lúc cần báo động thì nó báo chậm, vì 250 phiên trước đó đều êm. Model tốt thì vượt mức với xác suất 1% ở **mọi** thời điểm, và lần này không báo trước lần kia.

Cách sửa hay dùng là cho phiên gần nặng hơn phiên xa, hoặc chia kết quả cho độ dao động dự báo ở bài G5 trước khi lấy phân vị.

## 6. Stress test

VaR nhìn lại vài năm gần đây. **Stress test** hỏi: "Nếu một chuyện cụ thể xảy ra thì sao?", không cần biết xác suất.

*(Ví dụ giả định.)* Danh mục 100 triệu: 60 triệu cổ phiếu, 30 triệu vàng, 10 triệu bitcoin.

| Kịch bản | Cổ phiếu | Vàng | Bitcoin | Cả danh mục |
|---|---:|---:|---:|---:|
| Cổ phiếu rơi như từ 1/2022 tới 11/2022 | $-40\%$ | 0% | $-60\%$ | $-24-0-6=$ **−30 triệu** |
| Mọi thứ cùng rơi | $-30\%$ | $-20\%$ | $-50\%$ | $-18-6-5=$ **−29 triệu** |
| Riêng bitcoin về 0 | 0% | 0% | $-100\%$ | **−10 triệu** |

Dòng thứ hai quan trọng nhất. Trong ngày thường, các kênh ít liên quan nhau. Khi hoảng loạn, người ta bán mọi thứ bán được, và tương quan tăng vọt. Model học từ ngày thường sẽ không biết điều đó.

Câu hỏi cuối của stress test luôn là: **mất bằng đó thì có còn đứng được không?** Với cá nhân, đó là có phải bán gấp để trả nợ hay không. Với ngân hàng, đó là vốn còn đủ hay không.

## 7. Năm câu hỏi cho bài toán này

| Câu hỏi | Trả lời |
|---|---|
| Ai cần? | Ngân hàng, quỹ, công ty chứng khoán (nhất là mảng margin), bảo hiểm, sàn giao dịch |
| Dữ liệu gì? | Giá hằng ngày, vị thế đang giữ, và vài kịch bản xấu trong lịch sử |
| Nhãn là gì? | Kết quả của ngày hôm sau, so với mức đã dự báo |
| Đo bằng gì? | Tỷ lệ vượt mức, độ dồn cục của các lần vượt, *quantile loss* |
| Hay sai ở đâu? | Dùng phân phối chuẩn. Chỉ nhìn tổng số lần vượt. Quên rằng vị thế lớn không bán hết được trong một ngày |

## 8. Liên hệ với data science

- **VaR là quantile regression.** Hàm loss đúng của nó là *pinball loss*, không phải RMSE.
- **Kiểm tra VaR là kiểm tra calibration.** Model nói 1% thì ngoài đời phải là 1%, ở từng nhóm và từng thời kỳ, chứ không chỉ tính gộp.
- **Phân vị 1% cần nhiều dữ liệu.** 250 phiên thì mức 1% nằm giữa ngày tệ thứ hai và thứ ba, nên con số nhảy mạnh khi một ngày xấu rơi ra khỏi cửa sổ.
- **Stress test giống test trên dữ liệu khác phân phối.** Model chạy tốt trên dữ liệu quen không bảo đảm gì cho tình huống lạ.

## 9. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. VaR 99% là mức lỗ mà 99% số ngày không vượt qua. Nó không phải mức lỗ tối đa.
    2. ES cho biết khi đã vượt qua thì trung bình mất bao nhiêu.
    3. Kiểm tra model bằng cả số lần vượt lẫn việc các lần vượt có dồn cục không.

**Một câu để góp chuyện:** "VaR 99% của VN-Index chừng 4% một ngày. Nhưng 1% còn lại trung bình mất hơn 5%, và hay đi thành chuỗi."

## 10. Tự kiểm tra

**Câu 1.** 200 ngày dữ liệu, VaR 99% nằm ở quanh ngày tệ thứ mấy? Ước lượng này chắc không?

??? proof "Đáp án"
    1% của 200 là 2, nên quanh ngày tệ thứ hai. Không chắc, vì nó dựa trên một hai điểm dữ liệu.

**Câu 2.** Hai danh mục cùng có VaR 99% là 4 triệu. ES của danh mục A là 5 triệu, của B là 20 triệu. Khác nhau ở đâu?

??? proof "Đáp án"
    Ngày thường thì như nhau. Khi có chuyện, B mất gấp bốn lần A. B có thể đang giữ một thứ hiếm khi mất, nhưng mất thì mất đậm, ví dụ bán quyền chọn.

**Câu 3.** Model báo VaR 99%, và cả năm không vượt lần nào. Có phải model rất tốt?

??? proof "Đáp án"
    Chưa chắc. Một năm khoảng 250 phiên, mong đợi 2 tới 3 lần vượt. Không vượt lần nào có thể do năm êm, hoặc model báo quá cao, làm công ty giữ vốn nhiều hơn cần thiết.

## 11. Phần thêm cho ai muốn chạy code

Cần tải dữ liệu trước bằng `uv run python scripts/tai_du_lieu.py`.

```python
import numpy as np
import pandas as pd

gia = pd.read_csv("du-lieu/tai-ve/vn-index-theo-ngay.csv", index_col="ngay")["vn_index"]
r = gia.pct_change().dropna()
var = r.quantile(0.01)
print(f"VaR 99%: {-var:.1%}, ES 99%: {-r[r <= var].mean():.1%}")
print(f"nếu tin phân phối chuẩn: {-(r.mean() - 2.326 * r.std()):.1%}")

n = 250
bac = max(0.01 * (n + 1) - 1, 0) / (n - 1)  # để mức 1% nằm giữa ngày tệ thứ hai và thứ ba
muc = r.rolling(n).quantile(bac).shift(1)  # chỉ dùng các phiên trước đó
vuot = (r < muc)[muc.notna()]
print("mong đợi:", round(0.01 * len(vuot)), " thật:", vuot.sum())
print(vuot.groupby(vuot.index.str[:4]).sum().to_dict())
```

Đổi `n = 250` thành `60`. Số lần vượt tăng lên gấp đôi. Phần lớn không phải vì thị trường khó đoán hơn, mà vì 1% của 60 phiên chưa tới một phiên: mức cảnh báo chỉ còn là ngày tệ nhất trong ba tháng, và 60 phiên quá ít để ước lượng mức 1%.

---

Tiếp theo: [Bài G9. Tìm alpha bằng machine learning](09-ml-tim-alpha.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
