# Đầu tư cho data scientist: mục lục

**Dành cho ai:** người làm data, chưa từng mua cổ phiếu, nghe đồng nghiệp nói "margin", "khối ngoại", "P/E" mà không hiểu họ đang nói gì.

**Học xong thì:**

1. Nghe hiểu và góp chuyện được khi mọi người bàn về chứng khoán, vàng, bitcoin, lãi suất.
2. Biết mỗi kênh kiếm tiền từ đâu, và mất tiền theo cách nào.
3. Biết ngành tài chính có những bài toán nào cho data scientist, dữ liệu trông ra sao, và người mới hay làm sai ở đâu.

**Repo này không làm:** không khuyên mua bán mã nào, không dự đoán giá. Mọi con số thị trường đều ghi ngày lấy.

## 1. Một câu hỏi theo suốt cả repo

> Đầu năm 2026 có 100 triệu. Bỏ vào đâu, và bây giờ còn bao nhiêu?

| Bỏ 100 triệu vào | Bây giờ còn khoảng | Cách tính |
|---|---:|---|
| Tiết kiệm 12 tháng | 105 triệu | lãi suất 5,2% một năm |
| Cổ phiếu, mua đúng theo VN-Index | 88 triệu | 1.784 điểm xuống 1.571 điểm (24/12/2026), chưa tính cổ tức |
| Vàng miếng SJC | 86 triệu | mua 152,8 triệu một lượng (31/12/2025), tiệm mua lại 131,5 triệu (24/12/2026) |
| Bitcoin | 52 triệu | 87.500 USD xuống 47.000 USD (24/12/2026), tính ra tiền Việt |

Năm nay kênh "nhàm chán" nhất lại đứng đầu. Nhưng năm 2025 thì ngược hẳn: VN-Index tăng khoảng 41%.

Vì sao mỗi năm một khác? Vì sao cùng giảm mà bitcoin giảm mạnh gấp mấy lần cổ phiếu? Có đoán trước được không? Cả repo đi trả lời các câu hỏi này, và quay lại đúng bảng trên sau mỗi phần.

## 2. Các kênh đầu tư

Cổ phiếu, trái phiếu và bitcoin mới là ba trong số các kênh thường gặp. Bảng này là bản đồ đầy đủ hơn:

| Kênh | Thực ra bạn đang làm gì | Lãi đến từ đâu | Thường mất tiền vì | Ở Việt Nam | Bài |
|---|---|---|---|---|---|
| Tiết kiệm | cho ngân hàng vay | lãi suất | lạm phát cao hơn lãi suất | được phép | [B1](b-cac-kenh/01-tiet-kiem.md) |
| Trái phiếu chính phủ | cho nhà nước vay | lãi định kỳ | lãi suất tăng làm trái phiếu cũ mất giá | được phép | [B2](b-cac-kenh/02-trai-phieu-chinh-phu.md) |
| Trái phiếu doanh nghiệp | cho công ty vay | lãi cao hơn ngân hàng | công ty không trả được nợ | có điều kiện | [B3](b-cac-kenh/03-trai-phieu-doanh-nghiep.md) |
| Cổ phiếu | mua một phần công ty | lợi nhuận tăng, cổ tức | công ty làm ăn kém, hoặc mua quá đắt | được phép | [B4](b-cac-kenh/04-co-phieu.md) |
| Chỉ số, quỹ mở, ETF | mua một rổ nhiều công ty | như cổ phiếu, chia nhỏ rủi ro | cả thị trường giảm, phí ăn dần | được phép | [B5](b-cac-kenh/05-vn-index.md), [B6](b-cac-kenh/06-quy-mo-etf.md) |
| Vàng | giữ một thứ hiếm | người sau trả giá cao hơn | chênh lệch mua bán, giá đứng yên nhiều năm | được phép ở nơi có giấy phép | [B7](b-cac-kenh/07-vang.md) |
| Bất động sản | mua đất, nhà | tiền thuê, giá tăng | vay quá nhiều, cần bán mà không ai mua | được phép | [B8](b-cac-kenh/08-bat-dong-san.md) |
| Ngoại tệ, cổ phiếu nước ngoài | giữ tiền và tài sản nước khác | tỷ giá, công ty nước ngoài tăng trưởng | tỷ giá đi ngược, vướng quy định | có điều kiện | [B9](b-cac-kenh/09-ngoai-te-co-phieu-nuoc-ngoai.md) |
| Bitcoin | giữ một tài sản số có số lượng giới hạn | người sau trả giá cao hơn | giá dao động rất mạnh, mất khóa, sàn sập | đang thí điểm, chưa có sàn được cấp phép | [B10](b-cac-kenh/10-bitcoin.md) |
| Crypto khác, stablecoin | tùy từng đồng | tùy từng đồng | dự án bỏ hoang, lừa đảo | như bitcoin | [B11](b-cac-kenh/11-ethereum-stablecoin.md) |
| Phái sinh, chứng quyền | cược vào giá của thứ khác | đoán đúng chiều | đòn bẩy, mất hết vốn rất nhanh | được phép qua công ty chứng khoán | [B12](b-cac-kenh/12-phai-sinh.md) |
| Hưu trí, bảo hiểm liên kết đầu tư | góp dài hạn | quỹ đầu tư thay bạn | phí những năm đầu, rút sớm | được phép | [B13](b-cac-kenh/13-huu-tri-bao-hiem.md) |
| Sàn forex, sàn vàng quốc tế | cược giá trên một sàn không phép | đoán đúng chiều | sàn lừa đảo, bị phạt, không ai bảo vệ | **chưa được phép** | [E4](e-con-nguoi/04-kenh-trai-phep-va-an-tu.md) |

