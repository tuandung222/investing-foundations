# B10. Bitcoin

!!! abstract "Học xong bài này"
    - Hiểu bitcoin giải quyết vấn đề gì, và blockchain là gì, không cần biết trước về mạng hay mật mã.
    - Biết con số 21 triệu và chữ "halving" từ đâu ra.
    - Biết bitcoin đã từng rơi bao nhiêu, có thể mất theo cách nào, và luật Việt Nam hiện nói gì.

    **Đường nhanh:** bài 8 trong 10. **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài A4](../a-nen-tang/04-rui-ro.md) và [bài B7](07-vang.md).

*Nhắc lại: D bỏ 100 triệu vào bitcoin và còn 52 triệu sau một năm. Trong khi đó người mua cuối 2022 lại có gấp ba. Bài này xem bitcoin là gì.*

## 1. Một câu hay nghe

> "Bitcoin là vàng kỹ thuật số, chỉ có 21 triệu đồng thôi, kiểu gì chả lên."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Không có công ty hay ngân hàng nào quản lý bitcoin. Vậy ai ghi lại chuyện A đã trả tiền cho B?
    2. Từ đỉnh tháng 10/2025 tới 24/12/2026, bitcoin mất 62%. Phải tăng bao nhiêu phần trăm để về lại đỉnh?

## 2. Vấn đề cần giải quyết

Khi A chuyển khoản cho B 2 triệu, không có tờ tiền nào di chuyển. Ngân hàng chỉ sửa hai con số trong sổ của họ: A trừ 2, B cộng 2. Nói theo kiểu data scientist, tiền trong ngân hàng là **một bảng dữ liệu, và chỉ ngân hàng có quyền ghi**.

Cách này chạy tốt, miễn là bạn tin người giữ sổ. Họ có thể khóa tài khoản, từ chối giao dịch, hoặc ghi sai.

Bitcoin, ra đời năm 2009, thử một câu hỏi khác: *có thể có một cuốn sổ chung mà không ai làm chủ, và cũng không ai gian lận được không?*

Có hai việc khó:

1. **Ai cũng giữ một bản sổ thì làm sao biết bản nào thật?** Ai đó có thể sửa lại quá khứ cho có lợi cho mình.
2. **Ai được ghi trang tiếp theo?** Nếu ai cũng ghi được thì A có thể trả cùng một đồng cho cả B lẫn C.

Hai mục sau giải quyết từng việc.

## 3. Cách nối các trang sổ

Máy tính có một phép tính tên là **hash**. Đưa vào một đoạn chữ, nó trả ra một chuỗi ký tự ngắn, giống như **dấu vân tay** của đoạn chữ đó. Hai tính chất:

- Cùng một đoạn chữ luôn ra cùng một dấu vân tay.
- Đổi dù chỉ một chữ, dấu vân tay ra khác hẳn, và không đoán trước được.

Giờ ghi sổ theo cách này: đầu mỗi trang phải chép lại dấu vân tay của trang trước, rồi mới lấy dấu vân tay của trang này. *(Đây là số thật, chạy bằng đoạn code cuối bài, chỉ lấy 6 ký tự đầu cho gọn.)*

| Trang | Dấu trang trước | Nội dung | Dấu trang này |
|---|---|---|---|
| 1 | | A trả B 2 | `b1f78c` |
| 2 | `b1f78c` | B trả C 1 | `33e698` |
| 3 | `33e698` | C trả D 1 | `675f5a` |

B muốn gian lận, lén sửa trang 1 thành "A trả B **9**". Nếu chỉ sửa trang 1 thì lộ ngay: dấu của trang 1 đã đổi, mà trang 2 vẫn chép dấu cũ `b1f78c`. Vậy B phải tính lại dấu cho **mọi** trang sau:

| Trang | Dấu trang trước | Nội dung | Dấu trang này |
|---|---|---|---|
| 1 | | A trả B **9** | `422df4` |
| 2 | `422df4` | B trả C 1 | `253228` |
| 3 | `253228` | C trả D 1 | `08118f` |

Giờ sổ của B tự khớp từ đầu tới cuối. Nhưng dấu của trang cuối là `08118f`, còn hàng nghìn người khác đang có `675f5a`. Chỉ cần so **một** dấu cuối cùng là biết hai cuốn sổ khác nhau, dù sổ dài cả triệu trang.

