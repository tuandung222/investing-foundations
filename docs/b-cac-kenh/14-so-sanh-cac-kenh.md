# B14. So sánh tất cả các kênh

!!! abstract "Học xong bài này"
    - Nhìn sáu kênh cạnh nhau qua năm năm, và thấy vì sao "kênh tốt nhất" mỗi năm một khác.
    - Nhận ra bốn cách một bảng so sánh có thể đánh lừa bạn, dù mọi con số đều đúng.
    - Có một bảng tra nhanh cho mọi kênh trong phần B.

    **Thời gian đọc:** khoảng 16 phút. **Cần biết trước:** [bài 0](../index.md) và [bài A4](../a-nen-tang/04-rui-ro.md). Đọc sau các bài khác của phần B thì dễ hơn, nhưng không bắt buộc.

*Nhắc lại: bài 0 hỏi "100 triệu đầu năm 2026 bỏ vào đâu". Bài này trả lời lại câu đó với năm năm thay vì một năm.*

## 1. Một câu hay nghe

> "Học một hồi rồi, thế cuối cùng kênh nào tốt nhất?"

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Trong năm năm từ 2022 tới 2026, có mấy kênh khác nhau từng đứng đầu bảng?
    2. Cuối năm 2021 bỏ 100 triệu vào cổ phiếu theo VN-Index, và 100 triệu vào tiết kiệm. Tới 24/12/2026 bên nào hơn?

## 2. Năm năm, sáu kênh

Mỗi ô là lãi hoặc lỗ nếu mua cuối năm trước và bán cuối năm đó, tính bằng **tiền Việt**. Số in đậm là kênh đứng đầu năm đó.

| | 2022 | 2023 | 2024 | 2025 | 2026, tới 24/12 | Giữ cả năm năm |
|---|---:|---:|---:|---:|---:|---:|
| Tiết kiệm 12 tháng | $+5{,}5\%$ | $+7{,}4\%$ | $+4{,}8\%$ | $+4{,}6\%$ | $+5{,}2\%$ | $+31\%$ |
| Cổ phiếu, theo VN-Index | $-33\%$ | $+12\%$ | $+12\%$ | $+41\%$ | $-12\%$ | $+5\%$ |
| Vàng miếng SJC | $\mathbf{+7{,}1\%}$ | $+6{,}0\%$ | $+11\%$ | $\mathbf{+79\%}$ | $-14\%$ | $\mathbf{+113\%}$ |
| USD tiền mặt | $+2{,}0\%$ | $+1{,}3\%$ | $+3{,}3\%$ | $+1{,}9\%$ | $-2{,}4\%$ | $+12\%$ |
| Cổ phiếu Mỹ, quỹ SPY | $-17\%$ | $+28\%$ | $+29\%$ | $+20\%$ | $\mathbf{+7{,}1\%}$ | $+87\%$ |
| Bitcoin | $-64\%$ | $\mathbf{+159\%}$ | $\mathbf{+128\%}$ | $-4{,}5\%$ | $-48\%$ | $+14\%$ |

Cách tính, để bạn biết con số nào nên tin tới đâu:

- **Tiết kiệm:** lãi suất 12 tháng của Vietcombank vào tháng 1 mỗi năm, tới hạn thì gửi lại cả gốc lẫn lãi. Ngân hàng khác trả khác.
- **Vàng, USD, và các kênh tính bằng USD:** mua theo giá bán ra, bán theo giá mua vào. Chênh lệch mua bán đã trừ.
- **Đừng nhân năm cột lại để ra cột cuối.** Mỗi cột năm coi như mua đầu năm rồi bán cuối năm, nên trừ chênh lệch mua bán năm lần. Giữ suốt năm năm thì chỉ trừ một lần. Với vàng SJC, nhân năm cột lại chỉ được khoảng $+94\%$, thay vì $+113\%$.
- **VN-Index chưa gồm cổ tức.** Quỹ E1VFVN30, có nhận cổ tức và đã trừ phí, lãi khoảng 18% sau năm năm.
- **Cổ phiếu Mỹ chỉ để so sánh.** Con số đã gồm cổ tức, chưa trừ thuế và phí. Cá nhân ở Việt Nam chưa được tự mua trực tiếp ([bài B9](09-ngoai-te-co-phieu-nuoc-ngoai.md)).

Đáp án cho hai câu đoán:

1. **Ba kênh** từng đứng đầu: vàng (2022, 2025), bitcoin (2023, 2024), cổ phiếu Mỹ (2026).
2. **Tiết kiệm hơn**, 31% so với 5%. Tính cả cổ tức thì cổ phiếu vẫn thua. Kết quả này không chứng minh cổ phiếu dở: năm năm chưa phải là dài, và cuối 2021 là lúc VN-Index đang ở gần đỉnh. Nó chỉ cho thấy câu "để lâu thì cổ phiếu luôn hơn" không đúng với mọi đoạn năm năm.

## 3. Người đứng đầu năm nay và năm sau

Nhìn lại bảng, theo dõi kênh đứng đầu rồi xem năm kế tiếp nó đứng thứ mấy trong sáu kênh:

| Đứng đầu năm | Kênh | Năm sau đứng thứ |
|---|---|---:|
| 2022 | Vàng SJC | 5 |
| 2023 | Bitcoin | 1 |
| 2024 | Bitcoin | 6 |
| 2025 | Vàng SJC | 5 |

Bốn lần thì ba lần rơi xuống hạng 5 hoặc 6, một lần đứng đầu tiếp. Bốn lần là quá ít để rút ra quy luật, kể cả quy luật ngược lại kiểu "cứ mua kênh đang tệ nhất". Bốn lần đó chỉ đủ để thấy một điều: **đứng đầu năm nay không bảo đảm năm sau còn đứng đầu**.

Chuyện này có hại thật. Kênh vừa thắng lớn là kênh được bàn nhiều nhất ở bàn ăn trưa. Ai mua vàng SJC cuối 2025 vì "năm nay lãi 79%" thì tới 24/12/2026 đang lỗ 14%.

## 4. Lãi và dao động

Lãi mới là một nửa câu chuyện. Nửa kia: đường đi có gập ghềnh không?

| Từ 12/2021 tới 24/12/2026 | Lãi trung bình một năm | Dao động một năm | Năm tệ nhất | Năm tốt nhất |
|---|---:|---:|---:|---:|
| VN-Index | $+1{,}0\%$ | 19% | $-33\%$ | $+41\%$ |
| Vàng thế giới, tính bằng USD | $+14{,}8\%$ | 17% | $-16\%$ | $+64\%$ |
| Bitcoin, tính bằng USD | $+0{,}3\%$ | 55% | $-64\%$ | $+156\%$ |

*(Lãi ở đây là mức tăng kép mỗi năm, CAGR của [bài A2](../a-nen-tang/02-lai-kep.md), không phải trung bình cộng. Vì vậy VN-Index là 1,0% chứ không phải mốc 4% của [bài A4](../a-nen-tang/04-rui-ro.md). Dao động là độ lệch chuẩn của lãi từng tháng nhân với $\sqrt{12}$ để quy ra một năm, nên cũng lớn hơn con số theo tháng ở bài A4.)*

![Lãi trung bình mỗi năm và dao động của bốn kênh từ cuối 2021 tới cuối 2026](../assets/b14-lai-va-dao-dong.svg)

Sách thường viết: chịu dao động nhiều hơn thì **kỳ vọng** lãi nhiều hơn. Hình này không đi theo đường đó. Bitcoin dao động gần gấp ba VN-Index mà lãi không hơn. Vàng dao động ít hơn mà lãi vượt xa.

Sách không sai. "Kỳ vọng" nói về trung bình của rất nhiều tương lai có thể xảy ra. Còn đây chỉ là **một** đoạn năm năm đã xảy ra. Chịu rủi ro thì **có cơ hội** lãi cao hơn, không phải **được trả** lãi cao hơn. Nếu chắc chắn được trả thì đâu còn là rủi ro.

## 5. Bốn cái bẫy khi so sánh

**Bẫy 1: chọn điểm bắt đầu.** Cùng một ngày kết thúc là 24/12/2026, chỉ đổi ngày mua:

| Mua vào cuối năm | Bitcoin | VN-Index | Tiết kiệm |
|---|---:|---:|---:|
| 2021 | $+14\%$ | $+5\%$ | $+31\%$ |
| 2022 | $\mathbf{+208\%}$ | $+56\%$ | $+24\%$ |
| 2023 | $+17\%$ | $+39\%$ | $+15\%$ |
| 2024 | $\mathbf{-49\%}$ | $+24\%$ | $+10\%$ |

Người bán khóa học bitcoin sẽ chọn dòng 2022. Người ghét bitcoin chọn dòng 2024. Cả hai đều nói đúng số liệu. Thấy một con số "lãi X% từ năm Y", hãy hỏi: sao lại bắt đầu từ năm Y?