Cột "Ở Việt Nam" là tình trạng ngày 25/12/2026. Chi tiết, mức phạt và nguồn ở trang [Kênh nào hợp pháp ở Việt Nam](phap-ly.md).

Ba kênh nên hiểu trước là **tiết kiệm, quỹ và vàng**. Tiết kiệm là mốc để so mọi kênh khác: một kênh rủi ro mà không hơn được lãi tiết kiệm thì chịu rủi ro để làm gì?

## 3. Mỗi bài viết theo khuôn nào

1. **Tình huống:** một câu bạn sẽ nghe ở công ty. Ví dụ: "Fed tăng lãi suất nên hôm nay đỏ hết".
2. **Ví dụ bằng tiền:** luôn là 100 triệu, tính tay được, chỉ cộng trừ nhân chia.
3. **Gọi tên khái niệm:** thuật ngữ chỉ xuất hiện sau khi bạn đã hiểu ý.
4. **Pháp lý ở Việt Nam:** có ở mọi bài nói về một kênh đầu tư. Kênh này có được phép không, mua qua ai thì đúng luật, phạm lỗi gì thì bị phạt. Luôn ghi ngày tra và nguồn.
5. **Liên hệ với data science:** khái niệm này tương ứng với gì bạn đã biết (phương sai, tương quan, overfitting).
6. **Ba điều cần nhớ**, và **một câu để góp chuyện**.
7. **Tự kiểm tra:** ba câu hỏi, đáp án ngay bên dưới.

Mỗi bài đọc khoảng 10 đến 20 phút. Code nằm riêng ở cuối bài, không chạy cũng hiểu được bài.

## 4. Chương trình chi tiết

Tổng cộng 61 bài và 3 phụ lục, tất cả đã viết xong.

### Mở đầu

| Bài | Nội dung |
|---|---|
| [0](index.md) | Chuyện 100 triệu của năm 2026, và bốn câu hỏi cần đặt cho mọi kênh: ở Việt Nam có được phép không, lãi từ đâu, mất vì đâu, khi cần có rút được không |

### Phần A. Tiền, thời gian và rủi ro