Mỗi trang gọi là một **khối** (*block*). Các khối nối với nhau bằng dấu vân tay thành một chuỗi. Vì vậy nó tên là **blockchain**, chuỗi khối.

Còn một câu hỏi: khi hai bản khác nhau thì theo bản nào? Mục sau trả lời.

## 4. Người được ghi trang tiếp theo

Không có ông chủ, nên bitcoin chọn người ghi bằng một kiểu **xổ số**.

Luật chơi: muốn ghi một trang, bạn phải tìm một con số bí ẩn, sao cho khi ghép con số đó vào trang, dấu vân tay bắt đầu bằng nhiều số 0. Không có cách nào tính ra con số đó, chỉ có thử: số 0, số 1, số 2, cứ thế.

Với ví dụ ở trên, muốn dấu vân tay bắt đầu bằng ba số 0, phải thử tới con số **7.580** mới trúng, và ra `0007d1`. Bitcoin thật đòi nhiều số 0 hơn rất nhiều, nên cả thế giới cùng thử thì trung bình khoảng 10 phút mới có một người trúng.

- Người đi thử số gọi là **thợ đào** (*miner*). "Đào bitcoin" là chạy máy tính để mua vé xổ số, và tốn rất nhiều điện.
- Ai trúng thì được ghi trang mới và nhận **phần thưởng** bằng bitcoin.

**Theo bản nào khi có hai bản khác nhau?** Quy ước chung: theo bản **dài hơn**, vì bản đó đã tốn nhiều lần trúng số hơn. Muốn bản gian của mình được chấp nhận, B phải trúng số lại cho từng trang đã sửa, rồi vượt qua bản thật, trong khi cả thế giới vẫn đang ghi tiếp bản thật. Trên thực tế là quá đắt.

**Người trúng số có ghi bậy được không?** Không. Trang mới được gửi cho mọi người, và máy nào cũng tự kiểm tra: A còn đủ tiền không, đồng này đã tiêu cho ai chưa. Trang nào sai thì bị bỏ, và người ghi mất luôn phần thưởng. Nhờ vậy A không thể trả cùng một đồng cho cả B lẫn C.

Đó là đáp án cho câu đoán thứ nhất: hàng nghìn máy tính cùng giữ sổ, và người trúng xổ số được ghi trang tiếp theo.

## 5. Con số 21 triệu

Bitcoin mới chỉ sinh ra từ phần thưởng của thợ đào. Phần thưởng này **giảm một nửa** sau mỗi 210.000 khối, khoảng bốn năm. Lần giảm đó gọi là **halving**:

| Giai đoạn | Thưởng mỗi khối | Sinh ra trong giai đoạn |
|---|---:|---:|
| 1 (từ 2009) | 50 | 10,5 triệu |
| 2 | 25 | 5,25 triệu |
| 3 | 12,5 | 2,625 triệu |
| 4 | 6,25 | 1,3125 triệu |
| 5 (từ tháng 4/2024) | 3,125 | 0,656 triệu |
| ... | cứ giảm một nửa | ... |
| **Cộng tất cả** | | **gần 21 triệu** |

Dòng đầu tính như sau: $210.000\times50=10{,}5$ triệu. Cứ cộng $10{,}5+5{,}25+2{,}625+\dots$ thì tổng tiến dần tới 21 triệu mà không vượt qua. Tháng 3/2026, bitcoin thứ 20 triệu đã được đào ra. Phần còn lại sẽ ra rất chậm, tới khoảng năm 2140.

Giới hạn này nằm trong phần mềm mà mọi máy cùng chạy. Thợ đào nào tự thưởng cho mình nhiều hơn thì trang của họ bị bỏ. Khi phần thưởng gần hết, thợ đào sống bằng phí mà người chuyển tiền trả.

Vậy phần "chỉ có 21 triệu" trong câu ở mục 1 là đúng. Còn phần "kiểu gì chả lên"?

## 6. Độ hiếm và giá

Bức tranh con bạn vẽ cũng chỉ có một. Hiếm thật, nhưng chưa chắc có ai trả tiền. **Giá cần có người muốn mua.**

