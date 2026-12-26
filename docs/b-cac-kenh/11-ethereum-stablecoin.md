# B11. Ethereum, stablecoin và phần còn lại của crypto

!!! abstract "Học xong bài này"
    - Hiểu Ethereum khác bitcoin ở chỗ nào, qua một ví dụ trong cơ sở dữ liệu.
    - Biết vì sao một đồng coin giữ được giá 1 USD, và hai lần chuyện đó thất bại.
    - Biết hỏi gì khi nghe về một đồng coin mới.

    **Thời gian đọc:** khoảng 15 phút. **Cần biết trước:** [bài B10](10-bitcoin.md).

*Nhắc lại: bitcoin là một cuốn sổ chung không ai làm chủ, ghi ai trả tiền cho ai. Bài này nói về những thứ được xây thêm lên ý tưởng đó.*

## 1. Một câu hay nghe

> "Sợ bitcoin lên xuống thì giữ USDT đi, lúc nào cũng 1 đô, an toàn mà."

!!! predict "Đoán thử trước khi đọc tiếp"
    1. Ai bảo đảm rằng 1 USDT đổi được 1 USD?
    2. Từ cuối 2021 tới 24/12/2026, bitcoin gần như đi ngang. Ethereum, đồng lớn thứ hai, lãi hay lỗ khoảng bao nhiêu?

## 2. Ethereum

Sổ của bitcoin gần như chỉ ghi một loại dòng: *A chuyển cho B bao nhiêu*. Năm 2015 xuất hiện một cuốn sổ chung khác tên là **Ethereum**. Nó ghi thêm được một thứ nữa: **chương trình**.

Bạn quen với cơ sở dữ liệu thì hình dung thế này. Bitcoin là một bảng giao dịch. Ethereum là một bảng giao dịch **có kèm hàm lưu sẵn trong database** (*stored procedure*). Ai cũng gọi được hàm, mọi máy giữ sổ đều chạy hàm và ra cùng kết quả, và tác giả thường không sửa lại được hàm đã đăng.

*(Ví dụ giả định.)* A và B cược 10 đồng về một trận bóng. Họ đăng một hàm: "nhận 10 đồng của A, 10 đồng của B. Đội đỏ thắng thì chuyển 20 đồng cho A, không thì chuyển cho B". Tiền nằm trong hàm. Không ai trong hai người, kể cả người viết hàm, giật lại được. *(Hàm không tự xem được trận bóng. Phải có một dịch vụ báo kết quả vào sổ, và đó là chỗ vẫn phải tin vào ai đó.)*

Hàm như vậy gọi là **hợp đồng thông minh** (*smart contract*). Tên nghe oai, thực ra nó là đoạn mã tự chạy theo luật đã viết. Luật viết sai thì nó chạy sai, và thường không ai dừng được.

Đồng tiền dùng để trả phí chạy hàm trên Ethereum là **ether**, mã **ETH**. Phí đó gọi là **gas**. Phần lớn những thứ có đuôi "coin" hay "token" ngoài kia chính là các hàm chạy trên Ethereum hoặc trên những cuốn sổ tương tự.

??? note "Ethereum có đào như bitcoin không"
    Trước đây có. Từ ngày 15/9/2022, Ethereum bỏ kiểu xổ số bằng máy tính. Thay vào đó, ai muốn được ghi sổ phải đặt cọc ETH, ghi gian thì mất cọc. Cách này gọi là **proof of stake**. Theo ethereum.org, lượng điện tiêu thụ giảm khoảng 99,95%.

## 3. Giá của các đồng khác

Giá theo USD, từ cuối năm này sang cuối năm sau:

| | 2022 | 2023 | 2024 | 2025 | 2026, tới 24/12 | Cả năm năm |
|---|---:|---:|---:|---:|---:|---:|
| Bitcoin | $-64\%$ | $+156\%$ | $+121\%$ | $-6\%$ | $-46\%$ | $+2\%$ |
| Ethereum (ETH) | $-67\%$ | $+91\%$ | $+46\%$ | $-11\%$ | $-49\%$ | $-59\%$ |
| Solana (SOL) | $-94\%$ | $+920\%$ | $+86\%$ | $-34\%$ | $-52\%$ | $-65\%$ |