| Bài | Nội dung | Ví dụ nhỏ |
|---|---|---|
| [A1](a-nen-tang/01-lam-phat.md) | Lạm phát | Vật giá tăng 3% một năm: 100 triệu cất tủ, sau 10 năm chỉ mua được lượng hàng bằng 74 triệu bây giờ |
| [A2](a-nen-tang/02-lai-kep.md) | Lãi suất và lãi kép | 7% một năm trong 10 năm: 100 triệu thành 197 triệu, không phải 170 |
| [A3](a-nen-tang/03-gia-tri-hien-tai.md) | Tiền hôm nay và tiền ngày mai | 107 triệu năm sau đáng giá 100 triệu hôm nay, nếu lãi suất là 7% |
| [A4](a-nen-tang/04-rui-ro.md) | Rủi ro | Mất 50% thì phải lãi 100% mới về lại chỗ cũ |
| [A5](a-nen-tang/05-da-dang-hoa.md) | Đa dạng hóa | Hai tài sản cùng dao động 20% và không liên quan nhau: chia đôi tiền thì chỉ còn dao động 14% |
| [A6](a-nen-tang/06-truoc-khi-dau-tu.md) | Việc nên làm trước khi đầu tư | Nợ thẻ 20 triệu, trả tối thiểu 5% mỗi tháng: 11 năm sau vẫn còn nợ gần 1 triệu |

### Phần B. Từng kênh đầu tư

| Bài | Nội dung | Ví dụ nhỏ |
|---|---|---|
| [B1](b-cac-kenh/01-tiet-kiem.md) | Tiết kiệm, và lãi suất do ai quyết định | Lãi 5%, lạm phát 3%: thực ra chỉ giàu lên khoảng 2% |
| [B2](b-cac-kenh/02-trai-phieu-chinh-phu.md) | Trái phiếu chính phủ | Trái phiếu 10 năm trả lãi 5%. Lãi suất thị trường lên 7% thì nó chỉ còn bán được khoảng 86 |
| [B3](b-cac-kenh/03-trai-phieu-doanh-nghiep.md) | Trái phiếu doanh nghiệp, cho vay ngang hàng | Lãi 10% nhưng có 5% khả năng mất 60% vốn: trung bình chỉ còn 6,5% |
| [B4](b-cac-kenh/04-co-phieu.md) | Cổ phiếu | Quán cà phê chia thành 100 phần, bạn mua 1 phần |
| [B5](b-cac-kenh/05-vn-index.md) | VN-Index và các chỉ số | "Thị trường tăng 1%" được tính ra sao, vì sao cổ phiếu của bạn vẫn giảm |
| [B6](b-cac-kenh/06-quy-mo-etf.md) | Quỹ mở và ETF | Lãi 8% một năm nhưng mất 2% phí: sau 20 năm nhận ít hơn 31% |
| [B7](b-cac-kenh/07-vang.md) | Vàng | SJC ngày 24/12/2026 mua vào 131,5, bán ra 135,5: vừa mua xong đã lỗ 3% |
| [B8](b-cac-kenh/08-bat-dong-san.md) | Bất động sản | Nhà 3 tỷ, vay 2 tỷ lãi 10%: giá phải tăng gần 7% mỗi năm mới đủ trả lãi |
| [B9](b-cac-kenh/09-ngoai-te-co-phieu-nuoc-ngoai.md) | Ngoại tệ và cổ phiếu nước ngoài | Cổ phiếu Mỹ tăng 8%, USD tăng 3%: tính ra tiền Việt lãi 11,2% |
| [B10](b-cac-kenh/10-bitcoin.md) | Bitcoin | Từ đỉnh khoảng 124.700 USD xuống 47.000 USD là mất 62%. Muốn về đỉnh phải tăng 165% |
| [B11](b-cac-kenh/11-ethereum-stablecoin.md) | Ethereum, stablecoin và phần còn lại của crypto | Đồng 1 USD luôn giá 1 USD nhờ đâu, và khi nào thì không |
| [B12](b-cac-kenh/12-phai-sinh.md) | Hợp đồng tương lai, quyền chọn, chứng quyền, hợp đồng hàng hóa | Đặt cọc 20 để giữ vị thế 100: thị trường giảm 10% là mất nửa tiền cọc |
| [B13](b-cac-kenh/13-huu-tri-bao-hiem.md) | Hưu trí tự nguyện và bảo hiểm liên kết đầu tư | Cách đọc bảng minh họa quyền lợi và tìm dòng phí |
| [B14](b-cac-kenh/14-so-sanh-cac-kenh.md) | So sánh tất cả các kênh | Năm năm từ 2022 tới 2026: tiết kiệm lãi 31%, VN-Index 5%, vàng SJC 113%. Đổi năm bắt đầu thì thứ hạng đổi hẳn |