Giống như vàng, bitcoin không sinh ra tiền. Không có công ty làm ra lợi nhuận, không có ai trả lãi. Bạn chỉ lãi khi người sau trả giá cao hơn. Vậy vì sao có người muốn mua? Vài lý do hay nghe:

- Mạng chạy xuyên biên giới, không do ngân hàng nào điều khiển. *(Đây là đặc điểm kỹ thuật. Người ở Việt Nam chuyển tiền ra nước ngoài vẫn phải theo quy định về ngoại hối.)*
- Không nước nào in thêm được.
- Nghĩ rằng sau này nhiều người khác sẽ muốn nó hơn.

Lý do thứ ba dựa vào niềm tin về người khác, nên thay đổi rất nhanh. Đó là một lý do lớn khiến giá bitcoin lên xuống dữ dội.

Vậy gọi bitcoin là "vàng kỹ thuật số" có đúng không? **Giống** ở chỗ hiếm và không sinh ra tiền. **Khác** ở chỗ vàng đã được tin dùng hàng nghìn năm và thường dao động khoảng 4% một tháng, còn bitcoin mới có từ 2009 và dao động khoảng 20% một tháng ([bài A4](../a-nen-tang/04-rui-ro.md)).

## 7. Các lần giảm mạnh

Giá theo USD, lấy giá đóng cửa mỗi ngày trên sàn Coinbase:

| Đỉnh | Đáy | Giảm | Về lại đỉnh cũ |
|---|---|---:|---|
| 12/2017, 19.650 | 12/2018, 3.183 | $-84\%$ | 11/2020 |
| 11/2021, 67.555 | 11/2022, 15.760 | $-77\%$ | 3/2024 |
| 10/2025, 124.720 | 12/2026, 43.021 | $-66\%$ | chưa |

![Giá bitcoin theo tháng từ 2017 tới 2026, trục giá theo thang log](../assets/b10-bitcoin.svg)

*Trục dọc của hình là thang log: mỗi vạch gấp 4 tới 5 lần vạch dưới. Trên thang này, hai đoạn dốc dài bằng nhau nghĩa là giảm cùng một số phần trăm, dù một lần rơi từ 19.650 và một lần rơi từ 124.720. Mũi tên tính theo ngày, còn đường màu cam nối giá cuối tháng, nên hai bên lệch nhau một chút.*

Ngày 24/12/2026, giá là 47.000 USD, thấp hơn đỉnh 62%. (Bảng ghi 66% vì tính tới đáy đầu tháng 12.) Muốn về lại đỉnh: $124.720:47.000\approx2{,}65$, tức là phải tăng **165%**. Đó là đáp án cho câu đoán thứ hai, và là cùng một phép tính với bài A4.

Vì sao lần này rơi? Không ai chắc hết được, nhưng có hai chuyện hay được nhắc tới:

- **Từ đầu năm:** người ta lo lãi suất ở Mỹ sẽ cao hơn, nên bớt giữ những thứ rủi ro. Nhiều người vay để mua cũng bị bán ép.
- **Đầu tháng 12:** cơ quan an ninh Mỹ cảnh báo một số loại mật mã đang dùng có thể sẽ bị phá trong tương lai. Họ không nói gì về bitcoin. Nhưng bitcoin dựa vào mật mã, nên nhiều người sợ và bán. Giá mất khoảng 27% trong ba ngày. Nhiều người đã vay tiền để mua, giá giảm thì bị bán ép, và làm giá giảm thêm.

## 8. Chỗ cất bitcoin

Trong cuốn sổ chung không ghi tên bạn. Nó ghi một dãy ký tự, giống số tài khoản. Muốn chuyển tiền từ dãy đó đi, phải có một mật khẩu rất dài gọi là **khóa riêng** (*private key*). Ai có khóa thì có tiền. Không có tổng đài nào để gọi khi quên.

Phần mềm hay thiết bị giữ khóa gọi là **ví** (*wallet*). Còn **sàn** là app để đổi tiền lấy bitcoin, và thường giữ khóa hộ bạn. Vậy có hai cách:

| | Để trên sàn | Tự giữ khóa |
|---|---|---|
| Ai giữ khóa | Sàn giữ hộ | Bạn |
| Giống như | Gửi xe ở bãi, bạn cầm vé | Cất tiền mặt trong két ở nhà |
| Mất tiền khi | Sàn sập, bị trộm, hoặc khóa tài khoản | Bạn làm mất khóa, hoặc bị lừa đưa khóa cho kẻ khác |