Hai điều đọc được từ bảng:

- **Năm nào cả ba cũng cùng dấu.** Vì vậy giữ nhiều đồng coin khác nhau giúp đa dạng hóa rất ít. Nhớ [bài A5](../a-nen-tang/05-da-dang-hoa.md): thứ cần xem là chúng có đi cùng nhau không.
- **Cột cuối là đáp án cho câu đoán thứ hai.** Bitcoin về gần chỗ cũ, còn ETH mất hơn nửa. SOL từng tăng 920% trong một năm mà năm năm vẫn lỗ 65%, vì trước đó đã mất 94%.

Và đây đều là những đồng **còn sống và lớn nhất**. Mục 7 nói về số còn lại.

## 4. Stablecoin có tiền bảo chứng

Người mua bán crypto cần một chỗ đậu tiền, giá không nhảy múa. **Stablecoin** sinh ra cho việc đó: một đồng coin được thiết kế để luôn giá 1 USD. Cuối tháng 12/2026, tổng cộng có khoảng 281 tỷ USD stablecoin, trong đó USDT khoảng 170 tỷ và USDC khoảng 69 tỷ.

Làm sao giữ được giá? Cách phổ biến nhất giống phiếu gửi xe:

1. Bạn đưa công ty 1 USD, họ phát cho bạn 1 coin, và cất 1 USD đó vào kho.
2. Ai đem 1 coin tới thì công ty trả 1 USD và hủy coin đó đi.

*(Bước 2 không dành cho người mua lẻ. Công ty phát hành USDT chỉ nhận đổi từ 100.000 USD trở lên, với khách đã xác minh. Người giữ số lượng nhỏ thì không đổi trực tiếp với công ty được.)*

Chừng nào bước 2 còn chạy, giá không rời xa 1 USD được. Nếu ngoài chợ coin rớt còn 0,98, sẽ có người gom 100 coin với giá 98 USD, đem tới công ty đổi lấy 100 USD, lãi 2 USD. Việc mua gom đó kéo giá về lại 1.

Vậy câu trả lời cho câu đoán thứ nhất là: **công ty phát hành**, bằng lời hứa đổi lại và bằng cái kho của họ. Không phải ngân hàng trung ương, không phải bảo hiểm tiền gửi. Giá 1 USD chỉ vững khi mọi người tin hai điều: kho có đủ tiền, và lấy ra được ngay.

**Chuyện thật, tháng 3/2023.** Tối thứ sáu 10/3, công ty phát hành USDC cho biết 3,3 tỷ USD trong kho của họ, khoảng 8%, đang kẹt ở ngân hàng Silicon Valley vừa sập ([bài B2](02-trai-phieu-chinh-phu.md)). Hôm sau là cuối tuần, việc đổi coin lấy USD gần như ngừng. Người ta bán tháo ngoài chợ, và USDC rớt có lúc còn **0,86 USD**. Tới khi chính phủ Mỹ cho biết người gửi tiền ở ngân hàng đó được trả đủ, giá mới về lại 1.

Chỉ 8% kho bị kẹt vài ngày, và mọi thứ sau đó đều ổn. Vậy mà ai cần tiền đúng cuối tuần ấy vẫn có thể mất 14%.

## 5. Stablecoin dựa vào một đồng coin khác

Có cách thứ hai, không cần kho. Nghe rất khéo, nên cần tính tay mới thấy chỗ yếu.

*(Mô hình đồ chơi, không phải số liệu thật.)* Có hai đồng: **U** muốn giữ giá 1 USD, và **L** có giá lên xuống tự do. Luật chơi viết trong hợp đồng thông minh:

> Ai đem 1 U tới thì nhận số L **trị giá 1 USD**, vừa in ra.