Bài nào trong phần này cũng có mục **Pháp lý ở Việt Nam**. Tình trạng hiện nay của từng kênh đã có ở trang [Kênh nào hợp pháp ở Việt Nam](phap-ly.md).

### Phần C. Thị trường vận hành ra sao

| Bài | Nội dung | Ví dụ nhỏ |
|---|---|---|
| [C1](c-thi-truong/01-mua-mot-co-phieu.md) | Mua một cổ phiếu, từ lúc bấm nút tới lúc về tài khoản | Người bán chào 20.000, mua 1.000 cổ phiếu thì trả trung bình 20.065 |
| [C2](c-thi-truong/02-ai-tren-thi-truong.md) | Những ai đang ở trên thị trường | Khối ngoại bán ròng 136 nghìn tỷ thì người trong nước mua ròng đúng 136 nghìn tỷ |
| [C3](c-thi-truong/03-co-tuc-phat-hanh-them.md) | Cổ tức, chia tách, phát hành thêm, IPO | Giá từ 100 xuống 50 sau một đêm mà không ai mất đồng nào |
| [C4](c-thi-truong/04-margin-ban-khong.md) | Margin và bán khống | Có 100, vay thêm 100. Cổ phiếu giảm 30% thì bạn mất 60% |
| [C5](c-thi-truong/05-lai-suat-fed.md) | Lãi suất, Fed và tỷ giá | Một cuộc họp ở Mỹ ảnh hưởng tới chứng khoán Việt Nam qua những bước nào |
| [C6](c-thi-truong/06-dong-von-ngoai.md) | Dòng vốn ngoại và chuyện nâng hạng | FTSE Russell nâng hạng Việt Nam từ 21/9/2026, vì sao chỉ số vẫn giảm |
| [C7](c-thi-truong/07-san-crypto-vi-khoa.md) | Sàn crypto, ví và khóa | "Not your keys, not your coins" nghĩa là gì |

### Phần D. Đắt hay rẻ

| Bài | Nội dung | Ví dụ nhỏ |
|---|---|---|
| [D1](d-dat-hay-re/01-bao-cao-tai-chinh.md) | Đọc báo cáo tài chính trong 10 phút | Quán cà phê có lãi trên giấy mà vẫn hết tiền mặt |
| [D2](d-dat-hay-re/02-pe-pb-roe.md) | P/E, P/B, ROE | P/E bằng 12: trả 12 đồng để mua 1 đồng lợi nhuận mỗi năm |
| [D3](d-dat-hay-re/03-dong-tien.md) | Định giá bằng dòng tiền | Nhận 10 triệu mỗi năm mãi mãi, lãi suất 10%: đáng giá 100 triệu |
| [D4](d-dat-hay-re/04-phan-tich-ky-thuat.md) | Phân tích kỹ thuật | Nến, MA, RSI nói gì, và bằng chứng ủng hộ mạnh yếu tới đâu |
| [D5](d-dat-hay-re/05-tu-chon-hay-mua-ca.md) | Tự chọn cổ phiếu hay mua cả thị trường | Vì sao phần lớn quỹ chủ động khó thắng chỉ số về lâu dài |
| [D6](d-dat-hay-re/06-alpha-beta-factor.md) | Alpha, beta và factor | Beta 1,2: thị trường giảm 10% thì cổ phiếu thường giảm khoảng 12% |

### Phần E. Con người và những cái bẫy