Chuyện sàn sập đã xảy ra với cả sàn rất lớn. Tháng 11/2022, sàn **FTX** phá sản, và tiền của khách hàng thiếu hụt khoảng 8 tỷ USD vì đã bị đem dùng việc khác. Năm 2024, một tòa án Mỹ tuyên người điều hành sàn 25 năm tù. Dân crypto có câu *"not your keys, not your coins"*: không giữ khóa thì không thật sự giữ tiền.

[Bài C7](../c-thi-truong/07-san-crypto-vi-khoa.md) đi sâu hơn vào khóa, ví và sàn.

Và một điều cần nhớ nếu tự giữ: ai hỏi xin khóa, hoặc xin dãy 12 tới 24 từ dùng để khôi phục ví, thì đó là lừa đảo.

## 9. Các thuật ngữ

| Từ | Nghĩa |
|---|---|
| Crypto, tài sản mã hóa | Tên chung cho bitcoin và những thứ hoạt động tương tự |
| Altcoin | Mọi đồng crypto không phải bitcoin |
| Stablecoin | Đồng crypto được giữ giá quanh 1 USD, ví dụ USDT, USDC |
| ETF bitcoin | Quỹ trên sàn chứng khoán Mỹ, giữ bitcoin thay cho người mua quỹ (nhớ [bài B6](06-quy-mo-etf.md)). Cá nhân ở Việt Nam chưa được tự mua |
| HODL | Giữ nguyên không bán, dù giá lên hay xuống |
| Cá voi | Người giữ rất nhiều bitcoin, bán ra là giá động |

## 10. Bốn câu hỏi cho bitcoin

| Câu hỏi | Trả lời |
|---|---|
| Có được phép không, qua ai? | Đang thí điểm. Tới giữa tháng 12/2026 chưa đơn vị nào trong nước được cấp phép |
| Lãi từ đâu ra? | Chỉ khi người sau mua với giá cao hơn |
| Mất tiền theo cách nào? | Giá rơi 60 tới hơn 80%, mất khóa, sàn sập, lừa đảo |
| Cần tiền gấp thì sao? | Thị trường chạy suốt ngày đêm, nhưng chưa có nơi nào trong nước được phép nhận lệnh. Giao dịch ở sàn nước ngoài thì không được luật Việt Nam bảo vệ, và đã có quy định phạt (mục 11). Lúc cần bán cũng có thể đúng lúc giá rất thấp |

## 11. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.*

- Việt Nam đang **thí điểm** thị trường tài sản mã hóa trong 5 năm, từ 9/9/2025. Chỉ những đơn vị được Bộ Tài chính cấp phép mới được làm nơi mua bán.
- Tới giữa tháng 12/2026, báo chí ghi nhận **chưa đơn vị nào** được cấp phép. Vậy hiện không có chỗ nào trong nước được phép bán bitcoin cho bạn.
- Đã có mức phạt cho người trong nước giao dịch không qua đơn vị được cấp phép: 15 đến 25 triệu với cá nhân, gấp đôi với tổ chức. Tùy mức độ, vi phạm cũng có thể bị truy cứu trách nhiệm hình sự. Việc xử lý chỉ tính từ **sáu tháng sau khi đơn vị đầu tiên được cấp phép**. Dù vậy, Nghị quyết 05 đã yêu cầu mọi giao dịch phải qua đơn vị được cấp phép.
- Từ 1/3/2027, Bộ luật Hình sự mới có một tội riêng về tài sản mã hóa, nhắm vào người mở dịch vụ trái phép, thao túng giá và vài việc khác. Điều luật không liệt kê riêng việc nắm giữ, nhưng muốn chắc thì hỏi luật sư. Xem [bài E4](../e-con-nguoi/04-kenh-trai-phep-va-an-tu.md).
- Luật thuế thu nhập cá nhân mới có đưa tài sản số vào diện chịu thuế, 0,1% giá bán mỗi lần.

Giải thích từng mốc và nguồn ở trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md), mục 4. Bài này để hiểu bitcoin là gì, không hướng dẫn mua.

## 12. Liên hệ với data science

