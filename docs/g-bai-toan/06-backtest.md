# G6. Backtest

!!! abstract "Học xong bài này"
    - Hiểu backtest là gì và vì sao kết quả backtest gần như luôn đẹp hơn thực tế.
    - Tự thấy một dòng code sai biến lãi 113% thành lãi 929%.
    - Có danh sách câu hỏi để đọc backtest của người khác.

    **Phần G:** bài 6 trong 15. **Thời gian đọc:** khoảng 18 phút. **Cần biết trước:** [bài G3](03-nguon-du-lieu.md), [bài G4](04-du-bao-gia.md).

*Nhắc lại: G3 nói về dữ liệu của tương lai lọt vào quá khứ. G4 nói về phí. Bài này gom lại, và thêm một cái bẫy lớn nữa: may mắn.*

## 1. Một câu hay nghe

> "Chiến lược này backtest lãi 68% trong ba năm, mà ba năm đó VN-Index gần như đứng yên nha."

**Backtest** là lấy một quy tắc mua bán, chạy thử trên dữ liệu cũ, xem nếu hồi đó làm theo thì lời lỗ bao nhiêu. Con số 68% trong câu trên có thật. Repo tính ra nó, và cuối mục 4 bạn sẽ biết nó tới từ đâu.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Một quy tắc lãi 113%. Viết sai một dòng code, khiến nó dùng giá của chính ngày hôm đó thay vì của ngày hôm trước. Kết quả thành bao nhiêu?
    2. Cho 200 người tung đồng xu để quyết định tháng này có giữ cổ phiếu không. Trong ba năm VN-Index chỉ tăng 2,4%, người may nhất lãi bao nhiêu?

## 2. Backtest bằng tay

*(Ví dụ giả định.)* Quy tắc: hôm nay giá tăng thì ngày mai giữ, hôm nay giá giảm thì ngày mai đứng ngoài.

| Ngày | Giá | Thay đổi | Cuối ngày quyết định | Kết quả của ngày |
|---|---:|---:|---|---:|
| 1 | 100 | | | |
| 2 | 102 | +2,0% | mai giữ | |
| 3 | 101 | −1,0% | mai đứng ngoài | −1,0% |
| 4 | 104 | +3,0% | mai giữ | 0 |
| 5 | 103 | −1,0% | | −1,0% |

Kết quả của ngày 3 dùng quyết định của **cuối ngày 2**. Kết quả của ngày 5 dùng quyết định của cuối ngày 4. Tổng cộng **lỗ 1,9%**.

Giờ làm sai một chút: dùng quyết định của ngày nào thì tính luôn lãi của ngày đó.

- Ngày 2 giá tăng, vậy "giữ" ngày 2: +2,0%.
- Ngày 4 giá tăng, vậy "giữ" ngày 4: +3,0%.

Tổng cộng **lãi 5,0%**. Cùng quy tắc, cùng giá, từ lỗ thành lãi. Cách tính sai này chỉ giữ vào những ngày đã biết là tăng. Ngoài đời, lúc biết hôm nay tăng thì ngày đã hết.

Lỗi này có tên là **nhìn trước** (*look-ahead bias*).

## 3. Một dòng code

Thử với một quy tắc mà sách chứng khoán hay nhắc. **Đường trung bình** (*moving average*, MA) 20 phiên là trung bình giá của 20 phiên gần nhất. Quy tắc: khi trung bình 2 phiên nằm trên trung bình 20 phiên thì giữ, nằm dưới thì đứng ngoài. Ví dụ hai phiên gần nhất là 104 và 103, trung bình 103,5, còn trung bình 20 phiên là 101. 103,5 cao hơn 101, nên ngày mai giữ. Ý nghĩa: giá gần đây cao hơn mức chung thì coi là đang đi lên.

Trong pandas, chỗ dễ sai nằm ở đúng một dòng:

```text
lai = giu * loi_suat            # sai: dùng quyết định cuối ngày cho chính ngày đó
lai = giu.shift(1) * loi_suat   # đúng: quyết định hôm trước, kết quả hôm sau
```

Kết quả trên VN-Index, từ tháng 8/2018 tới 24/12/2026:

| | Tổng lãi |
|---|---:|
| Quên `shift(1)` | **929%** |
| Có `shift(1)` | 113% |
| Có `shift(1)`, trừ phí và thuế | 57% |
| Mua rồi để yên | 64% |

Đáp án cho câu đoán thứ nhất: 113% thành 929%. Và khi làm đúng, tính đủ phí, quy tắc này **thua** cả việc mua một lần rồi để yên.

Cách tính "đúng" này vẫn còn dễ dãi: nó coi như ta mua bán được ở đúng giá đóng cửa vừa dùng để quyết định. Nếu chậm thêm một phiên thì chỉ còn 93% trước phí, và 42% sau phí.

*(Bảng này so các cách tính, không phải gợi ý mua. 64% trong hơn tám năm là khoảng 6% một năm, chưa tính cổ tức.)*

Để ý là code sai không báo lỗi. Dấu hiệu duy nhất là kết quả đẹp quá mức.

## 4. May mắn khi thử nhiều lần

Lỗi nhìn trước thì sửa code là hết. Cái bẫy sau khó hơn, vì code đúng hoàn toàn.

Cho 200 "chuyên gia" chơi trên VN-Index. Mỗi tháng, mỗi người tung đồng xu: ngửa thì giữ cả tháng, sấp thì đứng ngoài. Không ai biết gì cả. Chọn ra người giỏi nhất của giai đoạn 2021 tới 2023:

| | 2021 tới 2023 | 2024 tới 24/12/2026 |
|---|---:|---:|
| Đồng xu giỏi nhất trong 200 | **+68%** | **−1%** |
| VN-Index | +2% | +39% |

Đó là đáp án cho câu đoán thứ hai, và là lai lịch của câu nói ở mục 1. Người vô địch ba năm đầu đứng **thứ 173 trên 200** trong ba năm sau.

![Hai trăm chiến lược tung đồng xu: giỏi ở giai đoạn đầu không nói gì về giai đoạn sau](../assets/g6-dong-xu.svg)

Có thể lần đó chỉ xui. Nên repo lặp lại cả trò chơi 500 lần:

| Trung bình 500 lần | Lãi |
|---|---:|
| Người giỏi nhất, trong giai đoạn được chọn | +64% |
| Chính người đó, ở giai đoạn sau | +19% |
| Một người bất kỳ, ở giai đoạn sau | +19% |

Hai dòng cuối bằng nhau. Chọn người vô địch không giúp được gì so với chọn đại. Còn vì sao người bất kỳ cũng lãi 19%? Vì giai đoạn đó VN-Index tăng 39%, mà mỗi người giữ khoảng một nửa thời gian. Đó là công của thị trường, không phải của đồng xu.

Giờ thay đồng xu bằng thứ nghe chuyên nghiệp hơn. Thử **278 cặp** đường trung bình khác nhau trên dữ liệu tháng 8/2018 tới hết 2021, rồi lấy cặp tốt nhất:

| | Tháng 8/2018 tới 2021 | 2022 tới 24/12/2026 |
|---|---:|---:|
| Cặp tốt nhất, MA 30 và MA 140 | +73% | **−9%** |
| VN-Index | +57% | +5% |

Cặp vô địch xếp hạng 213 trên 278 ở giai đoạn sau. *(Chưa tính phí.)*

Chuyện này gọi là **overfitting do thử nhiều lần** (*backtest overfitting*). Giả sử mỗi quy tắc vô dụng có 5% khả năng trông như có ích, và các quy tắc không liên quan nhau. Khả năng cả 14 quy tắc đều trông vô dụng là 0,95 nhân với chính nó 14 lần, còn 49%. Vậy có 51% khả năng ít nhất một cái trông có ích:

| Số quy tắc đã thử | Khả năng có ít nhất một cái trông có ích |
|---:|---:|
| 1 | 5% |
| 14 | 51% |
| 200 | gần 100% |

Vậy câu hỏi quan trọng nhất về một backtest đẹp là: **"Bạn đã thử bao nhiêu cái trước khi ra cái này?"**

## 5. Sharpe

Người trong nghề ít khi so chiến lược bằng tổng lãi. Họ dùng **Sharpe**, các số đều tính theo năm:

$$
\text{Sharpe}=\frac{\text{lãi}-\text{lãi tiết kiệm}}{\text{độ dao động}}.
$$

*(Ví dụ giả định, gửi tiết kiệm được 6%.)*

| | Lãi | Dao động | Sharpe |
|---|---:|---:|---:|
| Quỹ A | 14% | 8% | $(14-6):8=$ **1,0** |
| Quỹ B | 20% | 28% | $(20-6):28=$ 0,5 |

B lãi nhiều hơn, nhưng A kiếm được nhiều hơn trên mỗi đơn vị rủi ro.

Sharpe là thước đo tốt hơn tổng lãi, nhưng **không chống được may mắn**. Đồng xu vô địch ở mục 4 có Sharpe **1,3** trong ba năm đầu, còn VN-Index chỉ 0,14. *(Hai số này chưa trừ lãi tiết kiệm.)* Ba năm sau, Sharpe của đồng xu là 0,03.

## 6. Bằng chứng từ nghiên cứu

- Một nhóm nghiên cứu ở Quantopian, trang web cho phép mọi người viết chiến lược mua bán, lấy **888 chiến lược** và so backtest với kết quả sau đó. Các con số quen thuộc của backtest, như Sharpe, gần như không dự báo được kết quả sau đó (R² dưới 0,025). Chiến lược nào được backtest nhiều lần hơn thì khoảng cách giữa backtest và thực tế có xu hướng lớn hơn, dù mối liên hệ này yếu.
- Harvey, Liu và Zhu đếm được **316 yếu tố** mà giới nghiên cứu từng công bố là giải thích được lợi suất cổ phiếu. Yếu tố ở đây là một đặc điểm của cổ phiếu, ví dụ P/E thấp hay công ty nhỏ. Vì quá nhiều người đã thử, họ đề nghị nâng tiêu chuẩn: trị số t phải trên 3,0, thay vì mức quen thuộc là 2.

*(**Trị số t** là con số trung bình chia cho sai số của nó. Càng lớn thì càng khó là tình cờ.)*

## 7. Cách làm đúng

**Chia dữ liệu theo thời gian làm ba phần.** Đây chính là train, validation, test, nhưng cắt theo thời gian. Ví dụ:

| Phần | Năm | Dùng để |
|---|---|---|
| Train | 2018 tới 2021 | Tìm quy tắc |
| Validation | 2022 tới 2023 | So các quy tắc, chọn một |
| Test | 2024 tới 2026 | Chạy **đúng một lần**, rồi báo cáo con số đó |

Nếu chạy test xong thấy xấu, quay lại sửa, rồi chạy test lần nữa, thì tập test đã thành tập validation. Lúc đó không còn dữ liệu sạch nào nữa.

**Ghi lại mọi lần thử.** Một file ghi ngày, quy tắc, kết quả. Khi báo cáo thì nói luôn: "Đây là cái tốt nhất trong 278 cái".

**Hỏi vì sao nó có tác dụng, trước khi chạy.** Một quy tắc có lý do kinh tế thì đáng tin hơn một quy tắc chỉ tình cờ khớp số.

**Kiểm tra độ nhạy.** MA 30 và 140 lãi lớn, còn MA 28 và 130 thì sao? Nếu nhích một chút mà kết quả sập, nhiều khả năng nó là may mắn.

## 8. Điều kiện riêng của Việt Nam

Backtest viết theo sách nước ngoài thường bỏ qua những điều này:

| Điều kiện | Ảnh hưởng tới backtest |
|---|---|
| Phí 0,15% mỗi chiều và thuế bán 0,1% | Mỗi lượt mất khoảng 0,4% |
| Mua xong, phiên chiều hai ngày làm việc sau mới bán được | Không có quy tắc "mua hôm nay, bán ngày mai" |
| HOSE giới hạn 7% một phiên | Giá chạm sàn thì có thể không ai mua, muốn bán cũng không được |
| Thường mua bán theo lô 100 cổ phiếu, mua lẻ phải qua lệnh riêng | Vốn nhỏ thì khó chia đúng tỷ lệ như trên giấy |
| Bán khống cổ phiếu | Xem bên dưới |

Ngày 9/3/2026 là ví dụ cho dòng thứ ba: **248 trên 403 mã** ở HOSE rơi từ 6,5% trở lên, trong đó 233 mã đóng cửa đúng giá sàn. Backtest ghi là "bán ở giá đóng cửa". Ngoài đời, lệnh bán có thể nằm chờ tới hết phiên.

**Bán khống** là mượn cổ phiếu để bán trước, chờ giá giảm rồi mua lại trả. Nhiều chiến lược trong sách cần điều này. Ở Việt Nam, nghị định và thông tư về chứng khoán đã nhắc tới bán khống có bảo đảm (phải có sẵn nguồn cổ phiếu để trả rồi mới được bán), nhưng theo kế hoạch của Bộ Tài chính thì việc thí điểm nằm trong giai đoạn 2026 tới 2028. Tới ngày 25/12/2026, repo chưa tìm thấy thông báo nào cho biết nhà đầu tư đã được bán khống cổ phiếu.

## 9. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.* Tự backtest và tự mua bán trên tài khoản của mình khác hẳn với **đưa khuyến nghị cho người khác**. Đăng "chiến lược lãi 68%" kèm danh sách mã nên mua cho nhà đầu tư là tư vấn đầu tư chứng khoán, và phải có giấy phép. Ủy ban Chứng khoán Nhà nước nhắc lại điều này trong năm 2026 và đã xử phạt. Chi tiết ở [bài G1](01-ban-do.md).

## 10. Danh sách câu hỏi

Khi ai đó cho bạn xem một backtest đẹp, hỏi lần lượt:

1. Đã thử bao nhiêu quy tắc trước khi ra cái này?
2. Con số này là trên dữ liệu đã dùng để chọn, hay dữ liệu chưa từng đụng tới?
3. Quyết định dùng giá của ngày nào, và mua bán ở giá của ngày nào?
4. Đã trừ phí và thuế chưa? Một năm mua bán bao nhiêu lượt?
5. Danh sách cổ phiếu có gồm những mã đã rời sàn không?
6. So với mua rồi để yên thì hơn bao nhiêu?
7. Lúc tệ nhất thì mất bao nhiêu?

Nếu chỉ được hỏi hai câu, hãy hỏi câu 1 và câu 2.

## 11. Liên hệ với data science

- **Bảng xếp hạng Kaggle** có đúng cái bẫy này. Nộp bài 200 lần rồi chọn điểm công khai cao nhất, tới bảng xếp hạng kín thì tụt hạng.
- **A/B test:** thử 14 màu nút bấm, mỗi màu có 5% khả năng thắng nhầm, thì khả năng có một màu "thắng" dù không màu nào khác gì có thể lên tới khoảng 51%.
- **Tìm tham số** (*grid search*) trên 278 cặp giống hệt ở mục 4. Điểm tốt nhất trong lúc tìm luôn đẹp hơn điểm thật, nên cần tập test riêng.

## 12. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Quyết định của hôm nay chỉ được tính lãi từ ngày mai.
    2. Thử đủ nhiều thì đồng xu cũng lãi 68%. Luôn hỏi đã thử bao nhiêu lần.
    3. Chỉ tin con số trên dữ liệu chưa từng dùng, sau khi trừ phí.

