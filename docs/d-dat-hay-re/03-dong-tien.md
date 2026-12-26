# D3. Định giá bằng dòng tiền

!!! abstract "Học xong bài này"
    - Hiểu câu "giá trị của một công ty là tổng tiền nó làm ra trong tương lai, đổi về hôm nay".
    - Tự định giá được một quán cà phê bằng máy tính bấm tay.
    - Hiểu vì sao đổi một giả định nhỏ là "giá trị" nhảy lên gấp rưỡi.
    - Biết đọc con số "giá mục tiêu" trong báo cáo phân tích.

    **Phần D:** bài 3 trong 6. **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài A3](../a-nen-tang/03-gia-tri-hien-tai.md) và [bài B4](../b-cac-kenh/04-co-phieu.md).

*Nhắc lại: bài A3 đổi tiền của tương lai về hôm nay bằng phép chia. Nhận 107 triệu sau một năm, lãi suất 7%, thì hôm nay đáng giá 107 : 1,07 = 100 triệu. Bài này chỉ dùng đúng phép chia đó, lặp lại nhiều lần.*

## 1. Một câu hay nghe

> "Bên phân tích định giá mã này 95.000 mà giờ có 70.000, còn rẻ chán."

Con số 95.000 đó ở đâu ra? Thường là từ một file Excel làm đúng những việc trong bài này.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Có người trả bạn 10 triệu mỗi năm, mãi mãi. Bạn đòi lãi 10% một năm. Hôm nay bạn trả bao nhiêu để mua quyền nhận số tiền đó: 100 triệu, 500 triệu, hay vô hạn?
    2. Định giá một quán cà phê. Đổi mức lãi bạn đòi từ 12% xuống 10%, còn lại giữ nguyên. Giá trị tăng khoảng bao nhiêu: 2%, 10% hay 30%?

## 2. Tiền nhận mãi mãi

Nhận 10 triệu mỗi năm, không bao giờ hết. Cộng lại thì vô hạn, nhưng tiền càng xa càng ít giá trị:

| Nhận sau | Chia cho | Đáng giá hôm nay |
|---:|---:|---:|
| 1 năm | $1{,}1$ | 9,1 triệu |
| 10 năm | $1{,}1^{10}\approx2{,}59$ | 3,9 triệu |
| 50 năm | $1{,}1^{50}\approx117$ | 0,09 triệu |

Cộng hết mọi dòng lại thì được đúng **100 triệu**. Có một cách kiểm tra nhanh hơn: gửi 100 triệu vào nơi trả lãi 10%, mỗi năm rút 10 triệu tiền lãi, gốc còn nguyên. Rút được mãi mãi. Vậy hai thứ này đáng giá như nhau:

$$
\text{giá trị}=\frac{\text{tiền nhận mỗi năm}}{\text{lãi suất}}=\frac{10}{0{,}10}=100\text{ triệu}.
$$

Đó là đáp án cho câu đoán thứ nhất.

## 3. Tiền nhận tăng dần

Giờ số tiền không đứng yên: năm đầu 10 triệu, sau đó mỗi năm nhiều hơn năm trước 3%. Công thức chỉ đổi mẫu số:

$$
\text{giá trị}=\frac{\text{tiền nhận năm đầu}}{\text{lãi suất}-\text{mức tăng}}=\frac{10}{0{,}10-0{,}03}\approx143\text{ triệu}.
$$

| Mức tăng mỗi năm | 0% | 3% | 5% | 8% |
|---|---:|---:|---:|---:|
| Giá trị hôm nay | 100 triệu | 143 triệu | 200 triệu | 500 triệu |

Nhìn hai cột cuối. Mức tăng từ 5% lên 8%, nghe không khác mấy, mà giá trị gấp hai lần rưỡi. Vì khi mức tăng tới gần lãi suất, mẫu số tiến về 0.

*(Công thức này chỉ dùng được khi mức tăng thấp hơn lãi suất. Không công ty nào tăng 8% mãi mãi được, vì khi đó nó sẽ lớn hơn cả nền kinh tế.)*

## 4. Định giá một quán cà phê

*(Ví dụ giả định.)* Một quán cà phê năm tới sẽ dư ra **100 triệu tiền mặt**, sau khi đã trả mọi chi phí và mua sắm máy móc. Số tiền dư này gọi là **dòng tiền tự do** (*free cash flow*). Ta giả định thêm ba điều:

1. Trong năm năm đầu, mỗi năm tiền dư tăng **10%**.
2. Từ năm thứ sáu trở đi, chỉ tăng **3%** một năm, mãi mãi.
3. Bạn đòi lãi **12%** một năm. Cao hơn gửi tiết kiệm, vì quán có thể ế.

**Bước 1.** Đổi tiền của năm năm đầu về hôm nay. Năm thứ $k$ thì chia cho $1{,}12^k$:

| Năm | Tiền dư (triệu) | Đổi về hôm nay (triệu) |
|---:|---:|---:|
| 1 | 100 | 89 |
| 2 | 110 | 88 |
| 3 | 121 | 86 |
| 4 | 133 | 85 |
| 5 | 146 | 83 |
| **Cộng** | | **431** |

**Bước 2.** Tính phần từ năm thứ sáu trở đi. Năm thứ sáu quán dư $146{,}4\times1{,}03\approx151$ triệu, rồi tăng 3% mãi mãi. Dùng công thức ở mục 3:

$$
\frac{151}{0{,}12-0{,}03}\approx1.676\text{ triệu}.
$$

Đây là giá trị tính **ở cuối năm thứ năm**. Đổi về hôm nay: $1.676:1{,}12^5\approx951$ triệu.

**Bước 3.** Cộng lại: $431+951=1.382$ triệu, tức gần **1,4 tỷ**.

Cách làm này tên là **chiết khấu dòng tiền** (*discounted cash flow*, DCF). "Chiết khấu" ở đây chỉ là đổi tiền tương lai về hôm nay.

## 5. Phần nằm ngoài năm năm

![Phần lớn giá trị của quán nằm ở những năm sau năm thứ năm](../assets/d3-quan-ca-phe.svg)

*Ba thanh khác nhau ở mức tăng trong năm năm đầu. Sau đó đều tăng 3%.*

Trong 1.382 triệu có 951 triệu đến từ năm thứ sáu trở đi, khoảng **69%**. Tức là hơn hai phần ba giá trị nằm ở quãng thời gian mà không ai nhìn rõ.

## 6. Đổi giả định

Giữ nguyên quán cà phê, chỉ đổi hai con số: lãi bạn đòi, và mức tăng sau năm thứ năm.

| Lãi bạn đòi | Sau đó tăng 3% | Sau đó tăng 5% |
|---:|---:|---:|
| 10% | 1.792 triệu | 2.364 triệu |
| 12% | **1.382 triệu** | 1.677 triệu |
| 14% | 1.121 triệu | 1.296 triệu |

Từ 12% xuống 10%, giá trị tăng $1.792:1.382-1\approx$ **30%**. Đó là đáp án cho câu đoán thứ hai. Còn ô cao nhất gấp hơn **hai lần** ô thấp nhất, trong khi chưa con số nào nghe vô lý.

Vì vậy một báo cáo ghi "giá trị hợp lý 95.000 đồng" mà không ghi khoảng thì đang giấu phần quan trọng nhất. Thử cho máy bốc thăm các giả định trong khoảng hợp lý (tăng 5% tới 15%, lãi đòi 10% tới 14%, về sau tăng 2% tới 4%), làm 100.000 lần. Trong mười lần có tám lần giá trị nằm từ **1,1 tới 1,8 tỷ**. Nói "quán đáng giá khoảng 1,1 tới 1,8 tỷ" thật thà hơn nhiều so với "1.382 triệu".

## 7. Đọc ngược từ giá

Có một cách dùng DCF ít bị tự lừa hơn: thay vì hỏi "đáng giá bao nhiêu", hỏi **"giá này đang tin vào điều gì"**.

Chủ quán rao bán 1 tỷ. Ở mục 5, thanh trên cùng cho biết: nếu tiền dư đứng yên năm năm rồi mới tăng 3%, quán đáng giá khoảng 1.010 triệu. Vậy giá 1 tỷ đang giả định quán **gần như không lớn thêm** trong năm năm. Bạn chỉ cần trả lời một câu: quán này có làm tốt hơn thế không?

Nếu quán được rao 2,4 tỷ, giá đó tương ứng với việc tăng 10% mỗi năm trong năm năm, sau đó 5% mãi mãi, và người mua chỉ đòi lãi 10%. Lúc này câu hỏi khó trả lời "có" hơn nhiều.

## 8. Giá mục tiêu trong báo cáo phân tích

Khi đọc "giá mục tiêu 95.000 đồng", tìm bốn thứ sau trong báo cáo:

| Tìm | Vì sao |
|---|---|
| Lãi họ đòi (thường ghi là **WACC** hoặc "suất chiết khấu") | Hạ xuống 2 điểm phần trăm là giá trị có thể tăng 20% tới 40%, như bảng ở mục 6 |
| Mức tăng dài hạn (*terminal growth*) | Trên 5% là phải hỏi lại |
| Phần giá trị nằm sau năm dự báo cuối | Thường chiếm phần lớn |
| Bảng độ nhạy | Giống bảng ở mục 6. Báo cáo tốt luôn có |

**WACC** (*weighted average cost of capital*) là mức lãi trung bình mà công ty phải trả cho người góp vốn và người cho vay. Ở đây chỉ cần nhớ nó giữ vai trò của con số 12% ở mục 4.

Ngoài ra, công ty chứng khoán có khi vừa viết báo cáo, vừa có quan hệ làm ăn với công ty được phân tích. Phần công bố ở cuối báo cáo thường ghi chuyện này.