- **Blockchain là một bảng chỉ cho thêm dòng, không cho sửa.** Mỗi dòng chứa hash của dòng trước, nên sửa một dòng cũ là lộ ngay.
- **Dữ liệu mở.** Mọi giao dịch bitcoin đều công khai. Đây là một trong những bộ dữ liệu tài chính thật lớn nhất mà ai cũng tải được, dùng cho bài toán phát hiện rửa tiền, gom nhóm địa chỉ (bài G11).
- **Bẫy múi giờ.** Bitcoin chạy cả ngày lẫn đêm và tính ngày theo giờ UTC, còn VN-Index đóng cửa lúc 14:45 giờ Việt Nam. Ghép hai chuỗi theo cột ngày mà không để ý thì có thể đã dùng giá của **tương lai** để dự đoán hiện tại.

## 13. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Bitcoin là một cuốn sổ chung không có chủ, và sửa quá khứ thì bị lộ.
    2. Tổng số có giới hạn 21 triệu. Nhưng hiếm không có nghĩa là giá phải lên.
    3. Từ 2017 tới nay đã ba lần mất từ 66% tới 84%. Và ở Việt Nam hiện chưa có nơi nào được cấp phép để mua.

**Một câu để góp chuyện:** "Halving gần nhất là tháng 4/2024, thưởng còn 3,125 bitcoin một khối. Giờ đã đào được hơn 20 trong 21 triệu rồi."

## 14. Tự kiểm tra

**Câu 1.** Vì sao sửa một giao dịch cũ trong blockchain lại khó?

??? proof "Đáp án"
    Dấu vân tay của trang đó sẽ đổi, kéo theo dấu của mọi trang sau, nên người khác so dấu cuối là thấy khác. Muốn bản sửa được chấp nhận thì nó phải dài hơn bản thật, tức là phải làm lại phần "xổ số" cho tất cả các trang đó nhanh hơn cả mạng lưới còn lại.

**Câu 2.** Sau lần halving tiếp theo, phần thưởng mỗi khối còn bao nhiêu?

??? proof "Đáp án"
    $3{,}125:2=1{,}5625$ bitcoin.

**Câu 3.** Một người bạn nói: "Để bitcoin trên sàn cho tiện, y như gửi ngân hàng". Khác nhau ở đâu?

??? proof "Đáp án"
    Tiền gửi ngân hàng có bảo hiểm tới 350 triệu đồng và ngân hàng có giấy phép (bài B1). Sàn crypto thì ở Việt Nam chưa nơi nào được cấp phép, và không có bảo hiểm tiền gửi. FTX sập thì khách phải chờ tòa án nhiều năm.

## 15. Phần thêm cho ai muốn chạy code

```python
import hashlib


def dau_van_tay(chu):
    return hashlib.sha256(chu.encode()).hexdigest()[:6]


def ghi_so(cac_trang):
    truoc = ""
    for noi_dung in cac_trang:
        truoc = dau_van_tay(truoc + noi_dung)
        print(f"  {noi_dung:<18} {truoc}")
    return truoc


print("sổ thật:")
cuoi = ghi_so(["A trả B 2", "B trả C 1", "C trả D 1"])
print("sổ bị sửa:")
ghi_so(["A trả B 9", "B trả C 1", "C trả D 1"])

so = 0  # chơi xổ số: tìm số làm dấu vân tay bắt đầu bằng 000
while not dau_van_tay(f"{cuoi}trang 4, vé số {so}").startswith("000"):
    so += 1
print("trúng ở số", so, dau_van_tay(f"{cuoi}trang 4, vé số {so}"))

print("tổng số bitcoin:", sum(210_000 * 50 / 2**k for k in range(33)))
```

Thử đổi `"000"` thành `"0000"`. Số lần thử tăng khoảng bao nhiêu lần, và vì sao?

??? proof "Đáp án"
    Trung bình tăng khoảng 16 lần. Mỗi ký tự có 16 khả năng (0 tới 9 và a tới f), nên thêm một số 0 thì khó hơn 16 lần. Bitcoin chỉnh độ khó để cả mạng luôn mất khoảng 10 phút cho một khối.

---

Tiếp theo trong đường nhanh: [Bài C5. Lãi suất và Fed](../c-thi-truong/05-lai-suat-fed.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
