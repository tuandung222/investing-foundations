# B12. Hợp đồng tương lai, quyền chọn, chứng quyền

!!! abstract "Học xong bài này"
    - Hiểu hợp đồng tương lai và quyền chọn qua một chuyện mua bán cà phê và một căn nhà.
    - Tính được vì sao thị trường giảm 3% mà người chơi phái sinh mất hơn một phần sáu tiền cọc.
    - Đọc được một chứng quyền thật, và biết khi nào nó về 0.

    **Thời gian đọc:** khoảng 17 phút. **Cần biết trước:** [bài B5](05-vn-index.md) và mục 9 của [bài B4](04-co-phieu.md).

*Nhắc lại: bài B4 cho thấy vay để mua cổ phiếu thì lãi lỗ đều nhân lên. Bài này nói về những thứ có sẵn đòn bẩy bên trong, thường mạnh hơn nhiều.*

## 1. Một câu hay nghe

> "Đánh phái sinh đi. Có 30 triệu là chơi được, lên hay xuống đều kiếm được tiền."

Cả hai vế đều đúng về mặt kỹ thuật. Câu đó chỉ quên một vế: lên hay xuống cũng đều **mất** được tiền.

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Bạn đặt cọc 20 đồng để cược giá lên, với một hợp đồng trị giá 100 đồng. Giá giảm 10%. Bạn mất bao nhiêu phần trăm tiền cọc?
    2. Giữa năm 2026, một chứng quyền gắn với cổ phiếu FPT được bán ra với giá 1.100 đồng. Tới 24/12/2026, FPT đã giảm nhiều. Chứng quyền đó còn bao nhiêu?

## 2. Hợp đồng tương lai

*(Ví dụ giả định.)* A trồng cà phê, ba tháng nữa thu hoạch 1 tấn. Giá hôm nay 100 triệu một tấn. A sợ lúc đó giá rớt. B có xưởng rang thì ngược lại, sợ giá tăng.

Hai người ký giấy: *ba tháng nữa, A bán cho B 1 tấn, giá 100 triệu, dù giá ngoài chợ là bao nhiêu*.

| Giá ngoài chợ sau ba tháng | Nhờ tờ giấy, A được | Nhờ tờ giấy, B được |
|---:|---:|---:|
| 80 triệu | hơn 20 triệu | kém 20 triệu |
| 100 triệu | 0 | 0 |
| 120 triệu | kém 20 triệu | hơn 20 triệu |

Tờ giấy đó là **hợp đồng tương lai** (*futures*). Với hai người này nó giống bảo hiểm: họ biết trước giá và ngủ ngon. Dùng như vậy gọi là **phòng hộ** (*hedging*).

Để ý hai điều:

- Người này được bao nhiêu thì người kia mất đúng bấy nhiêu. Tờ giấy **không tạo ra** đồng nào.
- Người không có cà phê cũng ký được. Khi đó họ không phòng hộ gì cả, họ đang **cược** giá lên hoặc xuống.

Những sản phẩm có giá trị phụ thuộc vào giá của một thứ khác như vậy gọi chung là **phái sinh** (*derivatives*).

## 3. Tiền cọc

Hai bên phải đặt cọc để khỏi bỏ chạy. Giả sử mỗi bên cọc **20** cho hợp đồng trị giá **100**. Tiền cọc này tên là **ký quỹ** (*margin*). Cẩn thận chữ này: ở [bài B4](04-co-phieu.md), margin là **tiền vay** để mua cổ phiếu. Ở đây margin là **tiền cọc**.

Lãi lỗ tính trên cả 100, còn tiền bạn bỏ ra chỉ là 20. Với người cược giá lên:

| Giá thay đổi | Lãi lỗ | So với tiền cọc 20 |
|---:|---:|---:|
| $+10\%$ | $+10$ | $+50\%$ |
| $+5\%$ | $+5$ | $+25\%$ |
| $-5\%$ | $-5$ | $-25\%$ |
| $-10\%$ | $-10$ | $\mathbf{-50\%}$ |
| $-20\%$ | $-20$ | $-100\%$ |
| $-25\%$ | $-25$ | mất hết cọc, còn nợ thêm 5 |