U rớt còn 0,98 thì có người gom U, đổi lấy L trị giá 1 USD, bán L đi, lãi 0,02. Giá lại về 1. Không cần đồng USD nào trong kho. Miễn là L **còn có giá**.

Giờ có 1.000 đồng U đang lưu hành, và toàn bộ L đáng giá 2.000 USD. Mọi người bắt đầu lo. Mỗi vòng có 100 U đem đổi. L mới được in ra và bán ngay, người giữ L cũng hoảng, nên mỗi vòng cả đống L mất thêm 25% giá trị:

| Vòng | U còn phải đổi | Toàn bộ L đáng giá |
|---:|---:|---:|
| 0 | 1.000 | 2.000 |
| 2 | 800 | 1.125 |
| 4 | 600 | 633 |
| 5 | 500 | **475** |

![Số U còn phải đổi giảm đều, tổng giá trị của L giảm nhanh hơn và cắt xuống dưới ở vòng 5](../assets/b11-vong-xoay.svg)

Tới vòng 5, toàn bộ L trên đời đem bán hết cũng không đủ đổi cho những người còn giữ U. Ai cũng tính được điều này, nên người khôn chạy từ vòng 0. Và chính việc họ chạy làm nó sập.

**Chuyện thật, tháng 5/2022.** Đồng **UST** của hệ Terra chạy đúng theo kiểu này, với đồng còn lại là **LUNA**. Trước đó, một dịch vụ trên Terra trả **19,5% một năm** cho ai gửi UST. Theo một nghiên cứu của các nhà kinh tế ở MIT và LSE, mức lãi đó không tự nuôi được mình, mà phải bù lỗ tới 6 triệu USD mỗi ngày. Rồi mọi người cùng rút. Hệ Terra sập trong **ba ngày**, khoảng **50 tỷ USD** biến mất. Nghiên cứu đó cũng cho thấy người có nhiều tiền chạy trước.

Nhớ câu hỏi thứ hai của [bài 0](../index.md): *lãi từ đâu ra?* Lãi 19,5% trên một thứ "luôn giá 1 đô" mà không ai chỉ ra được ai làm ra số tiền đó thì câu trả lời thường là: từ người vào sau, hoặc từ một khoản bù lỗ rồi sẽ cạn.

## 6. Bảng so hai loại

| | Có tiền bảo chứng | Dựa vào coin khác |
|---|---|---|
| Ví dụ | USDT, USDC | UST của Terra |
| Giữ giá nhờ | Kho dự trữ, theo công bố của công ty phát hành | Niềm tin rằng đồng coin kia còn có giá |
| Hỏng khi | Kho thiếu, kẹt, hoặc công ty ngừng đổi | Ai cũng muốn ra cùng lúc |
| Khi hỏng thì | Có thể rớt giá rồi hồi phục, nếu kho còn đủ | Có thể về gần 0 |

Cả hai đều **không sinh lãi** nếu chỉ nằm yên. Ai hứa trả lãi trên stablecoin thì đang đem coin của bạn đi làm một việc gì đó. Hỏi việc đó là việc gì.

## 7. Hàng triệu đồng coin còn lại

Trên các nền tảng hiện nay, tạo ra một đồng coin mới chỉ mất vài phút và rất ít tiền. Hậu quả: theo CoinGecko, tính tới hết năm 2025, **hơn một nửa** (53,2%) trong khoảng 20 triệu đồng coin được theo dõi đã chết, tức bị bỏ hoang hoặc mất hết giá trị.

Vài từ bạn sẽ nghe:

| Từ | Nghĩa |
|---|---|
| **Memecoin** | Coin làm ra từ một trò đùa trên mạng. Không hứa làm được việc gì, giá chỉ dựa vào mức độ được chú ý |
| **Rug pull** | "Rút thảm". Nhóm tạo coin bán hết phần của họ, hoặc rút hết tiền trong quỹ thanh khoản, rồi biến mất |
| **DeFi** | Dịch vụ tài chính chạy bằng hợp đồng thông minh, như cho vay, đổi coin, không qua ngân hàng |
| **Airdrop** | Phát coin miễn phí để thu hút người dùng. Cũng là mồi hay dùng để dụ bạn kết nối ví rồi lấy sạch |
| **Whitepaper** | Bài viết giới thiệu ý tưởng của đồng coin. Ai cũng viết được, không ai duyệt |

