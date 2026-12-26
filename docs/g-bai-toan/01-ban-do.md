# G1. Bản đồ các bài toán

!!! abstract "Học xong bài này"
    - Kể được bốn nhóm bài toán mà ngành tài chính cần data scientist.
    - Hiểu vì sao một model đúng 91% có thể kiếm nhiều tiền hơn model đúng 97%.
    - Có năm câu hỏi để mổ xẻ bất kỳ bài toán nào.

    **Phần G:** bài 1 trong 15. **Thời gian đọc:** khoảng 14 phút. **Cần biết trước:** [bài B4](../b-cac-kenh/04-co-phieu.md).

*Nhắc lại: mười bài đầu dạy cách nghe hiểu chuyện đầu tư. Từ bài này, câu hỏi đổi thành: ngành này có việc gì cho người làm data?*

## 1. Một câu hay nghe

> "Làm data mà vô ngành tài chính thì viết model đoán giá cổ phiếu, giàu to."

Câu này gộp hai ý. Ý đầu: việc của data scientist trong tài chính là đoán giá. Ý sau: đoán được giá thì giàu. Bài này xem ý đầu. [Bài G4](04-du-bao-gia.md) sẽ xem ý sau.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Ngân hàng trung ương Anh hỏi 118 công ty tài chính xem họ dùng AI vào việc gì. Việc nào nhiều công ty làm nhất?
    2. Có 100 người vay tiền, 3 người sẽ không trả. Model A nói "ai cũng trả", nên đúng 97%. Model B chỉ đúng 91%. Ngân hàng dùng model nào thì kiếm được nhiều tiền hơn?

## 2. Việc thật trong ngành

Khảo sát của Ngân hàng Trung ương Anh và cơ quan quản lý tài chính FCA, công bố tháng 11/2024, có 118 công ty trả lời. 75% trong số đó đã dùng AI. Ba việc phổ biến nhất:

| Việc | Đang dùng AI cho việc này, tính trên cả 118 công ty |
|---|---:|
| Tối ưu quy trình nội bộ | 41% |
| An ninh mạng | 37% |
| Phát hiện gian lận | 33% |

Đáp án cho câu đoán thứ nhất là **tối ưu quy trình nội bộ**. Cả ba việc đều không phải đoán giá. *(Đây là số của nước Anh, chưa phải của Việt Nam.)*

Ở Việt Nam, có thể bạn đã gặp một hệ thống như vậy. Khi chuyển tiền tới một tài khoản đáng ngờ, app ngân hàng hiện cảnh báo. Đứng sau việc đó là hệ thống **SIMO** của Ngân hàng Nhà nước, nơi các ngân hàng chia sẻ danh sách tài khoản nghi gian lận. Tính tới 20/12/2026, hệ thống đã gửi cảnh báo tới hơn 8,9 triệu lượt khách. Khoảng 3,6 triệu lượt đã dừng hoặc hủy giao dịch, tổng cộng hơn 11.900 tỷ đồng.

## 3. Ví dụ cho vay

Trước khi xem bản đồ, làm một ví dụ nhỏ để thấy điều khác biệt nhất của các bài toán này: **mỗi kiểu sai có một cái giá riêng**.

*(Ví dụ giả định, số liệu chỉ để minh họa.)* Một công ty cho 100 người vay. Người trả đủ thì công ty lãi **1 triệu**. Người không trả thì công ty mất **10 triệu**. Trong 100 người có 3 người sẽ không trả.

- **Model A** nói "ai cũng trả", nên công ty cho cả 100 người vay.
- **Model B** đánh dấu 10 người là đáng ngờ và từ chối họ. Trong 10 người đó có 2 người thật sự sẽ không trả, còn 8 người bị từ chối oan.

| | Model A | Model B |
|---|---:|---:|
| Người trả đủ được vay | 97 | 89 |
| Người không trả được vay | 3 | 1 |
| Người không trả bị từ chối | 0 | 2 |
| Đoán đúng (accuracy) | **97%** | 91% |
| Lãi từ người trả đủ | 97 triệu | 89 triệu |
| Mất vì người không trả | 30 triệu | 10 triệu |
| Còn lại | 67 triệu | **79 triệu** |

Model B đúng $89+2=91$ người, ít hơn model A, nhưng kiếm được nhiều hơn 12 triệu. Đó là đáp án cho câu đoán thứ hai.