Giảm 10% là mất **nửa tiền cọc**. Đó là đáp án cho câu đoán thứ nhất. Dòng cuối cho thấy khác biệt lớn với việc mua cổ phiếu: mua cổ phiếu bằng tiền của mình thì tệ nhất là mất hết, còn ở đây có thể mất **nhiều hơn** số đã bỏ ra.

**Đoán đúng mà vẫn lỗ.** Lãi lỗ được tính và trừ **mỗi ngày**. Giả sử luật yêu cầu trong tài khoản luôn có ít nhất 17% giá trị hợp đồng, và bạn có đúng 20:

| Ngày | Giá | Tài khoản còn | Mức phải có | |
|---:|---:|---:|---:|---|
| 0 | 100 | 20 | 17 | ổn |
| 1 | 97 | 17 | 16,5 | ổn |
| 2 | 94 | 14 | 16 | thiếu, phải nạp thêm, không thì hợp đồng bị buộc kết thúc |
| 3 | 104 | | | giá đã lên đúng như bạn đoán |

Nếu ngày 2 không nạp kịp, hợp đồng bị buộc kết thúc ở giá 94. Dân trong nghề gọi là bị **đóng vị thế**, với *vị thế* là hợp đồng bạn đang giữ. Bạn mất 6 đồng, tức 30% tiền cọc, rồi đứng nhìn giá lên 104. Bạn đoán đúng về **đích đến**, và vẫn lỗ vì không trụ được trên **đường đi**.

## 4. Hợp đồng tương lai VN30

Ở Việt Nam, sản phẩm được nhắc nhiều nhất là hợp đồng tương lai chỉ số **VN30**. Khi ai đó nói "đánh phái sinh", thường là cái này. Không ai giao cổ phiếu cho ai, hai bên chỉ tính tiền theo chỉ số.

Một hợp đồng ứng với chỉ số nhân 100.000 đồng. Ngày 24/12/2026, VN30 là 1.661,39 điểm:

| | |
|---|---:|
| Giá trị một hợp đồng | 166,1 triệu |
| Ký quỹ tối thiểu 17% | **28,2 triệu** |
| VN30 giảm 3%, người cược lên mất | 5,0 triệu |
| Tính trên tiền ký quỹ | $-17{,}6\%$ |

Đó là con số "30 triệu là chơi được" trong câu ở mục 1. *(Công ty chứng khoán thường đòi cao hơn mức tối thiểu một chút. Hợp đồng được giao dịch theo giá riêng của nó, hơi lệch so với chỉ số. Bảng trên coi như bằng nhau cho dễ tính.)*

Một ngày giảm 3% có hiếm không? Từ 24/8/2017 tới 24/12/2026, VN30 có **63 phiên** giảm từ 3% trở lên, trung bình cứ khoảng 37 phiên có một lần. Riêng năm 2026 đã có 3 phiên, nặng nhất là ngày 9/3, mất 6,5%. Một phiên như vậy lấy đi gần **bốn phần mười** tiền ký quỹ của người cược lên.

Vế "xuống cũng kiếm được tiền" là thật: bạn có thể đứng ở phía bán, gọi là **short**, và lãi khi chỉ số giảm. Phía cược lên gọi là **long**. Người short cũng chịu đúng các bảng ở trên, chỉ đảo chiều.

## 5. Quyền chọn

Quay lại chuyện mua nhà. *(Ví dụ giả định, tính theo đơn vị cho gọn.)* Căn nhà đang giá 100. Bạn đưa chủ nhà **5** và ký giấy: *trong ba tháng, người đưa tiền có quyền mua căn này với giá 100. Không mua thì mất 5.*

- Nhà lên 130: bạn mua với giá 100, bán 130, trừ 5 đã đưa, lãi **25**.
- Nhà xuống 80: bạn bỏ quyền, chỉ mất **5**.

Bạn vừa mua một **quyền chọn mua** (*call option*). Khoản 5 gọi là **phí quyền chọn** (*premium*). Mức 100 gọi là **giá thực hiện** (*strike*).

![Lãi lỗ lúc đáo hạn của hợp đồng tương lai và quyền chọn mua](../assets/b12-lai-lo.svg)