Bốn câu nên hỏi về một đồng coin mới: ai tạo ra nó và có dám ghi tên thật không, nhóm tạo giữ bao nhiêu phần trăm, đồng coin này dùng để làm gì mà không có nó thì không làm được, và nếu bây giờ muốn bán hết thì có ai mua không.

## 8. Bốn câu hỏi cho kênh này

| Câu hỏi | Trả lời |
|---|---|
| Có được phép không, qua ai? | Như bitcoin: đang thí điểm, tới giữa tháng 12/2026 chưa đơn vị nào trong nước được cấp phép |
| Lãi từ đâu ra? | Người sau mua giá cao hơn. Stablecoin thì không có lãi, nếu có ai trả lãi thì phải hỏi tiền đó ở đâu ra |
| Mất tiền theo cách nào? | Giá rơi mạnh hơn cả bitcoin, đồng coin chết hẳn, stablecoin mất mốc 1 USD, lỗi trong hợp đồng thông minh, lừa đảo, mất khóa |
| Cần tiền gấp thì sao? | Chưa có nơi nào trong nước được phép nhận lệnh. Đồng nhỏ có khi không có ai mua |

## 9. Pháp lý ở Việt Nam

*Tra ngày 25/12/2026.*

- ETH và các đồng tương tự theo chung chương trình **thí điểm tài sản mã hóa** như bitcoin: chỉ được giao dịch qua đơn vị do Bộ Tài chính cấp phép, và hiện chưa có đơn vị nào.
- **Stablecoin** thì chưa rõ ràng bằng. Nghị quyết 05/2025 loại "các dạng số của tiền pháp định" ra khỏi khái niệm tài sản mã hóa, và không nhắc tên stablecoin. Repo này chưa tìm thấy văn bản nào nói rõ USDT, USDC được xếp vào đâu.
- Trong chương trình thí điểm, mọi việc chào bán, giao dịch, thanh toán phải bằng **đồng Việt Nam**.
- Tài sản mã hóa **phát hành ở Việt Nam** phải dựa trên một tài sản thật, không được dựa trên chứng khoán hay tiền pháp định, và chỉ được bán cho nhà đầu tư nước ngoài. Vậy một "dự án coin Việt Nam" mời người Việt mua là đi ngoài khung thí điểm.
- Mua bán USDT với người lạ, nhận tiền qua tài khoản ngân hàng, còn có một rủi ro khác. Cuối tháng 10/2026, Cục An ninh mạng (Bộ Công an) cảnh báo: có nhiều người bán xong thì tài khoản ngân hàng bị phong tỏa, vì số tiền họ nhận được là tiền từ một vụ lừa đảo. Người nhận thường không có cách nào biết trước. Còn người biết, hoặc có cơ sở để biết, mà vẫn làm thì có thể phạm tội rửa tiền ([bài E4](../e-con-nguoi/04-kenh-trai-phep-va-an-tu.md)).

Từng mốc và mức phạt ở trang [Kênh nào hợp pháp ở Việt Nam](../phap-ly.md), mục 4.

## 10. Liên hệ với data science

- **Phương sai gần 0 không có nghĩa là an toàn.** Lấy giá USDC mỗi ngày của năm 2022, độ lệch chuẩn gần như bằng 0. Mọi thước đo rủi ro dựa trên quá khứ sẽ chấm nó là tài sản an toàn nhất, ngay trước cuối tuần nó rớt còn 0,86. Rủi ro nằm trong **cơ chế**, và muốn thấy thì phải đọc cơ chế, không chỉ nhìn chuỗi số.
- **Dữ liệu công khai từng giao dịch.** Nghiên cứu về Terra làm được vì mọi lần gửi, rút đều nằm trên sổ chung. Hiếm có vụ sập ngân hàng nào có dữ liệu chi tiết như vậy.
- **Quyết định của người này đổi kết quả của người kia.** Bán U sớm là hợp lý **vì** người khác cũng có thể bán. Model coi mỗi khách hàng là một dòng độc lập sẽ không dự đoán được kiểu sập này.