Lý do: từ chối oan một người chỉ mất 1 triệu tiền lãi, còn cho vay nhầm một người không trả thì mất 10 triệu. **Accuracy** đếm hai kiểu sai đó như nhau, nên nó không nhìn thấy sự khác biệt.

Từ đây tính được luôn nên từ chối ai. Xét hai người:

- Người có 5% khả năng không trả: trung bình mất $5\%\times10=0{,}5$ triệu, lãi $95\%\times1=0{,}95$ triệu. Nên cho vay.
- Người có 20% khả năng không trả: trung bình mất 2 triệu, lãi 0,8 triệu. Nên từ chối.

Ranh giới nằm giữa hai người này. Gọi $p$ là khả năng không trả, thì chỉ nên từ chối khi phần mất $10p$ lớn hơn phần lãi $1-p$:

$$
10p>1-p\quad\Longleftrightarrow\quad p>\tfrac{1}{11}\approx9{,}1\%.
$$

Vậy model không cần trả lời "có" hay "không". Nó cần trả ra một **xác suất**, rồi người ta mới đặt ngưỡng theo tiền.

## 4. Bốn nhóm bài toán

Hai việc đầu trong khảo sát, tối ưu quy trình và an ninh mạng, thì ngành nào cũng có. Bản đồ dưới đây chỉ gồm những bài toán riêng của ngành tài chính.

**Nhóm 1. Đoán thị trường.** Đây là nhóm mọi người hay nghĩ tới.

| Bài toán | Ai cần | Cần đoán gì | Học ở bài |
|---|---|---|---|
| Dự báo giá | Quỹ, nhà đầu tư | Mai lên hay xuống, bao nhiêu | G4, G9 |
| Dự báo độ dao động | Quỹ, công ty chứng khoán | Mai sẽ êm hay động | G5 |
| Kiểm tra chiến lược | Ai muốn mua bán theo quy tắc | Quy tắc này có thật sự tốt không | G6 |
| Chia tiền và đo rủi ro | Quỹ, ngân hàng | Ngày xấu thì mất tới đâu | G7, G8 |
| Đặt lệnh lớn | Quỹ, công ty chứng khoán | Lệnh của mình làm giá chạy bao nhiêu | G13 |

**Nhóm 2. Hiểu khách hàng.** Giống nhất với công việc data ở các ngành khác.

| Bài toán | Ai cần | Cần đoán gì | Học ở bài |
|---|---|---|---|
| Chấm điểm tín dụng | Ngân hàng, công ty cho vay | Người này có trả nợ không | G10 |
| Khách sắp rời đi, gợi ý sản phẩm | App ngân hàng, chứng khoán | Ai sắp bỏ app, ai cần gì | G14 |

**Nhóm 3. Bắt kẻ gian.** Gian lận thẻ, lừa chuyển tiền, rửa tiền, thao túng giá cổ phiếu. Học ở bài G11.

**Nhóm 4. Đọc văn bản.** Báo cáo tài chính dài cả trăm trang, tin tức, văn bản luật. Học ở bài G12.

Danh sách đủ mười lăm bài ở [mục lục](../muc-luc.md).

## 5. Bốn đề bài có thật

Cách nhanh nhất để hiểu một bài toán là xem người ta ra đề và chấm điểm ra sao. Bốn cuộc thi sau đều do công ty hoặc tổ chức thật mở trên Kaggle, và đề bài vẫn còn trên mạng:

| Cuộc thi | Cần đoán | Chấm bằng |
|---|---|---|
| Home Credit, 2018 | Khách có trả được nợ không | ROC AUC |
| IEEE-CIS Fraud, 2019 | Giao dịch có gian lận không | ROC AUC |
| Optiver, 2021 | Độ dao động trong 10 phút tới | RMSPE |
| Sở giao dịch Nhật Bản (JPX), 2022 | Xếp hạng khoảng 2.000 cổ phiếu | Sharpe |

Ba thước đo này đọc như sau:

- **ROC AUC:** lấy ngẫu nhiên một người không trả và một người trả đủ, model xếp người không trả đáng ngờ hơn trong bao nhiêu phần trăm số lần. Đoán bừa được 0,5. Hoàn hảo là 1.
- **RMSPE:** sai lệch tính theo phần trăm của số thật, bình phương lên, lấy trung bình rồi lấy căn. Đoán 1,1 khi số thật là 1 thì sai 10%.
- **Sharpe:** lãi trung bình chia cho mức dao động. Lãi đều được điểm cao, lãi thất thường bị điểm thấp. [Bài G6](06-backtest.md) có bản đầy đủ, trừ thêm lãi gửi tiết kiệm.

Để ý cách JPX ra đề. Họ không bắt đoán giá ngày mai là bao nhiêu. Họ bắt **xếp hạng**: mua 200 mã đứng đầu, bán khống 200 mã đứng cuối, rồi xem lãi bao nhiêu. *(**Bán khống** là mượn cổ phiếu để bán trước, chờ giá giảm rồi mua lại trả. Ở Việt Nam chưa làm được với cổ phiếu, xem bài G6.)* Đề này hỏi "mã nào hơn mã nào", không hỏi "giá bao nhiêu".

## 6. Khác nhau về độ khó

So kết quả tốt nhất của hai cuộc thi đầu với một thí nghiệm của repo:

| Bài toán | Kết quả | Cách đoán đơn giản nhất thì được |
|---|---:|---:|
| Khách có trả nợ không (giải nhất) | AUC 0,806 | 0,5 |
| Giao dịch có gian lận không (giải nhất) | AUC 0,946 | 0,5 |
| Mai VN-Index lên hay xuống, từ 2021 (bài G4) | đúng 52,7% | 55,1% nếu ngày nào cũng đoán "lên" |

*(Hàng cuối dùng thước đo khác và một model đơn giản, nên chỉ để cảm nhận, không so ngang được.)*

Hai bài đầu, model hơn hẳn đoán bừa. Bài cuối, model còn thua cách đoán lười nhất.

Có nhiều lý do. Một lý do đáng nhớ là **đối tượng được dự đoán có phản ứng lại hay không**:

- Người vay tiền không đổi thu nhập hay tuổi tác chỉ vì ngân hàng vừa có model mới. Quy luật tìm thấy hôm nay thường còn dùng được một thời gian.
- Kẻ gian thì có đổi. Model chặn được cách cũ, họ tìm cách mới, nên phải cập nhật liên tục.
- Thị trường thì đổi rất nhanh. Giả sử ai cũng thấy "thứ Hai hay lên". Người ta sẽ mua từ thứ Sáu, giá tăng ngay từ thứ Sáu, và tới thứ Hai không còn gì để tăng nữa. Càng nhiều người dùng một quy luật thì nó càng yếu đi.

## 7. Năm câu hỏi cho mọi bài toán

Từ giờ, gặp bài toán nào trong ngành cũng hỏi đủ năm câu. Thử với bài toán cảnh báo chuyển tiền:

| Câu hỏi | Trả lời cho bài toán cảnh báo chuyển tiền |
|---|---|
| Ai cần? | Ngân hàng, và người sắp bị lừa |
| Dữ liệu gì? | Lịch sử giao dịch, thiết bị, tài khoản nhận |
| Nhãn là gì? | Giao dịch này có phải lừa đảo không. Nhãn thường **tới muộn**, vì phải đợi người bị lừa đi báo |
| Đo bằng gì? | Chặn được bao nhiêu vụ thật, và làm phiền bao nhiêu người vô can |
| Người mới hay sai ở đâu? | Coi giao dịch chưa ai báo là giao dịch sạch |

Thử dùng câu thứ tư với số liệu ở mục 2. $3{,}6:8{,}9\approx40\%$ lượt cảnh báo khiến khách dừng lại. Đừng đọc con số này là "cảnh báo đúng 40%". Có người dừng dù giao dịch bình thường, có người vẫn chuyển dù đang bị lừa. Muốn biết cảnh báo đúng bao nhiêu thì phải có nhãn thật, mà bài báo không cho nhãn đó.

## 8. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026. Hai điều người làm data hay không để ý:*