| Giá lúc đáo hạn | Hợp đồng tương lai | Quyền chọn mua | Quyền chọn, tính trên 5 đã bỏ ra |
|---:|---:|---:|---:|
| 130 | $+30$ | $+25$ | $+500\%$ |
| 110 | $+10$ | $+5$ | $+100\%$ |
| 105 | $+5$ | 0 | hòa |
| 100 | 0 | $-5$ | $-100\%$ |
| 80 | $-20$ | $-5$ | $-100\%$ |

So với hợp đồng tương lai, quyền chọn có một điểm dễ chịu: biết trước số tiền mất tối đa. Đổi lại, nhìn dòng 100: **giá đứng yên cũng mất hết 5**. Muốn hòa, giá phải lên tới 105, và phải lên **trước ngày hết hạn**. Người mua quyền chọn phải đoán đúng cả hướng, độ mạnh, lẫn thời điểm.

Còn người **bán** quyền chọn thì ngược lại: thường xuyên bỏ túi 5 đồng, và thỉnh thoảng mất rất nhiều. Phía này trông đẹp trong những tháng yên ổn, giống hình "chín năm bình thường" ở [bài B3](03-trai-phieu-doanh-nghiep.md).

## 6. Chứng quyền

Thứ gần với quyền chọn nhất mà người bình thường mua được trên sàn Việt Nam là **chứng quyền có bảo đảm** (*covered warrant*, CW). Công ty chứng khoán phát hành, bạn mua như mua cổ phiếu.

Đọc thử một cái có thật, mã **CFPT2617**:

| | |
|---|---|
| Cổ phiếu cơ sở | FPT |
| Thời hạn | 7 tháng, đáo hạn 28/12/2026 |
| Giá bán ra lúc đầu | 1.100 đồng |
| Giá thực hiện (đã điều chỉnh theo cổ tức) | 76.160 đồng |
| Tỷ lệ chuyển đổi (đã điều chỉnh) | 14,2225 chứng quyền ứng với 1 cổ phiếu |

**Người mua lúc đầu cần gì để hòa?** Phải bỏ $1.100\times14{,}2225\approx15.600$ đồng cho phần quyền ứng với một cổ phiếu. Vậy FPT phải lên tới $76.160+15.600\approx$ **91.800 đồng**.

**Chuyện đã xảy ra.** Ngày 24/12/2026, FPT đóng cửa ở 45.500 đồng, thấp hơn giá thực hiện rất xa. Đó cũng là phiên giao dịch cuối của chứng quyền này, và nó còn **100 đồng**, mất **91%** so với giá bán ra. Đó là đáp án cho câu đoán thứ hai. Ngày đáo hạn là 28/12. Tiền thanh toán của chứng quyền tính theo giá đóng cửa bình quân của 5 phiên liền trước đó. Nếu mức bình quân này dưới 76.160 thì ai còn giữ sẽ không nhận được đồng nào.

Trong khi đó, người mua **cổ phiếu** FPT cũng lỗ nặng, nhưng vẫn còn cổ phiếu trong tay và có thể chờ. Chứng quyền thì không chờ được, vì nó có ngày hết hạn.

*(FPT và mã chứng quyền này chỉ để minh họa. Bài này không nói nên mua hay bán.)*

## 7. Hợp đồng hàng hóa

Cũng là hợp đồng tương lai, nhưng gắn với cà phê, dầu, ngô, bạc. Người mua bán ở Việt Nam đi qua thành viên của một Sở giao dịch hàng hóa.

Có một chuyện nên biết trước khi nghĩ "giá thấp nhất cũng chỉ về 0". Ngày **20/4/2020**, giữa đại dịch, hợp đồng dầu thô Mỹ giao tháng 5 đóng cửa ở **âm 37,63 USD** một thùng. Kho chứa gần đầy, ai còn giữ hợp đồng thì sắp phải nhận dầu thật mà không có chỗ để, nên họ **trả tiền** cho người khác lấy giùm. Ở Trung Quốc, một ngân hàng lớn bán sản phẩm gắn với giá dầu đó cho khách cá nhân, sau đó bị phạt 50,5 triệu nhân dân tệ.