## 9. Nơi cách này không dùng được

- **Vàng, bitcoin:** không trả tiền cho người giữ, nên không có gì để cộng. Giá của chúng chỉ dựa vào việc người khác sẵn sàng trả bao nhiêu. Điều đó không có nghĩa là giá bằng 0, mà là phương pháp này không nói được gì về chúng.
- **Ngân hàng:** tiền ra vào mỗi ngày chính là hàng hóa của họ, nên rất khó tách ra "tiền dư". Người ta hay dùng P/B, ở [bài D2](02-pe-pb-roe.md).
- **Công ty non trẻ đang lỗ:** gần như toàn bộ giá trị nằm ở tương lai xa, nên kết quả gần như là đoán.

**Liên hệ với lãi suất.** Lãi suất ngoài thị trường tăng thì mức lãi người ta đòi cũng tăng, và mọi giá trị trong bảng ở mục 6 đi từ hàng trên xuống hàng dưới. Đây là lý do phía sau câu "Fed tăng lãi suất thì chứng khoán giảm" ở [bài C5](../c-thi-truong/05-lai-suat-fed.md).

## 10. Liên hệ với data science

- **DCF là một model có đầu vào do người chọn.** Công thức luôn đúng, còn kết quả đúng hay không là do đầu vào. Khi một báo cáo cho ra đúng con số mà người viết muốn, hãy nhìn các giả định.
- **Bảng ở mục 6 là phân tích độ nhạy** (*sensitivity analysis*). Kết quả đổi mạnh theo một tham số mà ta không đo được chính xác, thì phải báo cáo một khoảng.
- **Đọc ngược từ giá giống bài toán ngược.** Biết đầu ra là giá, tìm đầu vào là kỳ vọng. Làm vậy tránh được việc chỉnh giả định cho tới khi ra số đẹp.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Giá trị của một tài sản sinh ra tiền là tổng số tiền tương lai, mỗi khoản đều đổi về hôm nay.
    2. Phần lớn giá trị nằm ở những năm xa, nên đổi giả định một chút là kết quả đổi rất nhiều.
    3. Dùng ngược thì chắc hơn: hỏi xem giá hiện tại đang giả định điều gì.

**Một câu để góp chuyện:** "Giá mục tiêu 95.000 đó dùng suất chiết khấu bao nhiêu? Hạ hai điểm phần trăm là ra con số cao hơn 20% tới 40% rồi."

## 12. Tự kiểm tra

**Câu 1.** Một căn phòng cho thuê dư ra 60 triệu mỗi năm sau mọi chi phí, coi như mãi mãi không đổi. Bạn đòi lãi 8%. Phòng đáng giá bao nhiêu với bạn?

??? proof "Đáp án"
    $60:0{,}08=750$ triệu. Nếu chủ nhà rao 1,5 tỷ, thì hoặc họ tin tiền thuê sẽ tăng, hoặc tin giá nhà tăng, hoặc chấp nhận lãi 4%.

**Câu 2.** Vẫn căn phòng đó, nhưng tiền thuê tăng 3% mỗi năm. Giá trị thành bao nhiêu?

??? proof "Đáp án"
    $60:(0{,}08-0{,}03)=1.200$ triệu. Chỉ thêm 3% mà giá trị tăng 60%.

**Câu 3.** Báo cáo A định giá một cổ phiếu 95.000 đồng, báo cáo B định giá 60.000 đồng, cùng ngày, cùng dùng DCF. Có phải một bên tính sai?

??? proof "Đáp án"
    Không nhất thiết. Bảng ở mục 6 cho thấy các giả định đều nghe được mà kết quả chênh hơn hai lần. So hai báo cáo bằng cách đặt suất chiết khấu và mức tăng của họ cạnh nhau.

## 13. Phần thêm cho ai muốn chạy code

```python
def quan_ca_phe(tang, lai_doi, ve_sau, tien=100):
    dong_tien = [tien * (1 + tang) ** k for k in range(5)]
    nam_nam = sum(c / (1 + lai_doi) ** (k + 1) for k, c in enumerate(dong_tien))
    phan_sau = dong_tien[-1] * (1 + ve_sau) / (lai_doi - ve_sau) / (1 + lai_doi) ** 5
    return nam_nam, phan_sau


a, b = quan_ca_phe(0.10, 0.12, 0.03)
print(f"năm năm đầu {a:.0f}, về sau {b:.0f}, tổng {a + b:.0f} triệu")
for lai in (0.10, 0.12, 0.14):
    print(f"đòi {lai:.0%}:", [round(sum(quan_ca_phe(0.10, lai, s))) for s in (0.03, 0.05)])
```

Thử tìm mức tăng `tang` để tổng bằng đúng 1.000 triệu. Đó là bài toán đọc ngược ở mục 7.

---

Tiếp theo: [Bài D4. Phân tích kỹ thuật](04-phan-tich-ky-thuat.md). Repo này để học, không phải lời khuyên mua bán.