| Bài | Nội dung |
|---|---|
| [E1](e-con-nguoi/01-tam-ly.md) | FOMO, gồng lỗ, chốt lời non: những lỗi tâm lý gần như ai cũng mắc |
| [E2](e-con-nguoi/02-nhan-dien-lua-dao.md) | Nhận diện lừa đảo: cam kết lãi cố định, nhóm phím hàng, sàn forex trái phép, app giả |
| [E3](e-con-nguoi/03-nhung-cu-sap.md) | Những cú sập được nhắc mãi: 2008, COVID 2020, trái phiếu doanh nghiệp 2022, FTX 2022, năm 2026 |
| [E4](e-con-nguoi/04-kenh-trai-phep-va-an-tu.md) | Kênh trái phép và án tù: cùng một cái sàn, ai có thể đi tù, ai là người bị hại, luật đổi gì từ 1/3/2027 |

### Phần F. Theo kịp câu chuyện ở công ty

| Bài | Nội dung |
|---|---|
| [F1](f-theo-kip/01-tu-dien.md) | Từ điển những câu hay nghe: "múa bên trăng", "đu đỉnh", "cắt lỗ", "gom hàng", "dead cat bounce" |
| [F2](f-theo-kip/02-doc-ban-tin.md) | Đọc một bản tin thị trường, từng câu một: câu nào là dữ kiện, câu nào là ý kiến |
| [F3](f-theo-kip/03-thoi-quen-15-phut.md) | Thói quen 15 phút mỗi tuần để không bị lạc hậu |

### Phần G. Bài toán cho data scientist

Mỗi bài trả lời năm câu: ai cần, dữ liệu gì, nhãn là gì, đo bằng metric nào, người mới hay sai ở đâu.

| Bài | Bài toán | Điều dễ làm sai |
|---|---|---|
| [G1](g-bai-toan/01-ban-do.md) | Bản đồ các bài toán | Tưởng tài chính chỉ có "dự đoán giá cổ phiếu" |
| [G2](g-bai-toan/02-du-lieu-gia.md) | Dữ liệu giá | Cổ phiếu chia tách, model tưởng giá sập 50% |
| [G3](g-bai-toan/03-nguon-du-lieu.md) | Nguồn dữ liệu | Chỉ có dữ liệu của các công ty còn trên sàn tới nay |
| [G4](g-bai-toan/04-du-bao-gia.md) | Dự báo giá | Khoe $R^2=0{,}99$, trong khi chép lại giá hôm qua cũng được 0,99 |
| [G5](g-bai-toan/05-dao-dong.md) | Dự báo độ dao động | Đang giật mạnh thì tưởng sẽ giật mạnh y như vậy mãi |
| [G6](g-bai-toan/06-backtest.md) | Backtest | Thử 200 chiến lược **ngẫu nhiên**, cái may nhất vẫn trông như thiên tài |
| [G7](g-bai-toan/07-phan-bo-danh-muc.md) | Phân bổ danh mục | Bộ tối ưu dồn hết tiền vào chỗ ước lượng sai nhiều nhất |
| [G8](g-bai-toan/08-do-rui-ro.md) | Đo rủi ro: VaR, stress test | Con số "99% số ngày không lỗ quá" im lặng về 1% còn lại |
| [G9](g-bai-toan/09-ml-tim-alpha.md) | Tìm alpha bằng machine learning | Dùng nhầm dữ liệu của tương lai |
| [G10](g-bai-toan/10-tin-dung.md) | Chấm điểm tín dụng | 3% khách vỡ nợ: đoán "ai cũng tốt" đã đúng 97% |
| [G11](g-bai-toan/11-gian-lan.md) | Gian lận, rửa tiền, thao túng giá, dữ liệu on-chain | Kẻ gian đổi cách làm ngay khi model chạy |
| [G12](g-bai-toan/12-nlp-llm.md) | Đọc tin tức và báo cáo bằng NLP, LLM | LLM đã "nhớ" kết quả trong quá khứ nên backtest đẹp giả |
| [G13](g-bai-toan/13-khop-lenh.md) | Khớp lệnh và tạo lập thị trường | Lệnh của chính mình làm giá chạy |
| [G14](g-bai-toan/14-san-pham.md) | Sản phẩm của app chứng khoán, ngân hàng: gợi ý, churn, uplift | Tối ưu số lần giao dịch có thể làm hại khách |
| [G15](g-bai-toan/15-nghe.md) | Nghề: các vai trò, kỹ năng cần có, cách chuyển ngành | Học toán cao trước khi biết một cổ phiếu là gì |