**Bẫy 2: quên chi phí và đơn vị tiền.** Vàng thế giới năm 2026 tính bằng USD và vàng SJC tính bằng tiền Việt là hai con số khác nhau, vì có tỷ giá, có phần chênh trong nước, có chênh lệch mua bán. So kênh này trước phí với kênh kia sau phí là không công bằng.

**Bẫy 3: tưởng không có giá hằng ngày là không dao động.** *(Ví dụ giả định.)* Hai người cùng giữ một tài sản. Người thứ nhất xem giá mỗi tháng:

$$100 \to 70 \to 85 \to 60 \to 95 \to 102$$

Người thứ hai chỉ hỏi giá lúc đầu và lúc cuối: $100\to102$. Người này kể rằng "kênh này êm lắm, lãi đều". Tài sản thì vẫn là một.

Nhà đất, trái phiếu doanh nghiệp ít giao dịch, và hợp đồng bảo hiểm trông êm một phần vì vậy: không ai báo giá mỗi ngày cho bạn thấy. Vì thế bảng ở mục 4 **không có** nhà đất và trái phiếu. Không tìm được chuỗi giá đủ tin để tính, nên repo này để trống thay vì điền một con số trông có vẻ êm.

**Bẫy 4: chỉ thấy những kẻ còn sống.** Bảng có bitcoin mà không có hàng triệu đồng coin đã chết ([bài B11](11-ethereum-stablecoin.md)). Có quỹ SPY mà không có thị trường nào từng đóng cửa. Kênh được đem ra so sánh thường là kênh đã sống đủ lâu để có số liệu.

## 6. Bảng tra nhanh

Ba trong bốn câu hỏi của [bài 0](../index.md), cho từng kênh trong phần B. Câu còn lại, có được phép không, nằm ở mục 8.

| Kênh | Lãi từ đâu ra | Mất tiền theo cách nào | Cần tiền gấp |
|---|---|---|---|
| [Tiết kiệm](01-tiet-kiem.md) | Ngân hàng cho vay lại | Lạm phát ăn dần | Rút được, mất phần lớn lãi |
| [Trái phiếu chính phủ](02-trai-phieu-chinh-phu.md) | Nhà nước trả lãi | Bán trước hạn khi lãi suất đã tăng | Phải bán lại theo giá thị trường, có thể lỗ |
| [Trái phiếu doanh nghiệp](03-trai-phieu-doanh-nghiep.md) | Công ty trả lãi | Công ty chậm hoặc không trả được | Có khi không ai mua lại |
| [Cổ phiếu](04-co-phieu.md) | Lợi nhuận công ty | Công ty kém đi, hoặc mua quá đắt | Nhanh, theo giá hôm đó |
| [Quỹ mở, ETF](06-quy-mo-etf.md) | Cả rổ công ty | Cả thị trường giảm, phí ăn dần | ETF: như cổ phiếu. Quỹ mở: chờ ngày khớp lệnh, thường vài ngày làm việc |
| [Vàng](07-vang.md) | Người sau trả cao hơn | Chênh lệch mua bán, giá đứng yên nhiều năm | Nhanh, nhưng chịu chênh lệch |
| [Bất động sản](08-bat-dong-san.md) | Tiền thuê, giá tăng | Vay quá sức, giấy tờ có vấn đề | Chậm, tính bằng tháng |
| [USD](09-ngoai-te-co-phieu-nuoc-ngoai.md) | Tỷ giá | Tỷ giá đi ngang, không có lãi gửi | Nhanh, ở nơi được phép đổi |
| [Bitcoin](10-bitcoin.md) | Người sau trả cao hơn | Giá sập, mất khóa, sàn sập | Chưa có nơi nào trong nước được phép nhận lệnh, và lúc cần bán giá có thể đang rất thấp |
| [Crypto khác](11-ethereum-stablecoin.md) | Tùy từng đồng | Như bitcoin, cộng thêm dự án chết | Như bitcoin, và có đồng không ai mua |
| [Phái sinh](12-phai-sinh.md) | Người ở phía bên kia | Đòn bẩy, hết hạn | Nhanh, theo lãi lỗ lúc đó |
| [Bảo hiểm liên kết đầu tư](13-huu-tri-bao-hiem.md) | Quỹ bên trong, sau phí | Dừng sớm, phí, quỹ lỗ | Mất rất nhiều trong những năm đầu |
| [Hưu trí tự nguyện](13-huu-tri-bao-hiem.md) | Quỹ bên trong, sau phí | Quỹ lỗ | Nhận trước tuổi nghỉ hưu có thể mất phí tới 5% |