- **Bán tín hiệu mua bán cổ phiếu cho người khác là hoạt động phải có giấy phép.** Đưa ra báo cáo phân tích kèm khuyến nghị mua, bán, nắm giữ cho nhà đầu tư là tư vấn đầu tư chứng khoán. Năm 2026, một công ty đăng khuyến nghị cổ phiếu trên web khi chưa có giấy phép đã bị phạt 225 triệu đồng. Có model tốt không thay được giấy phép.
- **Dữ liệu khách hàng là dữ liệu cá nhân.** Luật Bảo vệ dữ liệu cá nhân (số 91/2025/QH15) có hiệu lực từ 1/1/2026, trong đó người dùng có quyền được biết, đồng ý, và rút lại sự đồng ý. Mang file khách hàng về máy riêng để thử model là việc nên hỏi bộ phận pháp chế trước.

## 9. Liên hệ với data science

- **Metric phải đi từ tiền ra.** Trước khi chọn AUC hay F1-score, hỏi: sai kiểu này mất bao nhiêu, sai kiểu kia mất bao nhiêu. Ví dụ ở mục 3 áp dụng được cho cả đoán khách rời đi hay lọc hàng lỗi.
- **Baseline đơn giản có khi rất mạnh.** "Ai cũng trả nợ" đúng 97%. "Mai luôn lên" đúng 55%. Báo cáo model mà không kèm baseline thì người nghe không biết nó giỏi hay dở.
- **Chưa có nhãn khác với nhãn bằng 0.** Lẫn hai thứ này là lỗi hay gặp ở mọi bài toán gian lận.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Đoán giá chỉ là một trong nhiều bài toán. Hiểu khách hàng, bắt kẻ gian và đọc văn bản cũng là việc của data scientist trong ngành này.
    2. Mỗi kiểu sai có một cái giá riêng, nên đừng chọn model theo accuracy.
    3. Thị trường phản ứng lại rất nhanh, nên một quy luật vừa tìm được dễ yếu đi.

**Một câu để góp chuyện:** "Người ta khảo sát bên Anh rồi, công ty tài chính dùng AI nhiều nhất là để tối ưu quy trình nội bộ, rồi tới an ninh mạng và bắt gian lận."

## 11. Tự kiểm tra

**Câu 1.** Vẫn ví dụ ở mục 3, nhưng giờ người không trả chỉ làm mất 3 triệu thay vì 10 triệu. Model nào lãi hơn?

??? proof "Đáp án"
    Model A: $97-3\times3=88$ triệu. Model B: $89-1\times3=86$ triệu. Giờ A hơn. Cùng hai model, chỉ đổi giá của cái sai là đổi người thắng.

**Câu 2.** Một người khoe model bắt gian lận đúng 99,9%. Biết cứ 1.000 giao dịch có 1 giao dịch gian lận. Hỏi lại người đó câu gì?

??? proof "Đáp án"
    "Đoán tất cả đều sạch thì được bao nhiêu?" Câu trả lời là 99,9%. Vậy con số đó chưa chứng minh được gì. Hỏi tiếp: trong các vụ gian lận thật, model bắt được mấy phần, và cứ bao nhiêu cảnh báo thì có một vụ thật.

**Câu 3.** Nêu năm câu hỏi ở mục 7, rồi thử trả lời cho bài toán "khách nào sắp bỏ app chứng khoán".

??? proof "Đáp án"
    Ai cần: đội sản phẩm hoặc chăm sóc khách hàng. Dữ liệu: lịch sử mở app, đặt lệnh, nạp rút tiền. Nhãn: phải tự định nghĩa, ví dụ "60 ngày không đăng nhập". Đo bằng: gọi cho 100 người bị model đánh dấu thì giữ lại được nhiều hơn bao nhiêu người, so với 100 người cũng bị đánh dấu mà không gọi. Hay sai: dùng dữ liệu của những ngày **sau** khi khách đã bỏ để đoán khách sắp bỏ.

## 12. Phần thêm cho ai muốn chạy code

```python
def con_lai(nguoi_tot, nguoi_xau, mat=10, lai=1):  # bảng ở mục 3, triệu đồng
    return lai * nguoi_tot - mat * nguoi_xau


print("Model A:", con_lai(97, 3), " Model B:", con_lai(89, 1))
for mat in (3, 6, 10, 20):
    print(
        f"mất {mat} triệu: A {con_lai(97, 3, mat)}, B {con_lai(89, 1, mat)},",
        f"nên từ chối khi khả năng không trả trên {100 / (1 + mat):.1f}%",
    )
```

---

Tiếp theo: [Bài G2. Dữ liệu giá](02-du-lieu-gia.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