### Phần H. Dự án thực hành

| Bài | Dự án | Dùng kiến thức từ |
|---|---|---|
| [H1](h-du-an/01-danh-muc-ao.md) | Danh mục giả lập 100 triệu tiền ảo, theo dõi 3 tháng | A, B |
| [H2](h-du-an/02-dashboard.md) | Dashboard so sánh các kênh, tự cập nhật | B14, G3 |
| [H3](h-du-an/03-backtest.md) | Một backtest trung thực, có phí, thuế và kiểm định | C1, G6 |
| [H4](h-du-an/04-tin-dung.md) | Mô hình chấm điểm tín dụng từ đầu tới cuối | G10 |
| [H5](h-du-an/05-hoi-dap-bao-cao.md) | Hỏi đáp trên báo cáo tài chính bằng LLM, có trích dẫn trang | D1, G12 |

### Phụ lục

| | Nội dung |
|---|---|
| [P1](phu-luc/01-cong-thuc.md) | Mọi công thức trong một trang, kèm ví dụ bằng số |
| [P2](phu-luc/02-thue-phi.md) | Thuế, phí và quy định ở Việt Nam, có ngày cập nhật và link văn bản gốc |
| [P3](phu-luc/03-nguon-hoc.md) | Sách, khóa học, nguồn dữ liệu nên dùng |

## 5. Học theo đường nào

**Đường nhanh, 10 bài, khoảng một tuần.** Đủ để nghe hiểu phần lớn câu chuyện ở công ty:

[0](index.md) → [A1](a-nen-tang/01-lam-phat.md) → [A4](a-nen-tang/04-rui-ro.md) → [B1](b-cac-kenh/01-tiet-kiem.md) → [B4](b-cac-kenh/04-co-phieu.md) → [B6](b-cac-kenh/06-quy-mo-etf.md) → [B7](b-cac-kenh/07-vang.md) → [B10](b-cac-kenh/10-bitcoin.md) → [C5](c-thi-truong/05-lai-suat-fed.md) → [F1](f-theo-kip/01-tu-dien.md)

**Đường của data scientist.** Học đường nhanh trước, rồi đọc phần G, trong đó sáu bài đầu nên đọc liền nhau:

[G1](g-bai-toan/01-ban-do.md) → [G2](g-bai-toan/02-du-lieu-gia.md) → [G3](g-bai-toan/03-nguon-du-lieu.md) → [G4](g-bai-toan/04-du-bao-gia.md) → [G5](g-bai-toan/05-dao-dong.md) → [G6](g-bai-toan/06-backtest.md)

Từ G7 tới G15 thì chọn bài gần với việc của mình. Sau đó làm **một** dự án ở phần H.

Đọc thêm [A5](a-nen-tang/05-da-dang-hoa.md) để thấy đa dạng hóa giống ensemble ở chỗ nào. Muốn hiểu dữ liệu giá sinh ra thế nào thì đọc [C1](c-thi-truong/01-mua-mot-co-phieu.md) và [C3](c-thi-truong/03-co-tuc-phat-hanh-them.md).

**Đường đầy đủ.** Đi từ trên xuống. Phần G không cần đợi hết phần D: bài nào cần gì thì đầu bài có ghi.

## 6. Nguồn của các con số thị trường

Giá và lãi suất: xem trang [Nguồn số liệu](nguon-so-lieu.md). Riêng lịch nâng hạng của FTSE Russell: [VnEconomy](https://vneconomy.vn/ftse-russell-cong-bo-lo-trinh-chi-tiet-nang-hang-va-danh-sach-32-co-phieu-du-kien-vao-ro-ftse-geis.htm)