## 8. Ai thắng ai thua

Nhìn lại bảng của A và B ở mục 2. Tổng hai cột luôn bằng 0. Cổ phiếu thì khác: công ty làm ra lợi nhuận, nên mọi cổ đông có thể cùng có lãi trong dài hạn. Phái sinh là trò chơi có **tổng bằng 0**, và trừ thêm phí, thuế thì tổng là **âm**.

Vậy lãi từ đâu ra? Từ người đứng phía bên kia. Và phía bên kia có thể là một tổ chức chuyên nghiệp có máy móc nhanh hơn bạn.

Ở Ấn Độ, cơ quan quản lý chứng khoán có thống kê trên khách của 15 công ty môi giới lớn nhất, khoảng 90% số cá nhân chơi phái sinh cổ phiếu. Trong năm tài chính kết thúc tháng 3/2026, **87,7%** bị lỗ. Riêng quyền chọn chiếm 92% tổng số lỗ.

Ở Việt Nam, bạn sẽ nghe câu "95% người chơi phái sinh thua lỗ". Nguồn gần nhất repo này tìm được là một phát biểu được báo đăng năm 2018, không kèm số liệu. **Không thấy** thống kê chính thức nào đứng sau con số đó. Nó có thể gần đúng, nhưng chưa có dữ liệu để nói vậy.

## 9. Bốn câu hỏi cho phái sinh

| Câu hỏi | Trả lời |
|---|---|
| Có được phép không, qua ai? | Hợp đồng tương lai chỉ số và chứng quyền: được, qua công ty chứng khoán. Hợp đồng hàng hóa: qua thành viên của Sở giao dịch hàng hóa |
| Lãi từ đâu ra? | Từ người ở phía bên kia hợp đồng |
| Mất tiền theo cách nào? | Đoán sai, hoặc đoán đúng mà bị đóng vị thế giữa chừng, hoặc hết hạn. Hợp đồng tương lai có thể mất nhiều hơn tiền cọc |
| Cần tiền gấp thì sao? | Đóng vị thế được trong giờ giao dịch, với kết quả lãi lỗ lúc đó |

## 10. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.*

- **Hợp đồng tương lai VN30** và **chứng quyền** được phép, qua công ty chứng khoán có giấy phép tương ứng. Với hợp đồng tương lai trái phiếu chính phủ, cá nhân phải là nhà đầu tư chuyên nghiệp.
- **Thuế** với hợp đồng tương lai, từ 1/7/2026: 0,1% tính trên một nửa số tiền ký quỹ ban đầu, mỗi lần mua, bán hoặc đáo hạn. Với hợp đồng ở mục 4 là khoảng 14.100 đồng mỗi lần. Số nhỏ, nhưng ai vào ra mười lần một ngày thì tính lại, cộng cả phí của công ty chứng khoán.
- **Hợp đồng hàng hóa** được phép qua Sở giao dịch hàng hóa do Bộ Công Thương cấp phép.
- **Chưa được phép:** sàn forex, sàn vàng quốc tế, và các app cho cược giá lên xuống với đòn bẩy vài chục, vài trăm lần mà không có giấy phép ở Việt Nam. Chúng dùng đúng những từ trong bài này (margin, long, short), nên người mới rất dễ nhầm. Riêng sàn "quyền chọn nhị phân" (BO), cho đoán lên xuống trong vài chục giây, đã có vụ bị xử là đánh bạc, xem [bài E4](../e-con-nguoi/04-kenh-trai-phep-va-an-tu.md).

Xem trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md).

## 11. Liên hệ với data science

- **Kết quả phụ thuộc đường đi.** Ví dụ ba ngày ở mục 3 cho thấy cùng một điểm cuối mà kết quả khác nhau. Backtest chỉ dùng giá đầu và giá cuối tháng sẽ không thấy những lần cháy tài khoản ở giữa ([bài G6](../g-bai-toan/06-backtest.md)).
- **Quyền chọn là bài toán về độ dao động.** Giá của một quyền chọn phụ thuộc nhiều vào việc giá sẽ **dao động mạnh cỡ nào**, chứ không chỉ lên hay xuống. Vì vậy bài toán dự báo độ dao động ở [bài G5](../g-bai-toan/05-dao-dong.md) có người trả tiền.
- **Tỷ lệ thắng là thước đo tệ khi lãi lỗ lệch nhau.** Người bán quyền chọn có thể thắng 90% số lần mà vẫn lỗ. Giống accuracy trên dữ liệu mất cân bằng: phải nhân với cái giá của từng kiểu sai.