Đọc theo **cột** sẽ thấy điều mà đọc từng bài không thấy. Cột "lãi từ đâu ra" chia các kênh thành ba nhóm:

- **Có người làm ra tiền rồi chia cho bạn:** tiết kiệm, trái phiếu, cổ phiếu, quỹ, nhà cho thuê.
- **Chờ người sau trả cao hơn:** vàng, USD, bitcoin, phần lớn crypto, đất bỏ không.
- **Lấy từ người ngồi đối diện:** phái sinh.

Nhóm thứ hai không phải lúc nào cũng tệ. Bảng ở mục 2 cho thấy giữ đủ năm năm thì vàng lãi nhiều nhất. Nhưng với nhóm này không có lợi nhuận hay tiền thuê để ước lượng xem giá nào là đắt, nên càng phải cẩn thận khi nghe ai nói chắc nịch một mức giá.

## 7. Câu hỏi thay cho "kênh nào tốt nhất"

Câu "kênh nào tốt nhất" thiếu vế sau: tốt nhất **cho việc gì**?

| Món tiền | Điều cần nhất | Hệ quả |
|---|---|---|
| Quỹ dự phòng | Lúc nào cũng rút được, không hụt | Kênh nào có thể giảm 30% trong một năm thì không hợp, dù lãi trung bình cao |
| Tiền đóng học phí, sáu tháng nữa dùng | Đúng ngày phải đủ | Không có thời gian chờ giá quay lại |
| Tiền nhiều năm chưa cần | Hơn được lạm phát | Chịu được dao động, và phải chịu được cả tâm lý khi nó xảy ra |

Cùng một kênh có thể hợp với món này và rất tệ với món kia. Con số 113% của vàng không giúp gì cho người phải bán vào đúng năm 2026. Phần chuẩn bị trước khi bỏ tiền vào bất cứ đâu nằm ở [bài A6](../a-nen-tang/06-truoc-khi-dau-tu.md).

Và khi có người giới thiệu một kênh mới toanh, không có trong bảng, thì hỏi đủ năm câu:

1. Ở Việt Nam có được phép không, và đơn vị này có giấy phép cho đúng việc đó không?
2. Lãi thuộc nhóm nào trong ba nhóm ở mục 6?
3. Trường hợp xấu nhất mất bao nhiêu? Có thể mất **nhiều hơn** số bỏ ra không?
4. Muốn lấy tiền ra ngày mai thì được bao nhiêu?
5. Nó hơn tiết kiệm bao nhiêu, và **vì sao** họ phải trả cho mình phần hơn đó?

Câu thứ năm loại được nhiều thứ nhất. Người ta chỉ trả thêm khi bạn gánh thêm một điều gì đó. Nếu họ nói lãi cao mà không gánh gì cả, thì hoặc họ chưa nói hết, hoặc đó là lừa đảo.

## 8. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.*

| Tình trạng | Kênh |
|---|---|
| Được phép, mua đúng nơi | Tiết kiệm, trái phiếu chính phủ, trái phiếu bán ra công chúng, cổ phiếu, quỹ, vàng miếng, nhà đất, hợp đồng tương lai chỉ số, chứng quyền, hợp đồng hàng hóa, bảo hiểm, hưu trí bổ sung |
| Có điều kiện | Trái phiếu riêng lẻ (chỉ nhà đầu tư chuyên nghiệp), USD (chỉ ở nơi được phép), cổ phiếu nước ngoài (cá nhân chưa được tự mua trực tiếp), cho vay ngang hàng (đang thử nghiệm) |
| Đang thí điểm, chưa có sàn được cấp phép | Bitcoin và tài sản mã hóa khác |
| Chưa được phép | Sàn forex, sàn đoán giá lên xuống (BO), sàn vàng quốc tế, vàng tài khoản, bán khống cổ phiếu, mua rồi bán cổ phiếu ngay trong ngày |

Trong bảng ở mục 2, bitcoin và cổ phiếu Mỹ có mặt để so sánh con số, không có nghĩa là mua chúng dễ và được bảo vệ như cổ phiếu trong nước. Chi tiết và nguồn: trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md).

## 9. Liên hệ với data science