## 11. Ba điều cần nhớ

!!! abstract "Nếu chỉ nhớ ba điều"
    1. Ethereum là cuốn sổ chung có chạy được chương trình. Phần lớn coin khác là chương trình chạy trên những cuốn sổ kiểu đó.
    2. Stablecoin giữ giá nhờ có người chịu đổi lại 1 USD. Hỏi ai đổi, bằng tiền nào.
    3. Các đồng coin thường lên xuống cùng nhau, và hơn một nửa số coin được theo dõi đã chết.

**Một câu để góp chuyện:** "USDC từng rớt còn 86 xu hồi tháng 3/2023, chỉ vì 8% tiền trong kho kẹt ở một ngân hàng Mỹ vừa sập."

## 12. Tự kiểm tra

**Câu 1.** Một stablecoin có tiền bảo chứng đang có giá 0,97 USD ngoài chợ. Nếu công ty phát hành vẫn đổi 1 coin lấy 1 USD bình thường, chuyện gì sẽ xảy ra?

??? proof "Đáp án"
    Người ta gom coin với giá 0,97 rồi đem đổi lấy 1 USD. Việc mua gom kéo giá về gần 1. Giá chỉ kẹt ở 0,97 khi người ta nghi ngờ công ty không đổi được, hoặc không đổi kịp.

**Câu 2.** Vì sao trong mô hình ở mục 5, người giữ U có lý do để rút ngay từ khi mọi thứ còn ổn?

??? proof "Đáp án"
    Người rút sớm nhận được L còn giá. Người rút muộn nhận L gần như vô giá trị. Biết vậy thì ai cũng muốn đi trước, và chính việc đó làm hệ thống sập nhanh hơn. Ngân hàng bị rút tiền hàng loạt cũng theo cùng một logic, nên mới cần bảo hiểm tiền gửi.

**Câu 3.** Một app hứa "gửi USDT, lãi 15% một năm, không rủi ro". Hỏi lại câu nào trước tiên?

??? proof "Đáp án"
    Ai trả 15% đó, và họ kiếm ra bằng việc gì? Trái phiếu chính phủ Mỹ lúc này trả khoảng 5% một năm. Phần cao hơn 5% là tiền công cho việc chịu rủi ro, dù quảng cáo có nói ra hay không.

## 13. Phần thêm cho ai muốn chạy code

```python
u, tong_l, so_l = 1000.0, 2000.0, 100.0  # số U, tổng giá trị L (USD), số đồng L
vong = 0
while u > 100:
    print(
        f"vòng {vong}: còn {u:.0f} U, L đáng giá {tong_l:.0f}, một đồng L giá {tong_l / so_l:.2f}"
    )
    if tong_l < u:
        print("L không còn đủ để đổi cho mọi người")
        break
    so_l += 100 / (tong_l / so_l)  # in thêm L trị giá 100 USD
    u -= 100
    tong_l *= 0.75  # mọi người bớt tin, cả đống L mất giá
    vong += 1
```

Thử thay `0.75` bằng `0.95`. Hệ thống có sập không? Vậy thứ quyết định là luật chơi, hay là niềm tin?

??? proof "Đáp án"
    Với 0,95 thì L luôn đủ đổi, và mọi người ra hết êm đẹp. Cùng một bộ luật, sập hay không tùy vào tốc độ mất niềm tin. Đó là lý do nó chạy tốt nhiều tháng rồi sập trong ba ngày.

---

Tiếp theo: [Bài B12. Hợp đồng tương lai, quyền chọn, chứng quyền](12-phai-sinh.md). Nguồn của các con số ở trang [Nguồn số liệu](../nguon-so-lieu.md). Repo này để học, không phải lời khuyên mua bán.