## 12. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Lãi lỗ tính trên cả giá trị hợp đồng, còn tiền bỏ ra chỉ là tiền cọc.
    2. Đoán đúng hướng chưa đủ. Phải trụ được tới lúc đó, và phải đúng trước ngày hết hạn.
    3. Phái sinh không tạo ra tiền. Lãi của người này là lỗ của người kia, trừ thêm phí.

**Một câu để góp chuyện:** "Một hợp đồng VN30 ký quỹ 28 triệu nhưng đang giữ 166 triệu. Chỉ số rớt 3% là bay gần 18% tiền cọc rồi."

## 13. Tự kiểm tra

**Câu 1.** VN30 ở mức 1.700 điểm, ký quỹ 17%. Bạn cược giá **xuống** một hợp đồng. Chỉ số tăng 2%. Bạn lãi hay lỗ bao nhiêu tiền, và bao nhiêu phần trăm tiền ký quỹ?

??? proof "Đáp án"
    Hợp đồng đáng giá 170 triệu. Chỉ số tăng 2% thì người cược xuống lỗ 3,4 triệu. Ký quỹ là 28,9 triệu, nên mất khoảng 11,8%.

**Câu 2.** Bạn mua quyền mua một cổ phiếu với giá thực hiện 50, phí 4. Lúc đáo hạn cổ phiếu giá 52. Bạn đoán đúng là nó tăng. Lãi hay lỗ?

??? proof "Đáp án"
    Lỗ 2. Quyền chọn đem về $52-50=2$, trừ phí 4. Phải lên trên 54 mới có lãi.

**Câu 3.** Hai người cùng nghĩ VN30 sẽ tăng trong ba tháng. Người A mua ETF VN30 bằng 30 triệu. Người B dùng 30 triệu để ký quỹ một hợp đồng tương lai. Tháng đầu chỉ số giảm 15%, hai tháng sau tăng mạnh. Chuyện gì xảy ra với mỗi người?

??? proof "Đáp án"
    A lỗ 4,5 triệu trên giấy, giữ tiếp và được hưởng đợt tăng. Còn B, với VN30 ở 1.661 điểm, chỉ cần chỉ số giảm khoảng 1,3% là tài khoản đã xuống dưới mức 17% phải có. Không nạp thêm thì B bị đóng vị thế từ rất sớm, và không còn gì để hưởng đợt tăng. Nạp thêm để giữ thì hết tháng đầu B lỗ khoảng 25 triệu trên 30 triệu ban đầu.

## 14. Phần thêm cho ai muốn chạy code

```python
def hop_dong(diem, thay_doi, ky_quy=0.17):
    """Một hợp đồng tương lai VN30, cược giá lên. Đơn vị: triệu đồng."""
    gia_tri = diem * 0.1
    lai_lo = gia_tri * thay_doi
    return gia_tri, gia_tri * ky_quy, lai_lo, lai_lo / (gia_tri * ky_quy)


for thay_doi in (0.03, -0.03, -0.065, -0.17):
    gia_tri, coc, lai_lo, phan = hop_dong(1661.39, thay_doi)
    print(f"VN30 {thay_doi:+.1%}: {lai_lo:+.1f} triệu, bằng {phan:+.0%} tiền ký quỹ {coc:.1f}")


def quyen_chon_mua(gia, thuc_hien=100, phi=5):
    return max(gia - thuc_hien, 0) - phi


print("quyền chọn:", [quyen_chon_mua(gia) for gia in (130, 110, 105, 100, 80)])
print("chứng quyền hòa vốn khi FPT ở", round(76_160 + 1_100 * 14.2225))
```

---

Tiếp theo: [Bài B13. Hưu trí tự nguyện và bảo hiểm liên kết đầu tư](13-huu-tri-bao-hiem.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