**Một câu để góp chuyện:** "Cho 200 người tung đồng xu chơi VN-Index ba năm, người may nhất lãi 68%. Ba năm sau đứng thứ 173."

## 13. Tự kiểm tra

**Câu 1.** Quy tắc: "Mua ở giá mở cửa nếu hôm nay giá đóng cửa cao hơn giá mở cửa." Sai ở đâu?

??? proof "Đáp án"
    Lúc mở cửa chưa ai biết giá đóng cửa. Đây là lỗi nhìn trước. Sửa lại: so giá đóng cửa với giá mở cửa của **hôm qua**, rồi quyết định lúc mở cửa hôm nay.

**Câu 2.** Đồng nghiệp gửi một chiến lược, Sharpe 1,3 trong ba năm. Bạn hỏi thêm và biết đó là cái tốt nhất trong 200 cái đã thử. Kết luận gì?

??? proof "Đáp án"
    Chưa kết luận được là nó có ích. Ở mục 4, đồng xu tốt nhất trong 200 cũng đạt Sharpe 1,3. Phải chạy trên dữ liệu mới, và so với mức mà 200 đồng xu đạt được.

**Câu 3.** Chiến lược lãi 113% còn mua rồi để yên lãi 64%. Vì sao mục 3 vẫn nói chiến lược thua?

??? proof "Đáp án"
    Vì 113% chưa trừ phí. Quy tắc này mua 75 lần và bán 76 lần (nhiều hơn một lần, vì đúng ngày bắt đầu nó đang giữ sẵn). Mỗi lượt mua bán giữ lại 99,6% số tiền, nên 213 triệu còn $213\times0{,}996^{75}\approx158$ triệu. Trừ thêm lần bán lẻ ra đó thì còn 157 triệu, tức lãi 57%, thấp hơn 64%. Đó là chưa kể VN-Index không mua trực tiếp được, và cổ phiếu mua xong phải chờ mới bán được.

## 14. Phần thêm cho ai muốn chạy code

Chạy từ thư mục gốc của repo. Lần đầu cần tải dữ liệu về máy bằng `uv run python scripts/tai_du_lieu.py`, mất khoảng một phút. Đoạn này làm lại mục 3 và mục 4.

```python
import pandas as pd
import numpy as np

vn = pd.read_csv("du-lieu/tai-ve/vn-index-theo-ngay.csv", index_col="ngay")["vn_index"]
r = vn.pct_change()
giu = (vn.rolling(2).mean() > vn.rolling(20).mean()).astype(int)
tu = vn.index >= "2018-08-01"
print(f"quên shift: {(1 + giu * r)[tu].prod() - 1:+.0%}")
print(f"có shift:   {(1 + giu.shift(1) * r)[tu].prod() - 1:+.0%}")
print(f"để yên:     {(1 + r)[tu].prod() - 1:+.0%}")

r = r.dropna()
thang = pd.factorize(r.index.str[:7])[0]
xu = np.random.default_rng(2026).integers(0, 2, (200, thang.max() + 1))[:, thang]
dau, sau = (r.index >= "2021") & (r.index < "2024"), r.index >= "2024"
lai_dau = (1 + xu[:, dau] * r[dau].to_numpy()).prod(axis=1) - 1
lai_sau = (1 + xu[:, sau] * r[sau].to_numpy()).prod(axis=1) - 1
nhat = lai_dau.argmax()
print(
    f"xu giỏi nhất: {lai_dau[nhat]:+.0%}, sau đó {lai_sau[nhat]:+.0%},",
    f"hạng {(lai_sau > lai_sau[nhat]).sum() + 1} trên 200",
)
```

Thử đổi `2026` trong `default_rng` thành số khác để có 200 người chơi khác.

---

Hết sáu bài đầu của phần G. Tiếp theo: [Bài G7. Phân bổ danh mục](07-phan-bo-danh-muc.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