- **So kênh giống so model.** Muốn so công bằng thì phải cùng tập test (cùng khoảng thời gian), cùng metric (cùng tiền Việt, cùng sau phí), và có baseline. Ở đây baseline là tiết kiệm.
- **Một metric không đủ.** Lãi trung bình giống accuracy: dễ khoe, giấu nhiều thứ. Xem kèm dao động, năm tệ nhất, và khả năng rút tiền.
- **Cỡ mẫu chỉ là 5.** Sáu kênh nhân năm năm trông như 30 điểm dữ liệu. Thực ra gần như chỉ có 5 "lần thử", vì các kênh trong cùng một năm chịu chung lãi suất, chung tin tức. Nếu tính tương quan thứ hạng giữa năm này với năm sau, bốn cặp cho ra $-0{,}77$; $0{,}94$; $-0{,}09$ và $0{,}09$. Nhảy loạn như vậy là vì mẫu quá nhỏ, không phải vì có điều gì bí ẩn.

## 10. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Kênh đứng đầu đổi liên tục. Đứng đầu năm nay không bảo đảm năm sau còn đứng đầu.
    2. Đổi điểm bắt đầu là đổi được kết luận. Thấy "lãi X% từ năm Y" thì hỏi vì sao là năm Y.
    3. Hỏi "tốt nhất cho món tiền nào, dùng lúc nào", đừng hỏi "kênh nào tốt nhất".

**Một câu để góp chuyện:** "Tính từ cuối 2021 thì gửi tiết kiệm lãi 31%, còn VN-Index chưa kể cổ tức mới được 5%. Nhưng tính từ cuối 2022 thì VN-Index lại lãi 56%. Bắt đầu lúc nào quyết định gần hết."

## 11. Tự kiểm tra

**Câu 1.** Một quảng cáo viết: "Quỹ ABC lãi 56% từ cuối năm 2022". Cần hỏi gì trước khi trầm trồ?

??? proof "Đáp án"
    So với cái gì trong cùng khoảng đó. VN-Index cũng lãi 56% từ cuối 2022, mà **chưa kể cổ tức**. Một quỹ chép theo rổ VN30, có nhận cổ tức và đã trừ phí, lãi khoảng 75% trong cùng quãng. Vậy riêng con số 56% chưa nói lên điều gì. Hỏi thêm: vì sao chọn cuối 2022, đúng lúc thị trường vừa rơi 33%? Và con số đã trừ phí chưa?

**Câu 2.** Một người nói: "Đất an toàn hơn cổ phiếu, mấy năm nay giá đất nhà mình có xuống bao giờ đâu". Lý lẽ này thiếu gì?

??? proof "Đáp án"
    Không có ai báo giá mỗi ngày nên không thấy giá xuống (bẫy 3). Giá thật chỉ biết khi có người chịu mua. Câu nên hỏi là: nếu phải bán trong một tháng thì bán được bao nhiêu?

**Câu 3.** Kênh A lãi trung bình 10% một năm, năm tệ nhất mất 40%. Kênh B lãi đều 6%. Bạn có 200 triệu, tám tháng nữa phải nộp tiền nhà. Bạn chọn thế nào, và nếu 15 năm nữa mới cần thì sao?

??? proof "Đáp án"
    Tám tháng nữa phải nộp thì A không hợp: gặp đúng năm tệ, 200 triệu còn 120 triệu và không có thời gian chờ. Nếu 15 năm nữa mới cần thì A đáng cân nhắc hơn, với hai điều kiện: con số 10% đáng tin tới đâu, và bạn có giữ được khi thấy mất 40% không. Không có đáp án chung cho mọi người.

## 12. Phần thêm cho ai muốn chạy code

Đoạn này đọc đúng hai file số liệu của repo và tính lại hai cột của bảng ở mục 2, cùng bẫy 1.

```python
import csv


def doc(ten_file):
    with open(f"du-lieu/{ten_file}", encoding="utf-8") as f:
        return list(csv.DictReader(f))


gia = doc("gia-cuoi-nam.csv")
for bat_dau in range(4):
    dau, cuoi = gia[bat_dau], gia[-1]
    vn_index = float(cuoi["vn_index"]) / float(dau["vn_index"]) - 1
    # mua USD theo giá ngân hàng bán ra, đổi lại theo giá ngân hàng mua vào
    mua = float(dau["btc_usd"]) * float(dau["usd_ban"])
    ban = float(cuoi["btc_usd"]) * float(cuoi["usd_mua"])
    print(f"mua {dau['ngay']}: VN-Index {vn_index:+.0%}, bitcoin {ban / mua - 1:+.0%}")
```

---

Hết phần B. Tiếp theo: [Bài C1. Mua một cổ phiếu](../c-thi-truong/01-mua-mot-co-phieu.md), mở đầu phần C về cách thị trường vận hành, hoặc quay lại [Mục lục](../muc-luc.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
