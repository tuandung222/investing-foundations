# Nguồn số liệu

Các con số thị trường trong repo có ngày và nguồn ghi ở đây. Con số nào trong bài có ghi "ví dụ giả định" thì chỉ để minh họa.

Thư mục `du-lieu` chỉ giữ vài bảng nhỏ, gồm vài mốc giá do repo ghi lại kèm nguồn, và hai bộ dữ liệu có giấy phép mở (UCI, World Bank). Các bảng giá dài là dữ liệu của bên khác, nên repo **không đăng lại**. Bạn tự tải về máy bằng `uv run python scripts/tai_du_lieu.py`, dùng cho việc học của mình.

## Báo lỗi và yêu cầu gỡ nội dung

Repo có rất nhiều con số, nên có thể còn chỗ sai hoặc đã cũ. Bạn thấy chỗ sai, hoặc cho rằng một đoạn nào đó ảnh hưởng tới mình hay tổ chức của mình, thì hãy viết ở [mục Issues của repo trên GitHub](https://github.com/tuandung222/investing-foundations/issues). Ghi tên bài và câu cần xem lại là đủ. Ai cũng đọc được mục Issues, nên đừng ghi thông tin riêng tư ở đó. Đoạn nào bị báo là ảnh hưởng tới người khác sẽ được ẩn trước, xem lại sau.

## Giá cuối năm

| Ngày | VN-Index | SJC mua vào | SJC bán ra | Bitcoin (USD) | USD mua vào | USD bán ra |
|---|---:|---:|---:|---:|---:|---:|
| 31/12/2021 | 1.498,28 | 60,95 | 61,65 | 46.211 | 22.610 | 22.920 |
| 31/12/2022 | 1.007,09 | 66,00 | 67,00 | 16.530 | 23.380 | 23.730 |
| 31/12/2023 | 1.129,93 | 71,00 | 74,00 | 42.288 | 24.050 | 24.420 |
| 31/12/2024 | 1.266,78 | 82,20 | 84,20 | 93.354 | 25.221 | 25.551 |
| 31/12/2025 | 1.784,49 | 150,80 | 152,80 | 87.498 | 26.047 | 26.377 |
| 24/12/2026 | 1.571,11 | 131,50 | 135,50 | 47.003 | 25.740 | 26.150 |

Giá vàng tính bằng triệu đồng một lượng, lấy lần cập nhật cuối trong ngày. "Mua vào" là giá tiệm hoặc ngân hàng mua lại của khách. VN-Index lấy phiên cuối cùng của năm, giá vàng của năm 2023 lấy ngày 30/12.

- **VN-Index:** [2021](https://tuoitre.vn/chung-khoan-tang-gan-395-diem-chi-trong-nam-2021-20211231123038797.htm), [2022](https://viettimes.vn/vn-index-chot-nam-2022-o-muc-1007-diem-post162991.html), [2023](https://vnexpress.net/vn-index-chot-nam-tang-12-4695064.html), [2024](https://www.dnse.com.vn/senses/tin-tuc/vn-index-tang-hon-12-trong-nam-2024-34063670), [2025](https://www.dnse.com.vn/senses/tin-tuc/vn-index-chot-nam-2025-o-muc-178449-diem-35176281), [24/12/2026](https://baomoi.com/ap-luc-ban-thao-lan-rong-vn-index-mat-gan-35-diem-c56838801.epi)
- **Vàng miếng SJC:** bảng giá theo ngày của Công ty SJC, lưu tại [webgia.com](https://webgia.com/gia-vang/sjc/31-12-2025.html). Đổi ngày trong đường link để xem ngày khác.
- **Bitcoin:** giá đóng cửa theo ngày của cặp BTC-USD trên [Coinbase Exchange](https://docs.cdp.coinbase.com/exchange/reference/exchangerestapi_getproductcandles). Bitcoin giao dịch suốt ngày đêm và sàn tính ngày theo giờ UTC. Vì vậy dòng 24/12/2026 dùng giá đóng cửa ngày 23/12 theo giờ UTC, tức 7 giờ sáng 24/12 ở Việt Nam.
- **USD:** tỷ giá tiền mặt của [Vietcombank](https://www.vietcombank.com.vn/KHCN/Cong-cu-Tien-ich/Ty-gia), lần cập nhật cuối ngày. Khi tính bitcoin ra tiền Việt, bài giảng mua USD theo giá ngân hàng bán ra, rồi đổi lại theo giá ngân hàng mua vào.

## Lãi suất và lạm phát

| Con số | Giá trị | Nguồn |
|---|---:|---|
| Lãi suất tiết kiệm 12 tháng, Vietcombank, tháng 1/2026 | 5,2% | [Thị trường Tài chính Tiền tệ](https://thitruongtaichinhtiente.vn/lai-suat-tien-gui-tiet-kiem-vietcombank-thang-1-2026-75917.html) |
| CPI bình quân 11 tháng 2026 | 4,44% | [Báo Xây dựng](https://baoxaydung.vn/cpi-thang-11-giam-141-so-voi-thang-truoc-192261203105237711.htm) |
| CPI tháng 11/2026 so với tháng 12/2025 | 2,94% | như trên |
| CPI tháng 11/2026 so với tháng 10/2026 | $-1{,}41\%$ | như trên |
| CPI tháng 11/2026 so với tháng 11/2025 | 3,14% | như trên |
| CPI tháng 12 so với tháng 12 năm trước | 2022: 4,55%, 2023: 3,58%, 2024: 2,94%, 2025: 3,48% | Cục Thống kê: [2022](https://www.nso.gov.vn/?p=41726), [2023](https://www.nso.gov.vn/?p=47267), [2024](https://www.nso.gov.vn/?p=54717), [2025](https://www.nso.gov.vn/du-lieu-va-so-lieu-thong-ke/2026/01/thong-cao-bao-chi-ve-tinh-hinh-gia-thang-muoi-hai-quy-iv-va-nam-2025/) |
| Mục tiêu lạm phát 2026 | 4,5% | [Báo Đầu tư](https://baodautu.vn/gia-ca-duoc-kiem-soat-tot-ap-luc-lam-phat-da-giam-d753302.html) |
| Lạm phát từng năm, 2004 đến 2025 | trong `du-lieu/lam-phat.csv` | [The World Bank: World Development Indicators: International Financial Statistics, IMF](https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG?locations=VN), giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

**Giá cả tăng khoảng 19% từ cuối 2021 tới cuối 2026** là số repo tự tính, bằng cách nhân dồn các mức tăng từ tháng 12 tới tháng 12: 4,55%, 3,58%, 2,94%, 3,48%, và 2,94% của 11 tháng đầu năm 2026.

## Giá theo tháng và những lần giảm sâu

Dùng ở các bài A4, B4, B6, B7 và B10, lấy ngày 24/12/2026. Bảng giá theo tháng từ 8/2017 nằm ở `du-lieu/tai-ve/gia-cuoi-thang.csv` sau khi bạn chạy `uv run python scripts/tai_du_lieu.py`. Repo không đăng lại bảng này, vì đó là dữ liệu của bên khác. Ngày và mức giá của các lần giảm sâu nằm ở `du-lieu/lan-giam-sau.csv`.

- **VN-Index, VN30 và quỹ E1VFVN30:** giá đóng cửa theo ngày từ biểu đồ của [VNDIRECT](https://www.vndirect.com.vn/).
- **Vàng thế giới:** hợp đồng tương lai vàng trên sàn COMEX, mã GC=F của [Yahoo Finance](https://finance.yahoo.com/quote/GC=F/history/). Giá này lệch một chút so với giá giao ngay trên báo.
- **Bitcoin:** giá đóng cửa theo ngày trên Coinbase, như bảng ở đầu trang.
- **Đợt vàng thế giới giảm 44%:** giá đóng cửa COMEX ngày 22/8/2011 là 1.888,7 USD, ngày 17/12/2015 là 1.050,8 USD, và về lại mức cũ ngày 23/7/2020, cũng từ Yahoo Finance.
- **Mức dao động** ở bài A4 là độ lệch chuẩn của mức thay đổi từng tháng, repo tự tính.
- **Phần chênh vàng SJC** ở bài B7 do repo tự tính: giá COMEX đổi ra lượng (37,5 gam) và nhân với giá USD bán ra của Vietcombank.
- **Mua đều mỗi tháng** ở bài B6: mua theo giá đóng cửa cuối tháng, từ tháng 1/2022 tới tháng 11/2026, chưa tính phí mua.

## Tiết kiệm (bài B1)

| Con số | Nguồn |
|---|---|
| Lãi suất 12 tháng của 33 ngân hàng, 21/12/2026 | [VnEconomy](https://vneconomy.vn/lai-suat-tiet-kiem-thang-122026-chi-con-3-ngan-hang-niem-yet-7nam-ky-han-12-thang.htm) |
| Lãi thực nhận có nơi vượt 9% khi cộng ưu đãi, 13/12/2026 | [Pháp luật Doanh nhân](https://doanhnhan.baophapluat.vn/lai-suat-tien-gui-thuc-te-cuoi-nam-vuot-9-nam-nhom-khach-hang-dac-biet-cham-moc-10-nam.html) |
| Một số ngân hàng giảm lãi gần cuối tháng 12/2026 | [CafeF](https://cafef.vn/lai-suat-lien-ngan-hang-giam-manh-them-nhieu-ngan-hang-ha-lai-suat-huy-dong-188261221091716596.chn) |
| Trần 4,75% cho kỳ hạn dưới 6 tháng, ghi nhận tới 23/6/2026 | [Sức khỏe và Đời sống](https://phapluat.suckhoedoisong.vn/lai-suat-ngan-hang-23-6-2026-18-nha-bang-niem-yet-muc-tran-4-75-ky-han-duoi-6-thang-278914.html) |
| Rút trước hạn hưởng lãi không kỳ hạn | [Người Quan Sát](https://nguoiquansat.vn/rut-tien-tiet-kiem-truoc-ky-han-co-duoc-lai-khong-89322.html) |
| Tiền cho vay tăng nhanh hơn tiền gửi | [Công Thương](https://congthuong.vn/nhung-yeu-to-nao-gay-suc-ep-len-mat-bang-lai-suat-nam-2026-437376.html) |
| Bảo hiểm tiền gửi 350 triệu, từ 13/7/2026 | [Bảo hiểm tiền gửi Việt Nam](https://div.gov.vn/tu-ngay-13-7-2026-han-muc-chi-tra-tien-bao-hiem-cua-bao-hiem-tien-gui-viet-nam-la-350-trieu-dong) |
| Vụ trái phiếu An Đông | [Báo Đầu tư](https://baodautu.vn/bach-tuoc-tung-voi-42000-nguoi-bi-boc-hoi-30000-ty-dong---bai-1-chi-voi-mot-an-dong-40000-thuong-de-thanh-kho-chu-d215458.html). Số tiền đã trả tới 30/10/2026: [Dân trí](https://dantri.com.vn/phap-luat/thi-hanh-an-da-tra-gan-14000-ty-dong-cho-trai-chu-vu-truong-my-lan-20261030094727661.htm) |
| Rút trước hạn với chứng chỉ tiền gửi | [Techcombank](https://techcombank.com/thong-tin/blog/chung-chi-tien-gui-co-duoc-rut-truoc-han) |

## Cổ phiếu và quỹ (bài B4, B6)

| Con số | Nguồn |
|---|---|
| P/E của VN-Index đầu tháng 12/2026 | [Pháp luật Doanh nhân](https://doanhnhan.baophapluat.vn/dinh-gia-vn-index-lui-ve-p-e-10-3-lan-va-ky-vong-nhip-hoi-phuc-ky-thuat-thu-thach-moc-1-700-diem-trong-tuan-dau-thang-12.html), [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/chung-khoan-thang-12-tim-diem-tua-phuc-hoi-truoc-them-nam-2027-208008.html) |
| Lợi nhuận 9 tháng của FPT | [CafeF](https://cafef.vn/fpt-lai-hon-2700-ty-trong-quy-3-tiep-tuc-lap-ky-luc-moi-188261021093213162.chn). Doanh thu nước ngoài và hợp đồng ký mới theo quý: [Bloomberg Businessweek Việt Nam, 28/10/2026](https://bbw.vn/fpt-lap-ky-luc-loi-nhuan-hon-2700-ti-nhung-thi-truong-van-hoai-nghi-tiem-nang-tang-truong-61201.html). Giá cổ phiếu lấy từ biểu đồ VNDIRECT, đã điều chỉnh theo cổ tức |
| VN-Index bỏ nhóm Vingroup, trung vị cổ phiếu, 4 và 24 trên 30 quỹ | thống kê của Chứng khoán Rồng Việt, qua [Vietnam.vn](https://www.vietnam.vn/quy-dau-tu-co-phieu-nao-dang-chien-thang-thi-truong) |
| VN-Index bỏ nhóm Vingroup theo cách tính của Chứng khoán MB, 11/12/2026 | [CafeF](https://cafef.vn/vn-index-chi-giam-7-vi-sao-nhieu-nha-dau-tu-van-thua-lo-nang-188261215142609891.chn) |
| 41 trên 66 quỹ thắng VN-Index năm 2024 | [VnEconomy](https://vneconomy.vn/bi-rut-rong-ky-luc-trong-nam-2024-nhieu-quy-co-phieu-hieu-suat-van-tang-gap-doi-gap-ba-vn-index.htm) |
| Cổ phiếu chuyển từ sàn Hà Nội sang HOSE từ 28/12/2026 | [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/hose-cong-bo-quy-dinh-giao-dich-co-phieu-chuyen-san-tu-hnx-208415.html) |
| Quỹ chủ động ở Mỹ thua S&P 500 trong 15 năm | báo cáo SPIVA, qua [The Realigned](https://therealigned.com/rethink/can-most-fund-managers-beat-the-market) |
| Phí và cách tính cổ tức của E1VFVN30 | [Dragon Capital](https://dautu.dragoncapital.com.vn/product/etf/e1vfvn30) |
| Lô lẻ, giờ giao dịch | [VNDIRECT](https://www.vndirect.com.vn/cmsupload/beta/VNDIRECT-KRX.pdf) |
| Thuế 0,1% và 5% | [Luật 109/2025/QH15](https://luatsutonghop.com/luat-thue-thu-nhap-ca-nhan-luat-so-109-2025-qh15/) |

## Vàng và bitcoin (bài B7, B10)

| Con số | Nguồn |
|---|---|
| Giá vàng thế giới từ đỉnh tới 23/12/2026, và lý do giảm | [CNBC](https://www.cnbc.com/2026/12/23/gold-price-today-federal-reserve-metals.html) |
| Đỉnh vàng SJC gần 192 triệu, cuối tháng 1/2026 | [CafeF](https://cafef.vn/gia-vang-trai-qua-nam-2026-day-song-gio-nguoi-mua-dinh-lo-lai-the-nao-188261220181020288.chn) |
| Lượng vàng các ngân hàng trung ương mua | [Hội đồng Vàng Thế giới](https://www.gold.org/goldhub/research/gold-demand-trends/gold-demand-trends-full-year-2025/central-banks) |
| Vì sao vàng tăng mạnh năm 2025 | [Kinh tế Sài Gòn](https://thesaigontimes.vn/2025-nam-bung-no-cua-gia-vang/). Quý II/2026: [CafeF](https://cafef.vn/ai-dang-dan-dat-lan-song-mua-vang-moi-188260814123845361.chn) |
| So sánh phần chênh SJC với cách tính của báo chí (18,2 triệu ngày 18/12/2026) | [Dân trí](https://dantri.com.vn/kinh-doanh/gia-vang-mieng-sjc-chenh-voi-gia-the-gioi-hon-18-trieu-dongluong-20261218002126565.htm) |
| Chưa thu thuế vàng miếng | [Báo Đầu tư](https://baodautu.vn/chua-thu-thue-doi-voi-hoat-dong-chuyen-nhuong-vang-mieng-tu-ngay-172026-d631461.html) |
| Bitcoin thứ 20 triệu, phần thưởng 3,125 | [The Block](https://www.theblock.co/post/392660/bitcoin-mined-supply-hits-20-million-btc) |
| Bitcoin giảm đầu năm 2026 | [The Block](https://www.theblock.co/post/389344/bitcoin-slides-below-67000) |
| Đợt giảm đầu tháng 12/2026 | [CoinDesk](https://www.coindesk.com/business/2026/12/03/bitcoin-slid-on-a-cryptography-warning-that-never-said-which-systems-were-at-risk). Mức giảm tính từ giá đóng cửa theo ngày ở đầu trang |
| Vụ FTX | [Bộ Tư pháp Mỹ](https://www.justice.gov/archives/opa/pr/samuel-bankman-fried-sentenced-25-years-his-orchestration-multiple-fraudulent-schemes) |

## Lãi suất và Fed (bài C5)

| Con số | Nguồn |
|---|---|
| Lãi suất Fed từng thời điểm | [Federal Reserve](https://www.federalreserve.gov/monetarypolicy/openmarket.htm) |
| Kỳ họp 8 và 9/12/2026 | [Thông cáo của Fed](https://www.federalreserve.gov/newsevents/pressreleases/monetary20261209a.htm) |
| VN-Index từng phiên tháng 12/2026 | biểu đồ VNDIRECT, nằm ở `du-lieu/tai-ve/vn-index-theo-ngay.csv` sau khi tải |
| Dot plot, xác suất thị trường đoán trước, VN-Index từ 16/9 tới 8/12 | [TCBS](https://www.tcbs.com.vn/wp-content/uploads/2026/12/20261210_Danh_gia_ky_hop_FED_T12_2026.pdf) |
| 17 lần Fed tăng lãi suất và VN-Index | thống kê của Chứng khoán ABS, [Thời báo Tài chính Việt Nam, 10/12/2026](https://thoibaotaichinhvietnam.vn/fed-tang-lai-suat-chung-khoan-viet-nam-tung-phan-ung-ra-sao-208294.html) |
| Lãi suất tái cấp vốn 4,5% | TCBS như trên, tháng 12/2026 |

## Tiếng lóng và nâng hạng (bài F1)

- Phần lớn tiếng lóng đối chiếu với [bảng từ lóng của DNSE](https://www.dnse.com.vn/hoc/tuyen-tap-tu-long-chung-khoan).
- Khối ngoại bán ròng cả năm 2026, một phần do quỹ theo chỉ số cũ rút: TCBS, xem mục trên.
- Nâng hạng có hiệu lực từ 21/9/2026: [DFF](https://dff.vn/viet-nam-buoc-vao-nhom-thi-truong-moi-noi-thu-cap-tiep-can-he-chi-so-tham-chieu-hon-20000-ty-usd-p1789779100401.html).
- Phạt thao túng giá theo Nghị định 156/2020, Điều 5, 35 và 36. Mức 10 lần trong bài báo là của tổ chức, cá nhân là 5 lần: [Tạp chí Công Thương](https://tapchicongthuong.vn/phat-10-lan-khoan-thu-khi-thao-tung-thi-truong-chung-khoan-78030.htm). Nghị định 306/2025 sửa đổi, hiệu lực từ 9/1/2026: [Nhân Dân](https://nhandan.vn/sua-doi-quy-dinh-xu-phat-trong-linh-vuc-chung-khoan-post926500.html).

## Nền tảng (bài A2, A3, A5, A6)

Các phép tính nằm trong `scripts/tinh_phan_a.py`. Bảng thời gian nắm giữ ở bài A6 và tương quan với vàng ở bài A5 tính từ `du-lieu/tai-ve/gia-cuoi-thang.csv`. Thí nghiệm 404 cổ phiếu ở bài A5 dùng `hose-2021-theo-thang.csv` ở mục dưới. Tháng nào một mã không có giá thì giữ giá gần nhất trước đó, và lấy đúng số tiền ấy làm kết quả cuối nếu mã đã rời sàn.

| Con số | Nguồn |
|---|---|
| Lãi thẻ Techcombank 34,8% và 39,8% một năm | [Biểu lãi suất của Techcombank](https://techcombank.com/content/dam/techcombank/public-site/documents/vn-lai-suat-the-tin-dung.pdf), áp dụng cho sao kê sau ngày 20/12/2025 |
| Lãi thẻ VPBank 3,99% một tháng | [Biểu phí tháng 10/2026](https://www.vpbank.com.vn/-/media/vpbank-latest/tai-lieu-bieu-mau/bieu-phi/khcn/2026/BIEU-PHI-THE-TIN-DUNG-TAI-VPBANK---KHOI-KHCN-202610.pdf). Biểu phí không ghi đơn vị. Đơn vị theo tháng lấy từ [Báo Đầu tư, 12/2025](https://baodautu.vn/bay-no-tieu-dung-khi-lai-vay-vot-tang-manh-d448562.html) |
| Lãi vay mua nhà thả nổi và phí trả trước hạn | Thống kê của DKRA tại 11 ngân hàng, [Pháp luật Việt Nam, 12/12/2026](https://doanhnhan.baophapluat.vn/lai-suat-vay-mua-nha-tha-noi-cham-moc-18-nam-suc-mua-can-ho-vua-tui-tien-suy-giam.html) |
| Lãi 49,5% một năm tương đương lãi phẳng 2,4% một tháng | [Home Credit](https://www.homecredit.vn/blog/cach-tinh-lai-suat-vay-tieu-dung-tin-chap) |
| Phí chuyển đổi trả góp 4,2% | [Biểu phí Techcombank, tháng 5/2026](https://techcombank.com/content/dam/techcombank/public-site/documents/phu-luc-02-bieu-phi-danh-cho-khach-hang-hoi-vien-052026.pdf). Bảng của nhiều ngân hàng: [MoMo](https://www.momo.vn/blog/phi-chuyen-doi-tra-gop-c116dt2722) |
| Mức thanh toán tối thiểu khoảng 5% dư nợ | [Techcombank](https://techcombank.com/thong-tin/blog/thanh-toan-toi-thieu-the-tin-dung) |
| Lãi tối đa 20% một năm, tội cho vay lãi nặng từ 100%, vụ án "3.000 đồng một triệu một ngày" | [Báo Lào Cai, 9/10/2026](https://baolaocai.vn/cho-vay-3000-dongtrieungay-bi-khoi-to-phap-luat-quy-dinh-the-nao-post911474.html), [LuatVietnam](https://luatvietnam.vn/tin-phap-luat/toi-cho-vay-nang-lai-230-31808-article.html) |
| Mức trần 20% áp dụng cho bên nào | [Nghị quyết 01/2019/NQ-HĐTP](https://tapchitoaan.vn/nghi-quyet-so-01-2019-nq-hdtp-huong-dan-ap-dung-mot-so-quy-dinh-cua-phap-luat-ve-lai-lai-suat-phat-vi-pham) |
| Thỏa thuận cho vay phải ghi lãi quy đổi theo năm trên dư nợ thực tế | Điều 13 Thông tư 39/2016/TT-NHNN, [văn bản hợp nhất số 86, tháng 7/2026](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/86-vbhn-nhnn.pdf) |
| Câu "kỳ quan thứ tám" và Einstein | [Quote Investigator](https://quoteinvestigator.com/2019/09/09/interest/) |
| Cần ít nhất 30 tới 40 cổ phiếu | Statman (1987), [*How Many Stocks Make a Diversified Portfolio?*](https://www.cambridge.org/core/journals/journal-of-financial-and-quantitative-analysis/article/abs/how-many-stocks-make-a-diversified-portfolio/CE5CDF2C7225FC1E0EDE3E700A3C66A7) |
| Khoảng 4% số công ty tạo ra toàn bộ phần của cải tăng thêm | Bessembinder, [*Do Stocks Outperform Treasury Bills?*](https://wpcarey.asu.edu/sites/default/files/2021-10/do-stocks-outperform-treasury-bills.pdf) |
| Hơn 60% quỹ hưu trí của nhân viên Enron là cổ phiếu Enron | [Báo cáo của GAO](https://www.govinfo.gov/content/pkg/GAOREPORTS-GAO-02-480T/html/GAOREPORTS-GAO-02-480T.htm) |
| Quỹ dự phòng 3 tới 6 tháng chi tiêu | [VPBank](https://www.vpbank.com.vn/bi-kip-va-chia-se/retail-story-and-tips/others/quy-du-phong-tai-chinh-la-gi), [Techcombank](https://techcombank.com/thong-tin/blog/quy-du-phong-tai-chinh-la-gi) |
| Mức hưởng và thời gian hưởng bảo hiểm thất nghiệp | [LuatVietnam](https://luatvietnam.vn/bao-hiem/10-quy-dinh-moi-ve-bao-hiem-that-nghiep-tu-01-01-2026-nguoi-lao-dong-can-biet-563-103018-article.html), [VnEconomy](https://vneconomy.vn/dieu-chinh-muc-huong-tro-cap-that-nghiep-hang-thang-tu-ngay-1-1-2026.htm). Điều kiện và hạn nộp hồ sơ: [Báo Lào Cai](https://baolaocai.vn/quy-dinh-ve-dieu-kien-va-muc-huong-tro-cap-that-nghiep-trong-luat-viec-lam-post878980.html). Lương tối thiểu vùng từ 1/1/2027: [Nhân Dân](https://nhandan.vn/tang-muc-luong-toi-thieu-vung-tu-ngay-112027-post999945.html) |
| Nikkei vượt đỉnh năm 1989 vào ngày 22/2/2024 | [Reuters, đăng trên Yahoo Finance](https://sg.finance.yahoo.com/news/nikkei-soars-past-time-closing-015731144.html) |
| Tiền cần trong năm năm thì không để ở cổ phiếu | [Motley Fool](https://fool.com/the-ascent/banks/articles/the-smartest-way-to-save-for-near-term-goals/), [White Coat Investor](https://www.whitecoatinvestor.com/?p=229503) |

## Các kênh còn lại (bài B2, B3, B5, B8, B9, B11, B12, B13, B14)

Các phép tính nằm trong `scripts/tinh_phan_b.py`. Mọi nguồn được mở và đọc ngày 25/12/2026.

**Giá cuối năm của tài sản nước ngoài** nằm ở `du-lieu/tai-ve/gia-nuoc-ngoai-cuoi-nam.csv` sau khi tải: hai quỹ SPY (cổ phiếu Mỹ theo S&P 500) và TLT (trái phiếu chính phủ Mỹ trên 20 năm) lấy giá điều chỉnh theo cổ tức của [Yahoo Finance](https://finance.yahoo.com/quote/SPY/history/), lợi suất trái phiếu Mỹ 10 năm lấy từ [FRED](https://fred.stlouisfed.org/series/DGS10), ETH và SOL lấy từ Coinbase.

### Trái phiếu (B2, B3)

| Con số | Nguồn |
|---|---|
| Lãi trúng thầu 16/12/2026 và lợi suất 18/12/2026 của trái phiếu chính phủ | [Thị trường Tài chính Tiền tệ](https://thitruongtaichinhtiente.vn/kho-bac-nha-nuoc-sap-hoan-thanh-ke-hoach-phat-hanh-trai-phieu-chinh-phu-nam-2026-87878.html), dẫn Hiệp hội Thị trường trái phiếu (VBMA) |
| Ai giữ trái phiếu chính phủ | [Ngân hàng Phát triển Châu Á, 11/2026](https://asianbondsonline.adb.org/vietnam/market_summary/vn_market_summary_202611.pdf). Phần của Bảo hiểm xã hội: [AMRO](https://amro-asia.org/unlocking-vietnams-government-bond-market-through-broader-investor-base) |
| Lãi trúng thầu cuối 2022, 2023 | Báo cáo thường niên của VBMA: [2022](https://vbma.org.vn/storage/reports/April2024/VBMA_BAO%20CAO%20THUONG%20NIEN%202022%20-%20revised2.pdf), [2023](https://vbma.org.vn/storage/reports/March2025/VBMA_BAO%20CAO%20THUONG%20NIEN%202023.pdf) |
| Cá nhân mua trái phiếu chính phủ qua công ty chứng khoán | [Sở Giao dịch Chứng khoán Hà Nội](https://hnx.vn/vi-vn/hoi-dap.html) |
| Ngân hàng Silicon Valley | [Báo cáo của Fed, tóm tắt](https://www.federalreserve.gov/publications/2023-april-svb-executive-summary.htm), [diễn biến](https://www.federalreserve.gov/publications/2023-april-svb-evolution-of-silicon-valley-bank.htm) |
| Thuế với lãi trái phiếu | [Luật 109/2025/QH15](https://luatsutonghop.com/luat-thue-thu-nhap-ca-nhan-luat-so-109-2025-qh15/) Điều 4, [Nghị định 253/2026/NĐ-CP](https://lawplayer.com/vn/act/vn-congbao-469959) Điều 24 và 52 |
| Tình hình trái phiếu doanh nghiệp cuối tháng 11/2026 | VIS Rating, qua [CafeF](https://cafef.vn/phat-hanh-trai-phieu-doanh-nghiep-bat-tang-69-188261209152145238.chn), [Nhịp sống Kinh doanh](https://nhipsongkinhdoanh.vn/trai-phieu-cham-tra-giam--ap-luc-dao-han-229-000-ty-dong-van-bua-vay-doanh-nghiep-35909.htm), [Tin nhanh Chứng khoán](https://www.tinnhanhchungkhoan.vn/trai-phieu-bat-dong-san-cham-tra-giam-ap-luc-dao-han-con-lon-post403514.html) |
| Lãi suất các đợt bán trái phiếu tháng 11/2026 | Bài CafeF ở dòng trên |
| Quỹ trái phiếu TCBF năm 2022 và 2023 | [CafeF, 19/11/2022](https://cafef.vn/gia-tri-tai-san-rong-cac-quy-dau-tu-trai-phieu-lon-giam-hon-6000-ty-dong-tu-dau-thang-11-xuong-muc-thap-nhat-trong-3-nam-20221119085836746.chn), [Tin nhanh Chứng khoán](https://www.tinnhanhchungkhoan.vn/quy-trai-phieu-no-luc-hoi-phuc-post346410.html) |

### Chỉ số (B5)

Vốn hóa từng công ty lấy từ VNDIRECT ngày 24/12/2026, giá từng phiên năm 2026 cũng từ đó. Hai file này không đăng lại, xem mục phần G ở dưới.

| Con số | Nguồn |
|---|---|
| Phiên đầu tiên 28/7/2000, REE và SAM, 100 điểm | [Nhân Dân](https://nhandan.vn/ocop/hanh-trinh-hose-25-nam-nang-gia-tri-vung-niem-tin-phat-trien-va-hoan-thien-he-thong-chi-so-cho-thi-truong-chung-khoan-post875553.html), [Chứng khoán DSC](https://www.dsc.com.vn/kien-thuc/chi-so-vn-index-va-y-nghia-quan-trong-trong-thi-truong-chung-khoan-viet-nam) |
| Cách tính các chỉ số của HOSE | [Quyết định 739, 29/9/2026](https://staticfile.hsx.vn/Uploads/UploadDocuments/2501047/20260929_QD739-SGDHCM_GROUND%20RULES%20FOR%20VNALLSHARE%20SIZE-BASED%20INDICES.pdf), [bài giải thích VN30](https://sinvest.io/chi-so-vn30-la-gi/) |
| 299 mã dự kiến chuyển sàn từ 28/12/2026 | [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/299-ma-co-phieu-du-kien-chuyen-sang-hose-tu-28-12-duoc-tinh-ngay-vao-vn-index-208242.html) |
| S&P 500 và Dow Jones | Wikipedia: [S&P 500](https://en.wikipedia.org/wiki/S%26P_500), [Dow Jones](https://en.wikipedia.org/wiki/Dow_Jones_Industrial_Average) |

### Bất động sản (B8)

| Con số | Nguồn |
|---|---|
| Lợi suất cho thuê căn hộ, quý 2/2026 | [CafeBiz](https://cafebiz.vn/loi-suat-cho-thue-nha-chi-con-tu-2-3-bat-dong-san-con-hap-dan-176260829091836212.chn), [Reatimes](https://reatimes.vn/bat-dong-san-cho-thue-da-den-luc-tinh-toan-lai-bai-toan-dong-tien-202260930015047089.htm) |
| Giá căn hộ bán lại, số căn bán được, quý 3/2026 | CBRE, qua [Dân trí](https://dantri.com.vn/bat-dong-san/gia-can-ho-thu-cap-ha-noi-tphcm-ve-quanh-muc-60-trieu-dongm2-20261130151510397.htm) |
| Lãi vay mua nhà thả nổi | DKRA, xem mục Nền tảng ở dưới |
| Thuế 2%, miễn thuế nhà duy nhất từ 183 ngày | Nghị định 253/2026/NĐ-CP Điều 19, [Dân trí](https://dantri.com.vn/bat-dong-san/dieu-kien-mien-thue-ban-nha-chi-co-mot-can-giu-du-183-ngay-20260706063143468.htm) |
| Hai cách trả nợ vay mua nhà | [Techcombank](https://techcombank.com/thong-tin/blog/vay-mua-nha-tra-gop), [VietNamNet](https://vietnamnet.vn/cach-tinh-lai-vay-mua-nha-tai-ngan-hang-moi-nhat-2496526.html) |
| Lệ phí trước bạ 0,5% | [Thư viện Nhà đất](https://thuviennhadat.vn/phap-ly-nha-dat/muc-thu-le-phi-truoc-ba-nha-dat-nam-2026-la-bao-nhieu-727641.html). Nghị định mới từ 1/3/2027: [Đỗ Văn Hạnh](https://dovenhanh.com/le-phi-truoc-ba-la-gi/) |
| Cho thuê tới 1 tỷ một năm được miễn thuế, cách tính khi vượt, hạn thông báo 31/1/2027 | [Kế toán An Pha](https://ketoananpha.vn/tinh-thue-cho-thue-tai-san.html), dẫn Nghị định 141/2026/NĐ-CP, và [Doanh nhân Pháp luật, dẫn Cục Thuế, 9/12/2026](https://doanhnhan.baophapluat.vn/cho-thue-bat-dong-san-doanh-thu-tu-1-ty-dong-tro-xuong-khong-phai-nop-thue-han-thong-bao-truoc-ngay-31-1-2027.html) |

### Ngoại tệ và cổ phiếu nước ngoài (B9)

| Con số | Nguồn |
|---|---|
| Giấy tờ khi mua USD ở ngân hàng | [VPBank](https://www.vpbank.com.vn/bi-kip-va-chia-se/retail-story-and-tips/others/doi-tien-do-o-dau) |
| Lãi suất tiền gửi USD, cổ phiếu thưởng, quỹ đầu tư ra nước ngoài, mức phạt đổi USD | Cuối trang [Kênh nào hợp pháp ở Việt Nam](phap-ly.md) |
| Nikkei vượt đỉnh 1989 vào ngày 22/2/2024 | [Gulf News](https://gulfnews.com/business/markets/japans-nikkei-stock-index-breaks-its-1989-record-and-surges-to-an-all-time-high-1.1708605042025), [Wikipedia](https://en.wikipedia.org/wiki/Nikkei_225) |
| S&P 500 từ cuối 1999 tới cuối 2009 | Giá điều chỉnh theo cổ tức của quỹ SPY, Yahoo Finance: 91,51 xuống 82,69 |

### Crypto khác (B11)

| Con số | Nguồn |
|---|---|
| Ethereum, hợp đồng thông minh, ngày bỏ đào | ethereum.org: [giới thiệu](https://ethereum.org/en/what-is-ethereum/), [hợp đồng](https://ethereum.org/en/smart-contracts/), [The Merge](https://ethereum.org/en/roadmap/merge/) |
| USDT chỉ nhận đổi trực tiếp từ 100.000 USD | [Biểu phí của Tether](https://tether.to/en/fees/) |
| Tổng giá trị stablecoin | [DefiLlama](https://defillama.com/stablecoins), số liệu tải qua API ngày 25/12/2026 |
| USDC xuống 0,86 USD, 3,3 tỷ USD kẹt ở SVB | [Bài phân tích của Fed, 17/12/2025](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html) |
| Vụ Terra | Liu, Makarov, Schoar, [*Anatomy of a Run: The Terra Luna Crash*](https://conference.nber.org/conf_papers/f188066/f188066.pdf) |
| 53,2% đồng coin đã chết | CoinGecko, qua [Crowdfund Insider](https://www.crowdfundinsider.com/2026/01/257221-dead-coins-over-50-of-cryptocurrencies-have-failed-report-reveals/) |
| Tài khoản bị phong tỏa sau khi bán USDT | [CafeF, 1/11/2026](https://cafef.vn/cong-an-canh-bao-nguoi-dan-thuc-hien-giao-dich-sau-co-the-bi-khoa-phong-toa-tai-khoan-ngan-hang-188261101200457189.chn), [Một Thế Giới, 31/10/2026](https://1thegioi.vn/nhieu-tai-khoan-bi-phong-toa-sau-giao-dich-mua-ban-tai-san-ma-hoa-vi-sao-260751.html) |

### Phái sinh (B12)

| Con số | Nguồn |
|---|---|
| Hệ số nhân 100.000 đồng | [FPTS](https://fpts.com.vn/san-pham-dich-vu/giao-dich-chung-khoan/giao-dich-chung-khoan/giao-dich-ck-phai-sinh/hoi-dap/), [VPBankS](https://hdsd.vpbanks.com.vn/phai-sinh/quy-dinh-giao-dich-phai-sinh/quy-dinh-ve-hdtl-chi-so-vn30) |
| Ký quỹ tối thiểu 17% theo quy định của VSDC | [Prime Capital, 17/10/2026](https://primecapitalvn.com/bai-viet/ky-quy-phai-sinh-vn30f-bao-nhieu-tien). Repo chưa mở được thông báo gốc của VSDC. Công ty chứng khoán được đòi cao hơn |
| Thuế với hợp đồng tương lai từ 1/7/2026 | [Thông tư 87/2026/TT-BTC, Điều 5](https://luatvietan.vn/thong-tu-87-2026-tt-btc.html) |
| Chứng quyền CFPT2617 | [Vietstock](https://finance.vietstock.vn/chung-khoan-phai-sinh/CFPT2617/cw-tong-quan.htm), [thông báo đáo hạn của VSDC](https://vsdc.vn/vi/ad/202746). Cách tính giá thanh toán: [bản cáo bạch của một chứng quyền khác trên HOSE](https://static2.vietstock.vn/vietstock/2025/4/9/20250409_20250409___chung_quyen_vic_hsc_met05___ban_cao_bach.pdf) |
| Giá dầu âm ngày 20/4/2020 | [CFTC](https://www.cftc.gov/PressRoom/PressReleases/8315-20). Ngân hàng Trung Quốc bị phạt: [Argus](https://www.argusmedia.com/ja/news-and-insights/latest-market-news/2166568-bank-of-china-fined-for-losses-after-negative-wti-price) |
| 87,7% nhà đầu tư cá nhân ở Ấn Độ bị lỗ | [Nghiên cứu của SEBI, 8/2026](https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf), tóm tắt ở [Business Today, 21/8/2026](https://www.businesstoday.in/markets/story/rs91685-cr-lost-88-of-individual-traders-lost-money-in-fy26-options-drove-92-of-losses-550474-2026-08-21) |
| Câu "95% thua lỗ" ở Việt Nam | một phát biểu năm 2018, [CafeF](https://cafef.vn/lanh-dao-hose-95-nha-dau-tu-thua-lo-tren-thi-truong-phai-sinh-20180709215530517.chn), không kèm số liệu |

### Hưu trí và bảo hiểm (B13)

| Con số | Nguồn |
|---|---|
| Bảng minh họa dùng trong bài, in ngày 12/3/2026 | [Tài liệu minh họa bán hàng](https://www.xanhphuquy.com.vn/assets/docs/XanhPhuQuy_TaiLieuMinhHoaBanHang.pdf), [điều khoản sản phẩm](https://tuvanbaohiem.com/wp-content/uploads/2026/04/XanhPhuQuy_TnC.pdf). Dùng để học cách đọc, không phải đánh giá sản phẩm |
| 32,4 tới 73% hợp đồng mất hiệu lực sau năm đầu | [Tin nhanh Chứng khoán](https://www.tinnhanhchungkhoan.vn/cai-gia-cua-viec-rut-lui-giua-chung-post403119.html), dẫn kết quả thanh tra Bộ Tài chính công bố năm 2023 |
| Trừ tối đa 3 triệu một tháng khỏi thu nhập tính thuế, miễn thuế tiền quỹ hưu trí trả | Nghị định 253/2026/NĐ-CP Điều 46 và 27 |

Quy định về phí tối đa, 21 ngày cân nhắc, 60 ngày quanh khoản vay và hưu trí bổ sung: xem cuối trang [Kênh nào hợp pháp ở Việt Nam](phap-ly.md).

### So sánh các kênh (B14)

| Con số | Nguồn |
|---|---|
| Lãi suất 12 tháng của Vietcombank mỗi tháng 1 | [2022](https://vietnambiz.vn/lai-suat-ngan-hang-vietcombank-thang-1-2022-cao-nhat-la-bao-nhieu-2022011209283784.htm): 5,5%, [2023](https://vietnambiz.vn/lai-suat-ngan-hang-vietcombank-moi-nhat-thang-12022-202313155749562.htm): 7,4%, [2024](https://vietnambiz.vn/cap-nhat-lai-suat-ngan-hang-vietcombank-moi-nhat-thang-12024-202412223658903.htm): 4,8%, [2025](https://cafef.vn/lai-suat-ngan-hang-ngoai-thuong-vietcombank-moi-nhat-thang-01-2025-muc-cao-nhat-danh-cho-ky-han-24-thang-1882501051246019.chn): 4,6%, 2026: 5,2% như mục Lãi suất ở trên |

Bài B14 dùng năm mức lãi thật này, ra 131 triệu sau năm năm. Bài 0 và bài A2 dùng mức giả sử 5% mỗi năm cho dễ nhân, ra 128 triệu.

## Thị trường vận hành (bài C1, C2, C3, C4, C6, C7)

Các phép tính nằm trong `scripts/tinh_phan_c.py`. Dữ liệu giá và khối ngoại lấy từ VNDIRECT, tính trên HOSE, tới hết phiên 24/12/2026. Bạn tự tải về như mục phần G ở dưới.

- **Phiên thiếu số liệu.** Từ 30/10/2023 tới 23/11/2026 có 18 phiên nguồn ghi khối ngoại mua và bán đều bằng 0, trong khi cả sàn vẫn giao dịch bình thường (năm 2026 là 28/8 và 23/11). Repo bỏ các phiên này khi đếm phiên và tính tỷ trọng. Tổng mua ròng theo năm vì vậy thiếu phần của những phiên đó.
- **Mua ròng của khối ngoại** gồm cả khớp lệnh và thỏa thuận. Tính riêng tháng 10/2026, tỷ trọng của khối ngoại ra 14,39%, khớp với [số HOSE công bố](https://baodauthau.vn/hose-nha-dau-tu-nuoc-ngoai-ban-rong-hon-23705-ty-dong-trong-thang-10-post211930.html).
- **Tỷ trọng giao dịch** của một nhóm là (mua + bán) : 2 : giá trị cả sàn. Tự doanh có số liệu ở 231 trong 242 phiên của năm 2026.
- **Công thức giá tham chiếu** ở bài C3 so với giá mà sàn đặt, lấy từ `dieu-chinh-gia-2026.csv`.
- **Số mã từng chạm mức gọi nộp thêm** ở bài C4 tính trên giá đã điều chỉnh của 400 mã có trên HOSE ngày 31/12/2025.

| Con số | Nguồn |
|---|---|
| Giờ giao dịch, loại lệnh, bước giá, biên độ, sửa hủy lệnh trên HOSE | [Tài liệu của HOSE, tháng 2/2026](https://staticfile.hsx.vn/Uploads/UploadDocuments/2453338/HTGD_Quy%20dinh%20can%20biet%20khi%20GDCK%20tren%20HOSE_T2.2026.pdf) |
| Cổ phiếu sàn Hà Nội chuyển sang HOSE từ 28/12/2026, hai bảng Prime và Standard | [VTV](https://vtv.vn/hose-cong-bo-quy-dinh-giao-dich-doi-voi-co-phieu-chuyen-san-tu-hnx-100261211184624942.htm), [Chứng khoán KIS](https://kisvn.vn/thong-bao-chuyen-san-hnx-sang-hose-nhung-dieu-nha-dau-tu-can-biet) |
| Ưu tiên giá rồi thời gian, phải đủ tiền khi mua, giao dịch trong ngày, bán khống có bảo đảm | [Văn bản hợp nhất 08/VBHN-BTC năm 2026](https://luatvietnam.vn/doanh-nghiep/van-ban-hop-nhat-08-vbhn-btc-2026-quy-dinh-giao-dich-co-phieu-niem-yet-va-chung-chi-quy-435832-d5.html) |
| Giờ cổ phiếu về tài khoản ngày T+2 | [Chứng khoán ACBS](https://acbs.com.vn/acbsmedia/2026/09/Giao-dich-chung-khoanco-phieu-Trai-phieu.pdf) |
| CCP dự kiến giữa năm 2027 | [Tin nhanh Chứng khoán, 18/12/2026](https://www.tinnhanhchungkhoan.vn/thi-truong-chung-khoan-truoc-buoc-ngoat-ve-co-che-thanh-toan-post403442.html) |
| T+0, bán khống còn chờ xem xét | [Lãnh đạo VSDC, 18/12/2026](https://moneyf.vn/chu-tich-vsdc-he-lo-dinh-huong-trien-khai-giao-dic-sxka95vj) |
| 14,67 triệu tài khoản, cuối tháng 11/2026 | [Fili](https://fili.vn/2026/12/gan-2815-ngan-tai-khoan-chung-khoan-duoc-mo-moi-trong-thang-11-830-1521263.htm) |
| Cá nhân chiếm bao nhiêu phần giao dịch | [khoảng 80%](https://www.tinnhanhchungkhoan.vn/luat-choi-moi-thich-ung-moi-post402268.html), [85 tới 90%](https://thoibaotaichinhvietnam.vn/dua-quy-dau-tu-den-gan-hon-voi-nha-dau-tu-ca-nhan-207217-207217.html), [khoảng 90%](https://nguoiquansat.vn/90-giao-dich-chung-khoan-den-tu-nha-dau-tu-ca-nhan-chu-tich-hsc-hcm-de-xuat-giai-phap-319894.html) |
| Bảng giá có cột khối ngoại mua, bán trong ngày | [VnExpress](https://vnexpress.net/cach-doc-bang-gia-chung-khoan-4303364.html) |
| Người nội bộ phải công bố trước và sau, từ 50 triệu một ngày hoặc 200 triệu một tháng | [Tài liệu của HOSE, tháng 2/2026](https://static2.vietstock.vn/vietstock/2026/4/16/gs_cac_hanh_vi_vi_pham_trong_gdck_t2_2026.pdf) |
| VNM trả 1.850 đồng, các ngày 26/6, 29/6, 17/7 | [DNSE](https://www.dnse.com.vn/senses/tin-tuc/co-dong-vinamilk-sap-nhan-co-tuc-1850-dongcp-trong-thang-7-35238219) |
| VHM trả cổ tức bằng cổ phiếu 1:1, ngày 6/8 | [Người Quan Sát](https://nguoiquansat.vn/sau-vic-vhm-cung-tang-manh-ngay-ngay-chia-co-phieu-kich-ban-cu-dang-lap-lai-308783.html) |
| Cổ phiếu mới của VHM giao dịch từ 9/9/2026 | [CafeF, 9/9/2026](https://cafef.vn/dung-9-gio-ngay-9-9-vinhomes-co-mot-su-thay-doi-lon-188260908232101173.chn) |
| HPG trả cổ tức bằng cổ phiếu 10% | [Thị trường Tài chính Tiền tệ](https://thitruongtaichinhtiente.vn/hoa-phat-sap-phat-hanh-hon-767-trieu-co-phieu-tra-co-tuc-nang-von-dieu-le-vuot-84-000-ty-dong-82898.html) |
| MSB, MBB, SHB phát hành thêm | [Mekong ASEAN](https://mekongasean.vn/msb-muon-huy-dong-gan-9400-ty-dong-tu-co-dong-62381.html), [Fili](https://fili.vn/2026/08/mb-chot-quyen-chia-co-tuc-va-chao-ban-co-phieu-nang-von-dieu-le-len-hon-100600-ty-738-1476203.htm), [Tin nhanh Chứng khoán](https://www.tinnhanhchungkhoan.vn/shb-ngay-gdkhq-mua-co-phieu-phat-hanh-them-post387638.html) |
| 8 vụ IPO lớn so với giá bán, tới cuối tháng 9 và đầu tháng 11/2026 | [Người Quan Sát](https://nguoiquansat.vn/8-co-phieu-bom-tan-len-hose-sau-ipo-tat-ca-deu-thua-vn-index-325885.html) |
| Thuế khi nhận cổ tức bằng cổ phiếu | [Nghị định 253/2026/NĐ-CP](https://luatnguyen.vn/van-ban-phap-luat/nghi-dinh-so-253-2026-nd-cp-2245.html), Điều 52, 54 và 55 |
| Phần chưa khớp của lệnh thị trường | [Chứng khoán LPBank](https://www.lpbs.com.vn/upload/files/1_%20Quy%20dinh%20ve%20giao%20dich%20HSX.pdf) |
| Mỗi cổ phiếu một quyền, 100 quyền mua 25 cổ phiếu MSB, ngày 9/12 và hạn nộp tiền | [Pháp luật Doanh nhân](https://doanhnhan.baophapluat.vn/ngan-hang-hang-hai-viet-nam-msb-chot-quyen-chao-ban-936-trieu-co-phieu-de-tang-von-len-46-800-ty-dong.html) |
| Quy định margin đang lấy ý kiến, dự kiến từ 1/3/2027 | [Bloomberg Businessweek Việt Nam, 4/12/2026](https://bbw.vn/bo-tai-chinh-de-xuat-doi-cach-tinh-han-muc-margin-them-tran-dau-tu-trai-phieu-62008.html) |
| Tỷ lệ ký quỹ 50% và 30%, 3 ngày, nợ còn lại, mã không được vay | [Quyết định 87/QĐ-UBCK năm 2017](https://mbs.com.vn/files/uploads/2025/04/qd-87_2017_ubck-vv-ban-hanh-quy-che-huong-dan-giao-dich-ky-quy-ck.pdf), Điều 3, 5, 7, 8, 9, 10, 11 |
| Mức 35% và 30% của một công ty | [Chứng khoán DSC](https://www.dsc.com.vn/kien-thuc/call-margin-la-gi-lam-gi-khi-bi-call-margin) |
| Bán giải chấp chéo, dư nợ margin | [Pháp luật Doanh nhân, 11/2026](https://doanhnhan.baophapluat.vn/khoi-no-margin-ky-luc-457-500-ty-dong-va-rui-ro-ban-giai-chap-cheo-tren-dien-rong.html) |
| Lãi margin 13,5% phổ biến, cao nhất 16% | [Thương gia, 9/12/2026](https://thuonggiaonline.vn/lai-suat-cho-vay-margin-thang-122026-cao-nhat-la-bao-nhieu-post574934.html) |
| Cổ phiếu KOS bị bán giải chấp | [CafeF, 5/11/2026](https://cafef.vn/co-phieu-vua-duoc-giai-cuu-chu-tich-va-loat-co-dong-lien-quan-lap-tuc-bi-ban-giai-chap-hon-43-trieu-don-vi-188261105105954188.chn). Giá từng phiên: VNDIRECT |
| Bốn đợt đưa Việt Nam vào chỉ số, tỷ trọng 0,31% và 0,49% | [FTSE Russell, tháng 8/2026](https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-faq-document-vietnam-reclassification.pdf) |
| Ước tính tiền quỹ chỉ số: Vietcap 1,5 tỷ USD, VPS gần 2,4, SSI khoảng 2,4, Vanguard 2,5 | [Tạp chí Công Thương](https://congthuong.vn/sau-nang-hang-la-cuoc-cai-cach-de-giu-chan-dong-von-469651.html), [VCCI](https://vcci.com.vn/tin-tuc/vps-gan-2-4-ty-usd-tu-cac-quy-thu-dong-sap-do-bo-chung-khoan-viet-nam), [VietnamPlus](https://www.vietnamplus.vn/ssi-tuan-dau-tien-nang-hang-du-kien-co-240-trieu-usd-giai-ngan-vao-27-co-phieu-viet-nam-post1135985.vnp), [VnExpress International](https://e.vnexpress.net/news/business/markets/world-s-second-largest-asset-manager-vanguard-to-pour-2-5b-into-vietnam-stocks-5122151.html) |
| 21 trong 27 mã bị bán ròng, lý do theo Vietcap | [Bloomberg Businessweek Việt Nam](https://bbw.vn/dinh-gia-vn-index-ve-vung-thap-nhat-10-nam-khoi-ngoai-van-ban-rong-ky-luc-62307.html) |
| MSCI giữ Việt Nam ở nhóm cận biên, 8 trong 18 tiêu chí cần cải thiện | [Việt Nam News, 6/2026](https://vietnamnews.vn/economy/1784056/msci-keeps-viet-nam-off-upgrade-watch-list.html), [The Investor](https://theinvestor.vn/msci-flags-remaining-weaknesses-in-vietnams-stock-market-despite-reform-progress-d19356.html), [danh sách của MSCI, 11/2026](https://www.msci.com/eqb/fm/MSCI_Nov26_FM_PublicList.pdf) |
| Trần sở hữu nước ngoài tùy ngành | Nghị định 155/2020/NĐ-CP, [Điều 139](https://hethongphapluat.com/nghi-dinh-155-2020-nd-cp-huong-dan-luat-chung-khoan/dieu-139) |
| 8 lần đổi hạng của MSCI, 2000 tới 2015 | [Nghiên cứu trên trang của Jeffrey Wurgler](https://pages.stern.nyu.edu/~jwurgler/papers/MSCI_CHANGES_ALL_v8_P.pdf), phản biện: [Xponance](https://www.xponance.com/profiting-from-msci-reclassifications-oases-of-alpha-or-mirages-in-the-desert/) |
| Vụ Binance ngày 29/10/2026 | [VnExpress](https://vnexpress.net/binance-da-bu-duoc-90-thiet-hai-tu-vu-hack-6-3-ty-usd-5139320.html), [Bloomberg, đăng trên Claims Journal](https://www.claimsjournal.com/news/national/2026/12/22/341949.htm), [Decrypt](https://decrypt.co/384121/binance-fully-lifts-withdrawal-suspension-four-weeks-after-6-4b-hack) |
| Cách trộm và số tiền kịp đóng băng trong vụ Binance | [TRM Labs](https://www.trmlabs.com/resources/blog/north-korea-steals-usd-6-36-billion-from-binance-in-the-largest-hack-in-history), [Security Affairs, thuật báo cáo ngày 3/11/2026](https://securityaffairs.com/202369/cyber-crime/binance-hack-how-fake-job-interviews-and-ai-abuse-led-to-a-6-34-billion-attack.html) |
| Vụ Coinbase ngày 25/12/2026 | [VietNamNet](https://vietnamnet.vn/san-tien-ma-hoa-coinbase-bi-tan-cong-dung-dip-giang-sinh-2588844.html) |
| Ví cá nhân bị trộm hơn 1,3 tỷ USD, gần 105.000 nạn nhân | [Yahoo Finance, dẫn Chainalysis, 22/12/2026](https://finance.yahoo.com/markets/crypto/articles/chainalysis-crypto-theft-hits-record-115337924.html) |
| Các kiểu lừa: ký nhầm, địa chỉ na ná, trang giả | [Coinpaprika](https://coinpaprika.com/education/phishing-attacks-crypto), [trang trợ giúp của MetaMask](https://support.metamask.com/stay-safe/protect-yourself/wallet-and-hardware/address-poisoning-scams) |
| Bằng chứng dự trữ có tính cả số dư của khách, chụp ở một thời điểm | Tự suy ra từ cách làm: chụp số coin đang giữ và số nợ khách ở cùng một thời điểm |
| 12 tới 24 từ, danh sách 2.048 từ | [Chuẩn BIP-39](https://github.com/bitcoin/bips/blob/master/bip-0039.mediawiki) |

## Đắt hay rẻ (bài D1 tới D6)

| Con số | Nguồn |
|---|---|
| Vinamilk 2025 và 2024, hợp nhất, đã kiểm toán | [Báo cáo tài chính của Vinamilk](https://d8um25gjecm9v.cloudfront.net/cms/20260227_BCTC_KIEM_TOAN_2025_HOP_NHAT_EN_469b1b0cbf.pdf), tìm từ trang [Quan hệ cổ đông](https://www.vinamilk.com.vn/en/investor/reports/financial?year=2025) |
| Khang Điền tại đại hội cổ đông 22/4/2026 | [Doanh nhân Pháp luật](https://doanhnhan.baophapluat.vn/dhdcd-khang-dien-kdh-2026-sach-no-trai-phieu-noi-khong-voi-phat-hanh-von-moi-va-muc-tieu-lai-1-500-ty-dong.html) |
| Khang Điền 2025, hợp nhất, đã kiểm toán | [Báo cáo của công ty, Vietstock lưu](https://static2.vietstock.vn/data/HOSE/2025/BCTC/VN/NAM/KDH_Baocaotaichinh_2025_Kiemtoan_Hopnhat.pdf). Số trên báo đầu năm lấy từ bản chưa kiểm toán nên khác |
| Hạn công bố báo cáo | [Văn bản hợp nhất 10/VBHN-BTC năm 2026](https://luatvietnam.vn/chung-khoan/van-ban-hop-nhat-10-vbhn-btc-2026-huong-dan-cong-bo-thong-tin-thi-truong-chung-khoan-432898-d5.html) |
| Bốn loại ý kiến kiểm toán | Chuẩn mực [VSA 700](https://thuvien.kreston.vn/kiem-toan/chuan-muc-kiem-toan/vsa-700/) và [VSA 705](https://russellbedford.vn/vi/vas-705-y-kien-kiem-toan-khong-phai-la-y-kien-chap-nhan-toan-phan/) |
| Đổi tên bảng cân đối kế toán từ năm tài chính 2026 | Thông tư 99/2025/TT-BTC, qua [KPMG](https://assets.kpmg.com/content/dam/kpmg/vn/pdf/2025/11/circular-99-vi.pdf) |
| P/E, P/B, ROE của sáu công ty và P/E của VN-Index, 25/12/2026 | [DStock của VNDIRECT](https://dstock.vndirect.com.vn/) |
| P/E trung bình 5 năm của VN-Index | [ABS, 13,7](https://doanhnhan.baophapluat.vn/dinh-gia-vn-index-lui-ve-p-e-10-3-lan-va-ky-vong-nhip-hoi-phuc-ky-thuat-thu-thach-moc-1-700-diem-trong-tuan-dau-thang-12.html) và [Công Luận, 12,87](https://congluan.vn/vn-index-rung-lac-manh-va-du-bao-dien-bien-tuan-nay-post368508.html) |
| Vì sao ngân hàng hay so bằng P/B | [BIS Quarterly Review, 3/2018](https://www.bis.org/publ/qtrpdf/r_qt1803h.htm) |
| Cổ phiếu "giá trị" ở Mỹ | [Fama và French (1992)](https://doi.org/10.1111/j.1540-6261.1992.tb04398.x), và [The Value Premium (2021)](https://doi.org/10.1093/rapstu/raaa021) |
| RSI: 14 phiên, mốc 70 và 30 | Wilder (1978), qua [StockCharts](https://chartschool.stockcharts.com/table-of-contents/technical-indicators-and-overlays/technical-indicators/relative-strength-index-rsi) |
| Nghiên cứu về phân tích kỹ thuật | [Brock và cộng sự (1992)](https://econpapers.repec.org/RePEc:bla:jfinan:v:47:y:1992:i:5:p:1731-64), [Sullivan và cộng sự (1999)](https://doi.org/10.1111/0022-1082.00163), [Park và Irwin (2007)](https://econpapers.repec.org/RePEc:bla:jecsur:v:21:y:2007:i:4:p:786-826), [Bajgrowicz và Scaillet (2012)](https://doi.org/10.1016/j.jfineco.2012.06.001), [Moskowitz và cộng sự (2012)](https://doi.org/10.1016/j.jfineco.2011.11.003) |
| Quy tắc kỹ thuật trên VN30 | [Nguyen và cộng sự (2021)](https://doi.org/10.1016/j.bir.2020.05.005) |
| 4% công ty tạo ra toàn bộ của cải ròng | [Bessembinder (2018)](https://econpapers.repec.org/RePEc:eee:jfinec:v:129:y:2018:i:3:p:440-457) |
| Hộ gia đình mua bán nhiều và ít | [Barber và Odean (2000)](https://doi.org/10.1111/0022-1082.00226) |
| Quỹ chủ động ở Mỹ thua S&P 500, tới hết 2025 | Báo cáo SPIVA của S&P, qua [Hossa](https://gethossa.com/blog/spiva-active-funds-vs-sp-500-statistics). Trang gốc của S&P chặn truy cập tự động nên repo chưa mở được bản gốc |
| Quỹ mở ở Việt Nam, kết quả 5 năm | Báo cáo quỹ của FiinGroup: [3/2026](https://web.fiintrade.vn/Upload/FUND/FiinGroup_Fund_Monthly_Report_2026.03.pdf), [5/2026](https://web.fiintrade.vn/Upload/FUND/FiinGroup_Fund_Monthly_Report_2026.05.pdf), [10/2026](https://web.fiintrade.vn/Upload/FUND/FiinGroup_Fund_Monthly_Report_2026.10.pdf) |
| CAPM | [Sharpe (1964)](https://econpapers.repec.org/RePEc:bla:jfinan:v:19:y:1964:i:3:p:425-442) |
| Ba và năm factor | Fama và French [(1993)](https://econpapers.repec.org/RePEc:eee:jfinec:v:33:y:1993:i:1:p:3-56), [(2015)](https://econpapers.repec.org/RePEc:eee:jfinec:v:116:y:2015:i:1:p:1-22) |
| Đà tăng, 12% một năm | [Jegadeesh và Titman (1993)](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x) |
| Factor yếu đi sau khi công bố | [McLean và Pontiff (2016)](https://doi.org/10.1111/jofi.12365) |
| 316 factor | [Harvey, Liu và Zhu (2016)](https://doi.org/10.1093/rfs/hhv059) |
| Berkshire Hathaway | [Frazzini, Kabiller và Pedersen (2018)](https://rpc.cfainstitute.org/sites/default/files/docs/research-reports/buffett-s-alpha.pdf) |
| Đà tăng trên HOSE | [Vo và Truong (2018)](https://econpapers.repec.org/RePEc:eee:beexfi:v:17:y:2018:i:c:p:10-15) |

**Repo tự tính** (chạy `uv run python scripts/tinh_phan_d.py`): kết quả của các nhóm P/E và P/B, RSI trên VN-Index, số lần bốc ngẫu nhiên hơn VN-Index, beta và alpha. P/E và P/B cuối năm 2021 lấy từ VNDIRECT. Repo không biết chắc P/E ngày đó tính bằng lợi nhuận đã công bố tới đâu, nên phép thử ở bài D2 có thể còn lẫn một ít thông tin mà người mua lúc đó chưa có. Giá cổ phiếu đã điều chỉnh theo cổ tức, còn VN-Index thì không.

## Con người và những cái bẫy (bài E1, E2, E3)

| Con số | Nguồn |
|---|---|
| Bán hàng lãi, giữ hàng lỗ, 10.000 tài khoản ở Mỹ | [Odean (1998)](https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/areinvestorsreluctant.pdf) |
| Cùng thói quen đó ở Việt Nam, 1.201 tài khoản | [Tạp chí Kinh tế và Phát triển, 2012](https://jed.neu.edu.vn/Uploads/JED%20Issue/Article%203_JED%20Vol%2014_%20No.2_%202012.pdf) |
| Hai câu hỏi về được và mất | [Kahneman và Tversky (1979)](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Behavioral_Decision_Theory/Kahneman_Tversky_1979_Prospect_theory.pdf), làm lại ở 19 nước: [Ruggeri và cộng sự (2020)](https://ideas.repec.org/a/nat/nathum/v4y2020i6d10.1038_s41562-020-0886-x.html) |
| Mua cổ phiếu đang được chú ý | [Barber và Odean (2008)](https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/allthatglitters_rfs_2008.pdf) |
| Mua bán trong ngày ở Đài Loan | [Barber và cộng sự (2014)](https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:1-24) |
| Mua bán trong ngày ở Brazil | [Chague, De-Losso, Giovannetti](https://ideas.repec.org/p/fgv/eesptd/525.html), bản thảo nghiên cứu |
| Các bước của nhóm chat lừa đảo | Cảnh báo của Bộ Công an, qua [Cổng thông tin Hà Tĩnh](https://hatinh.gov.vn/vi/bai-viet/canh-bao-thu-doan-lua-dao-thong-qua-cac-hoi-nhom-nhom-chat-dau-tu-chung-khoan) và [VnEconomy](https://vneconomy.vn/canh-bao-thu-doan-lua-dao-du-do-nha-dau-tu-chung-khoan-trong-cac-hoi-nhom-kin.htm) |
| Giả danh công ty chứng khoán để giục xác thực tài khoản | [Thời báo Tài chính, 11/2026](https://thoibaotaichinhvietnam.vn/uy-ban-chung-khoan-nha-nuoc-canh-bao-thu-doan-gia-danh-cong-ty-chung-khoan-de-lua-dao-xac-thuc-tai-khoan-206643.html) |
| Lừa lần hai, "lấy lại tiền hộ" | [Báo Lào Cai, dẫn Bộ Công an](https://baolaocai.vn/bo-cong-an-canh-bao-thu-doan-mao-danh-cong-an-cong-ty-luat-lay-lai-tien-bi-lua-post382871.html), [CafeF, 8/2026](https://cafef.vn/canh-giac-voi-lua-dao-lan-hai-sau-khi-mat-tien-188260831155826124.chn) |
| Thiệt hại vì lừa đảo trên mạng | Sáu tháng đầu 2026: [Đại Đoàn Kết](https://daidoanket.vn/thach-thuc-trong-lua-dao-truc-tuyen.html). 2024 và gần 5.000 tỷ của 2025: [Nhân Dân](https://nhandan.vn/muc-tieu-khong-chi-la-tien-post970942.html). Hơn 8.000 tỷ của 2025: [VOV](https://vov.vn/phap-luat/thiet-hai-tu-lua-dao-truc-tuyen-len-toi-8000-ty-dong-trong-nam-2025-post1286479.vov) |
| Công cụ kiểm tra | [nTrust](https://vnexpress.net/ra-mat-phan-mem-giup-phat-hien-lua-dao-mang-4775737.html), [đầu số 156 và 5656](https://cafef.vn/su-that-dang-sau-cuoc-goi-nhay-may-tu-cac-dau-so-022-024-028-188261223074721974.chn), [SIMO](https://cafef.vn/nhnn-cong-bo-hang-trieu-luot-khach-hang-da-huy-bo-giao-dich-chuyen-khoan-sau-khi-nhan-thong-bao-nay-188261223142346751.chn) |
| Việc cần làm khi vừa chuyển tiền | [Nhân Dân](https://nhandan.vn/special/phai-lam-gi-khi-bi-lua-dao-truc-tuyen/index.html) |
| Dấu hiệu của mô hình Ponzi | [SEC](https://www.sec.gov/files/ia_virtualcurrencies.pdf) |
| Vụ Madoff | Lãi đều bất thường: [bài của MAR/Hedge, 5/2001](https://www.institutionalinvestor.com/article/2btfiztik5irvfgl2bzsw/home/madoff-scheme-had-early-skeptics). Cảnh báo từ năm 2000: [Tổng thanh tra của SEC, 2009](https://www.sec.gov/files/oig-5090.pdf). Thiệt hại: [NBC](https://www.nbcnews.com/id/wbna29651773), [SIPC](https://www.sipc.org/news-and-media/news-releases/20180705), [bên quản lý tài sản](https://www.madofftrustee.com/) |
| Khủng hoảng 2008 ở Mỹ | [Federal Reserve History](https://www.federalreservehistory.org/essays/great-recession-of-200709) |
| Khủng hoảng 2008 và năm 2022 ở Việt Nam | [Người Quan Sát](https://nguoiquansat.vn/diem-lai-9-cu-roi-lich-su-lam-chao-dao-tren-thi-truong-chung-khoan-viet-nam-149415.html), [VietnamPlus](https://www.vietnamplus.vn/bo-tai-chinh-khoi-luong-phat-hanh-trai-phieu-co-xu-huong-giam-dan/829222.vnp) |
| COVID | [Fed, báo cáo tháng 5/2020](https://www.federalreserve.gov/publications/2020-may-financial-stability-report-overview.htm) |
| Trái phiếu doanh nghiệp phát hành năm 2022 | [Hiệp hội Thị trường Trái phiếu](https://vbma.org.vn/storage/reports/April2024/VBMA_BAO%20CAO%20THUONG%20NIEN%202022%20-%20revised2.pdf). 54 doanh nghiệp chậm trả: [VnEconomy](https://vneconomy.vn/hnx-chi-ten-54-doanh-nghiep-khat-no-trai-phieu.htm) |
| Hai vụ án trái phiếu, kết quả phúc thẩm và số tiền đã trả | [VietnamPlus, 25/9/2024](https://www.vietnamplus.vn/chu-tich-tap-doan-tan-hoang-minh-duoc-giam-an-1-nam-tu-post979205.vnp), [Sài Gòn Giải Phóng, 21/4/2025](https://www.sggp.org.vn/chi-tiet-muc-an-phuc-tham-vu-an-truong-my-lan-giai-doan-2-va-ly-do-bac-khang-cao-cua-scb-post791752.html), [Dân trí, 30/10/2026](https://dantri.com.vn/phap-luat/thi-hanh-an-da-tra-gan-14000-ty-dong-cho-trai-chu-vu-truong-my-lan-20261030094727661.htm) |
| FTX, tòa phúc thẩm giữ nguyên bản án | [Al Jazeera, 12/6/2026](https://www.aljazeera.com/economy/2026/6/12/sam-bankman-fried-loses-appeal-to-overturn-fraud-convictions-and-prison) |
| Terra | [SEC, 2/2023](https://www.sec.gov/news/press-release/2023-32), [Reuters, 12/2025](https://finance.yahoo.com/news/terrausd-creator-kwon-sentenced-over-111455036.html) |
| FTX | [CFTC, 12/2022](https://www.cftc.gov/PressRoom/PressReleases/8644-22), [đợt trả đầu tiên, 2/2025](https://www.theblock.co/post/341633/ftx-begins-initial-fund-distributions-to-customers-as-its-bankruptcy-recovery-forges-on), [đợt trả tháng 3/2026](https://finance.yahoo.com/news/ftx-recovery-trust-distribute-approximately-162300332.html) |
| Ngày 9/3/2026 | [VnExpress](https://vnexpress.net/vn-index-mat-hon-90-diem-5048146.html), [Tuổi Trẻ](https://news.tuoitre.vn/vietnams-benchmark-vn-index-loses-over-100-points-as-multiple-large-cap-stocks-hit-floor-103260309133849459.htm) |
| Chứng khoán Mỹ ngày 10/12/2026 | [CNBC](https://www.cnbc.com/2026/12/10/stock-market-today-live-updates.html) |
| Bitcoin đầu tháng 12/2026 | [CoinDesk](https://www.coindesk.com/business/2026/12/03/bitcoin-slid-on-a-cryptography-warning-that-never-said-which-systems-were-at-risk) |
| 27 lần thị trường gấu từ 1928 | [Hartford Funds](https://www.hartfordfunds.com/practice-management/client-conversations/managing-volatility/bear-markets.html) |

**Repo tự tính** (chạy `uv run python scripts/tinh_phan_e.py`): mức rơi và số năm về lại đỉnh, từ giá đóng cửa theo ngày. S&P 500, Nikkei và bitcoin lấy từ Yahoo Finance. VN-Index trước tháng 8/2017 lấy từ bảng giá công khai của DNSE.

## Theo kịp tin tức (bài F2, F3)

| Con số | Nguồn |
|---|---|
| Ngày công bố CPI, GDP của Việt Nam từ 2026 | [Vietstock, dẫn Nghị định 13/2026/NĐ-CP](https://vietstock.vn/2026/01/chinh-phu-thay-doi-lich-cong-bo-mot-so-thong-tin-thong-ke-quan-trong-nhu-gdp-cpi-761-1390976.htm) |
| Lịch họp của Fed năm 2027 | [Fed, bản cập nhật 9/12/2026](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) |
| Lịch thay rổ VN30 | [Báo Đầu tư](https://baodautu.vn/thay-doi-bo-chi-so-hose-index-nang-chat-luong-cho-ro-vn30-tu-thang-32025-d240563.html) |
| Các đợt nâng hạng của FTSE | [FTSE Russell, hỏi đáp về Việt Nam](https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-faq-document-vietnam-reclassification.pdf) |

Bản tin mẫu ở bài F2 là ví dụ giả định.

## Kênh trái phép và án tù (bài E4)

Tra ngày 26/12/2026. Các khung hình phạt lấy từ toàn văn hai bộ luật, không lấy từ bài báo, vì có bài báo chép sai ngưỡng.

| Nội dung | Nguồn |
|---|---|
| Bộ luật Hình sự hiện hành: Điều 17, 36, 51, 54, 65, 174, 189, 206, 210, 211, 217a, 290, 291, 321, 322, 324 | Văn bản hợp nhất 135/VBHN-VPQH năm 2025, bản PDF trên LegalZone: [phần 1](https://legalzone.vn/wp-content/uploads/legal-sources/criminal-procedure/vbhn-135-vbhn-vpqh-bo-luat-hinh-su-phan-1.pdf), [phần 2](https://legalzone.vn/wp-content/uploads/legal-sources/criminal-procedure/vbhn-135-vbhn-vpqh-bo-luat-hinh-su-phan-2.pdf), [phần 3](https://legalzone.vn/wp-content/uploads/legal-sources/criminal-procedure/vbhn-135-vbhn-vpqh-bo-luat-hinh-su-phan-3.pdf), [phần 4](https://legalzone.vn/wp-content/uploads/legal-sources/criminal-procedure/vbhn-135-vbhn-vpqh-bo-luat-hinh-su-phan-4.pdf) |
| Bộ luật Hình sự số 36/2026/QH16, hiệu lực 1/3/2027: Điều 157, 184, 189, 190, 313, 314, 316 | [Toàn văn, bản PDF](https://cdn.thuvienphapluat.vn/uploads/danluat/Thang11_2026/Bo-luat-hinh-su-2026.pdf), [bản đọc trên web](https://nhanchinh.vn/bo-luat-hinh-su-nam-2026) |
| Luật mới áp dụng cho việc cũ thế nào | [Nghị quyết 54/2026/QH16, toàn văn](https://luatnguyen.vn/van-ban-moi/nghi-quyet-54-2026-qh16-thi-hanh-bo-luat-hinh-su-2026-do-quoc-hoi-ban-hanh-4953.html), Điều 1 |
| Ngưỡng mới dùng từ 3/12/2026 | [LawPro, dẫn Công văn 732/TANDTC-PC](https://lawpro.vn/dinh-luong-truy-cuu-hinh-su.html), [Thanh Niên](https://thanhnien.vn/luat-moi-danh-bac-20-trieu-nhan-hoi-lo-5-trieu-se-bi-xu-ly-hinh-su-185261219095949294.htm) |
| Mức phạt hành chính về ngoại tệ, tài khoản ngân hàng, mức cho cá nhân | [Nghị định 340/2025/NĐ-CP, toàn văn](https://ketoananpha.vn/nghi-dinh-340-2025-nd-cp), Điều 5, 27 và 30 |
| Vụ 36 trang web giả sàn, bản án sơ thẩm ngày 16/11/2026 | [VnExpress](https://vnexpress.net/mr-pips-bi-phat-tu-chung-than-boi-thuong-822-ty-dong-5145066.html), [VTV, 174 bị cáo kháng cáo](https://vtv.vn/174-bi-cao-trong-vu-mr-pips-khang-cao-xin-giam-nhe-hinh-phat-100261225164351847.htm) |
| Bốn người cho thuê tài khoản ngân hàng | Bắc Ninh: [Công Lý, 11/6/2026](https://congly.vn/cho-thue-tai-khoan-ngan-hang-3-bi-cao-linh-gan-40-nam-tu-525526.html). TP.HCM: [Sài Gòn Giải Phóng](https://www.sggp.org.vn/cho-nhom-lua-dao-thue-tai-khoan-ngan-hang-lanh-4-nam-tu-post870516.html), 0,14 tỷ là hơn 51 triệu cộng 88,4 triệu của hai người bị hại |
| Tính tiền đánh bạc qua mạng theo từng lần đăng nhập | Công văn 851/VKSTC-V2 ngày 23/2/2026, câu hỏi 3, đọc qua [Luật Hà Châu](https://luathachau.vn/cong-van-851-vkstc-v2-huong-dan-giai-quyet-cac-vu-an-danh-bac-to-chuc-danh-bac-ga-bac/) và [Tạp chí Kiểm sát](https://kiemsat.vn/vuong-mac-trong-xac-dinh-so-lan-va-so-tien-dung-danh-bac-truc-tuyen-77594.html) |
| Vụ SFX Capital | Bản án: [VTV](https://vtv.vn/phap-luat/ha-noi-xet-xu-26-doi-tuong-trong-duong-day-danh-bac-qua-san-sfx-capital-20231001011506344.htm), [Kinh tế & Đô thị](https://kinhtedothi.vn/tuyen-an-26-doi-tuong-trong-duong-day-danh-bac-khung-200-ty-dong.html). Người bị xử cả hai tội: [Báo Đầu tư](https://baodautu.vn/gan-mac-doanh-nhan-lap-cong-ty-mo-san-giao-dich-de-danh-bac-d200031.html). Mức thấp nhất 7,2 triệu: [Bảo vệ pháp luật, theo cáo trạng](https://baovephapluat.vn/phap-dinh/trum-cam-dau-duong-day-danh-bac-hang-tram-ti-dong-hau-toa-146510.html). 18.000 tài khoản và nhận định của Cục An ninh mạng: [Luật sư Việt Nam, 2022](https://lsvn.vn/danh-bac-tren-san-ngoai-hoi-quoc-te-toi-lua-dao-chiem-doat-tai-san-hay-to-chuc-danh-bac1654512041-a119685.html) |
| Sàn Hitoption, 30 giây, đúng được 95% (tin khởi tố tháng 6/2021, repo chưa tra được kết quả xét xử) | [Báo Đầu tư, 2021](https://baodautu.vn/triet-pha-san-hitoptionnet-phat-hien-duong-day-16-san-lua-dao-chiem-doat-hon-7500-ty-dong-d145688.html) |
| Đường dây đánh bạc, rửa tiền và bán USDT ở Hải Phòng | [Báo Hải Phòng](https://baohaiphong.vn/lo-cho-den-usdt-dung-sau-duong-day-danh-bac-xuyen-quoc-gia-550237.html) |
| 16 người cho mượn tài khoản chứng khoán | [Tuổi Trẻ, 14/8/2026](https://tuoitre.vn/cam-giao-dich-chung-khoan-2-nam-voi-16-nguoi-cho-muon-tai-khoan-de-thao-tung-co-phieu-100260814211345972.htm) |
| Vụ thao túng năm mã cổ phiếu, bản án phúc thẩm ngày 26/6/2025 | [Dân trí](https://dantri.com.vn/phap-luat/chi-tiet-muc-an-phuc-tham-danh-cho-cac-bi-cao-vu-flc-20250626121926099.htm) |
| Chuyển tiền để chơi forex là giao dịch không được phép | [Báo Thanh tra, dẫn báo cáo của Ngân hàng Nhà nước](https://thanhtra.com.vn/tai-chinh-701717FFD/ngan-hang-nha-nuoc-khong-cap-phep-san-forex-tang-thanh-tra-hoat-dong-kinh-doanh-vang-5085975c8.html) |
| Lỡ giao tài khoản thì khóa lại và báo công an | [CafeF, dẫn Cổng thông tin Bộ Công an](https://cafef.vn/tu-nam-2026-nhung-hanh-vi-sau-voi-tai-khoan-ngan-hang-bi-phat-tu-100-den-250-trieu-dong-truy-cuu-trach-nhiem-hinh-su-188261108070854889.chn) |

## Bài toán cho data scientist (phần G)

Dữ liệu giá của phần G lấy từ [VNDIRECT](https://www.vndirect.com.vn/), tính bằng nghìn đồng, tới hết phiên 24/12/2026. Repo **không đăng lại** các file này. Sau khi tải, chúng nằm trong thư mục `du-lieu/tai-ve`:

| File | Có gì |
|---|---|
| `vn-index-theo-ngay.csv` | VN-Index đóng cửa từng phiên từ 24/8/2017 |
| `vic-2025.csv` | Giá VIC năm 2025, trên sàn và đã điều chỉnh |
| `dieu-chinh-gia-2026.csv` | 400 lần sàn đặt lại giá tham chiếu của cổ phiếu HOSE trong năm 2026 |
| `hose-cuoi-2021.csv` | 404 cổ phiếu có trên HOSE ngày 31/12/2021, giá điều chỉnh lúc đó và giá cuối cùng tìm được |
| `hose-2021-theo-thang.csv` | Giá điều chỉnh cuối mỗi tháng của 404 cổ phiếu đó, từ 12/2021 tới 24/12/2026, dùng cho bài A5 |
| `hose-ngay-2026-03-09.csv` | Giá tham chiếu, giá đóng cửa và giá sàn của 403 cổ phiếu có trên HOSE ngày 9/3/2026 |
| `vn30-theo-ngay.csv` | VN30 từng phiên, cùng khoảng thời gian, dùng cho bài B12 |
| `hose-2026-theo-ngay.csv` | Giá từng phiên năm 2026 của các cổ phiếu HOSE, dùng cho bài B5 |
| `von-hoa-hose.csv` | Vốn hóa từng công ty trên HOSE ngày 31/12/2025 và 24/12/2026, dùng cho bài B5 |
| `khoi-ngoai-theo-ngay.csv` | Khối ngoại mua, bán và giá trị giao dịch cả sàn HOSE từng phiên từ 30/8/2018, dùng cho bài C2 và C6 |
| `tu-doanh-2026.csv` | Tự doanh mua, bán từng phiên năm 2026, dùng cho bài C2 |
| `thanh-khoan-thang-12.csv` | Giá trị khớp lệnh trung bình một phiên tháng 12/2026 của 412 cổ phiếu, dùng cho bài C1 |
| `kos-2026.csv` | Giá KOS từng phiên từ tháng 9/2026, dùng cho bài C4 |

Giá điều chỉnh được tính lại mỗi khi có cổ tức hay chia tách mới, nên nếu bạn tải sau này, vài con số có thể lệch chút so với bài.

Giá VIC trên Yahoo Finance ở bài G3: mã VIC.VN, lấy ngày 25/12/2026.


Mọi thí nghiệm nằm trong `scripts/thi_nghiem.py`. Phí lấy 0,15% mỗi chiều và thuế bán 0,1%. Lúc đứng ngoài, tiền được coi là không sinh lãi.

| Con số | Nguồn |
|---|---|
| AI trong các công ty tài chính ở Anh, khảo sát 118 công ty | [Ngân hàng Trung ương Anh](https://www.bankofengland.co.uk/report/2024/artificial-intelligence-in-uk-financial-services-2024) |
| Cảnh báo chuyển tiền của hệ thống SIMO tới 20/12/2026 | [CafeF](https://cafef.vn/nhnn-cong-bo-hang-trieu-luot-khach-hang-da-huy-bo-giao-dich-chuyen-khoan-sau-khi-nhan-thong-bao-nay-188261223142346751.chn). Cách SIMO chia sẻ danh sách: [Thanh tra](https://thanhtra.com.vn/tai-chinh-701717FFD/ngan-hang-nha-nuoc-chan-4170-ty-dong-giao-dich-nghi-gian-lan-7632e8b80.html) |
| Đề bài, metric và điểm giải nhất trên Kaggle | [Home Credit](https://www.kaggle.com/competitions/home-credit-default-risk/overview), [IEEE-CIS Fraud](https://www.kaggle.com/competitions/ieee-fraud-detection/overview), [Optiver](https://www.kaggle.com/competitions/optiver-realized-volatility-prediction/overview), [JPX](https://www.kaggle.com/competitions/jpx-tokyo-stock-exchange-prediction/overview) |
| VIC thưởng cổ phiếu 1:1, ngày 5/12/2025 | [VietnamFinance](https://vietnamfinance.vn/bo-ba-vic--vhm--vpl-thang-hoa-trong-ngay-chot-thuong-co-phieu-vic-ty-le-11-d136798.html) |
| Bảng xếp hạng tài sản ghi giảm 10,1 tỷ USD | [Stockbiz](https://stockbiz.vn/tin-tuc/ly-do-tai-san-ong-pham-nhat-vuong-giam-hon-10-ty-usd-mot-ngay/37109007) |
| Hạn công bố báo cáo tài chính | [Thông tư 96/2020/TT-BTC](https://mbs.com.vn/files/uploads/2025/04/96_2020_tt-btc_huong-dan-cbtt-tren-ttck.pdf), HOSE còn viện dẫn trong [năm 2026](https://vneconomy.vn/pc1-tiep-tuc-nhan-thong-bao-nhac-nho-tu-hose.htm). Dự thảo thay thế: [Thời báo Tài chính](https://thoibaotaichinhvietnam.vn/nang-yeu-cau-cong-bo-thong-tin-them-thoi-gian-lap-bao-cao-esg-rieng-208318.html) |
| Báo cáo quý 1/2026 của Phân lân Văn Điển | [Stockbiz](https://stockbiz.vn/tin-tuc/phan-lan-van-dien-bi-nhac-nho-vi-cham-cong-bo-lien-quan-bctc-quy-i2026/39683054) |
| Lợi nhuận trước và sau kiểm toán của ST8, NRC | [Stockbiz](https://stockbiz.vn/tin-tuc/nhieu-doanh-nghiep-nhan-trat-phat-vi-loi-nhuan-bat-nhat-sau-kiem-toan/41738949) |
| Điều kiện dùng dữ liệu | [vnstock](https://vnstocks.com/onboard/giay-phep-su-dung), [yfinance](https://github.com/ranaroussi/yfinance), [SSI FastConnect](https://guide.ssi.com.vn/ssi-products) |
| Phạt vì khuyến nghị cổ phiếu khi chưa có giấy phép | [VnEconomy](https://vneconomy.vn/se-phat-nghiem-ca-nhan-to-chuc-khuyen-nghi-mua-ban-co-phieu-khi-chua-duoc-cap-phep.htm), [VnBusiness](https://vnbusiness.vn/cong-ty-khong-lam-ma-cung-co-an-bi-xu-phat-ubcknn-dua-khuyen-cao.html) |
| Luật Bảo vệ dữ liệu cá nhân có hiệu lực từ 1/1/2026 | [Cổng thông tin tỉnh Hà Tĩnh](https://hatinh.gov.vn/vi/bai-viet/luat-bao-ve-du-lieu-ca-nhan-chinh-thuc-co-hieu-luc-thi-hanh-tu-ngay-112026) |
| R² theo tháng trên gần 30.000 cổ phiếu Mỹ | Gu, Kelly, Xiu (2020), *Empirical Asset Pricing via Machine Learning*, [bản của tác giả](https://dachxiu.chicagobooth.edu/download/ML.pdf) |
| Giá ngắn hạn và dài hạn | [Thông cáo Nobel Kinh tế 2013](https://www.nobelprize.org/prizes/economic-sciences/2013/press-release/) |
| Model ARCH | [Thông cáo Nobel Kinh tế 2003](https://www.nobelprize.org/prizes/economic-sciences/2003/press-release/) |
| Hệ số 0,94 của RiskMetrics | [RiskMetrics Technical Document, 1996](https://www.msci.com/research-and-insights/paper/1996-riskmetrics-technical-document) |
| 888 chiến lược ở Quantopian | Wiecki và cộng sự (2016), [tóm tắt ở Quantpedia](https://quantpedia.com/quantopians-academic-paper-about-in-vs-out-of-sample-performance-of-trading-alg/) |
| 316 yếu tố, trị số t trên 3,0 | Harvey, Liu, Zhu, [*… and the Cross-Section of Expected Returns*](https://people.duke.edu/~charvey/Research/Published_Papers/P118_and_the_cross.PDF) |
| Bán khống ở Việt Nam: có trong Nghị định 155/2020 và Thông tư 120/2020, thí điểm giai đoạn 2026 tới 2028 | [Vietstock, tháng 7/2026](https://vietstock.vn/2026/07/quan-ly-giao-dich-ban-khong-kinh-nghiem-quoc-te-va-ham-y-chinh-sach-cho-lo-trinh-nang-hang-thi-truong-viet-nam-143-1464256.htm), [VietnamFinance](https://vietnamfinance.vn/bo-tai-chinh-neu-thoi-gian-thi-diem-ban-khong-giao-dich-trong-ngay-d135563.html) |
| Tối ưu danh mục | [Markowitz (1952)](https://doi.org/10.1111/j.1540-6261.1952.tb01525.x), [Michaud (1989)](https://doi.org/10.2469/faj.v45.n1.31), [DeMiguel, Garlappi và Uppal (2009)](https://doi.org/10.1093/rfs/hhm075) |
| Basel chuyển từ VaR sang ES 97,5% | [Tóm tắt của BIS](https://www.bis.org/publications/fsi-summary-revised-market-risk-framework-executive-summary) |
| Dữ liệu thẻ tín dụng ở bài G10 và H4 | Yeh và Lien (2009), bộ [*Default of Credit Card Clients*](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients), UCI Machine Learning Repository, DOI [10.24432/C55S3H](https://doi.org/10.24432/C55S3H), giấy phép [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Repo giữ nguyên số liệu, bỏ cột số thứ tự khách, đổi tên cột sang tiếng Việt và nén lại |
| CIC, nhóm nợ, thông tin xấu giữ tối đa 5 năm | [Văn bản hợp nhất 104/VBHN-NHNN, 9/2026](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/9/104-vbhn-nhnn.signed.pdf), [Thông tư 31/2024/TT-NHNN](https://luatvietnam.vn/tai-chinh/thong-tu-31-2024-tt-nhnn-phan-loai-tai-san-trong-hoat-dong-ngan-hang-thuong-mai-359315-d1.html), thang điểm mới: [CafeF](https://cafef.vn/tu-1-6-diem-so-tin-dung-tai-cic-cua-hang-trieu-nguoi-co-the-thay-doi-muon-mo-the-tin-dung-vay-ngan-hang-can-chu-y-188260603095105174.chn) |
| Tỷ lệ nợ xấu cuối tháng 9/2026 | [Báo Đấu thầu](https://baodauthau.vn/uoc-no-xau-noi-bang-nam-2026-o-muc-19-post214710.html) |
| Dữ liệu cá nhân trong chấm điểm và quảng cáo | [Luật 91/2025/QH15](https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/6/45578/57730-1-2025971-97291-2025-qh15.pdf) Điều 27, 28, 30 và [Nghị định 356/2025/NĐ-CP](https://wincolaw.com.vn/vi/nghi-dinh-356-2025-nd-cp-ngay-31-12-2025-huong-dan-luat-bao-ve-du-lieu-ca-nhan.html) |
| AI cấp tín dụng thuộc nhóm rủi ro cao | [Bộ Khoa học và Công nghệ, dẫn Quyết định 33/2026/QĐ-TTg](https://mst.gov.vn/46-he-thong-ai-duoc-xep-vao-nhom-rui-ro-cao-phai-quan-ly-nghiem-ngat-197260703152945179.htm) |
| Mốc 0,1 và 0,25 của PSI | [Yurdakul (2018)](https://scholarworks.wmich.edu/dissertations/3208/), và là thói quen trong ngành, không có cơ sở thống kê chặt |
| Bộ dữ liệu gian lận thẻ và giao dịch bitcoin | [ULB](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud), [Elliptic](https://arxiv.org/pdf/1908.02591) |
| Ngưỡng báo cáo giao dịch, dấu hiệu chia nhỏ | Mức 400 triệu tiền mặt: Quyết định 11/2023/QĐ-TTg, [Sài Gòn Giải Phóng](https://www.sggp.org.vn/muc-giao-dich-lon-phai-bao-cao-ngan-hang-nha-nuoc-la-tu-400-trieu-dong-post687705.html). Luật Phòng, chống rửa tiền, [văn bản hợp nhất 159/VBHN-VPQH](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/10/159-vbhn-vpqh.signed.pdf) Điều 3, 25, 28 và [124/VBHN-NHNN](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/12/124-vbhn-nhnn.signed.pdf). Giải thích: [Tạp chí Ngân hàng](https://tapchinganhang.gov.vn/thuc-thi-thong-tu-so-272025tt-nhnn-nham-huong-toi-chuan-muc-quoc-te-ve-phong-chong-rua-tien-tai-viet-nam-16555.html) |
| Xử lý khách đã bị từ chối (*reject inference*) | [Crook và Banasik, bản thảo của Đại học Edinburgh](https://cer.business-school.ed.ac.uk/wp-content/uploads/sites/55/2017/02/workingpaper02-3.pdf) |
| Cơ chế thử nghiệm trong ngân hàng | Nghị định 94/2025/NĐ-CP, [văn bản hợp nhất 119/VBHN-NHNN](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/11/119-vbhn-nhnn.signed.pdf) Điều 6, 20 |
| 61 tài khoản thao túng một mã | [Vietstock, dẫn Ủy ban Chứng khoán Nhà nước, 10/2026](https://vietstock.vn/2026/10/thao-tung-co-phieu-kdc-bang-61-tai-khoan-3-ca-nhan-bi-phat-45-ty-dong-va-cam-giao-dich-2-nam-830-1509663.htm) |
| Precision và recall khi dữ liệu rất lệch | [Saito và Rehmsmeier (2015)](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432) |
| Từ điển cảm xúc dùng nhầm ngành | [Loughran và McDonald (2011)](https://www.uts.edu.au/globalassets/sites/default/files/adg_cons2015_loughran-mcdonald-je-2011.pdf) |
| LLM chấm tiêu đề tin | [Lopez-Lira và Tang](https://arxiv.org/abs/2304.07619) |
| LLM nhớ quá khứ, và bị tên công ty làm phân tâm | [Lopez-Lira, Tang và Zhu (2025)](https://arxiv.org/abs/2504.14765), [Glasserman và Lin (2023)](https://arxiv.org/abs/2309.17322) |
| Hỏi đáp trên báo cáo tài chính | [FinanceBench (2023)](https://arxiv.org/abs/2311.11944) |
| Giá bị đẩy theo căn bậc hai | [Tóth và cộng sự (2011)](https://arxiv.org/pdf/1105.1694), chia nhỏ lệnh: [Almgren và Chriss](https://econpapers.repec.org/RePEc:rsk:journ4:2161150) |
| Hệ thống KRX | [Tuổi Trẻ](https://tuoitre.vn/nld/krx-system-officially-goes-live-19625050517142482.htm) |
| Đặt lệnh tự động bằng robot, 9/2023 | [VOV](https://vov.vn/thi-truong/chung-khoan/ubcknn-noi-gi-ve-viec-cam-cong-ty-chung-khoan-dat-lenh-tu-dong-bang-robot-post1045645.vov) |
| Thử nghiệm có kiểm soát trong chứng khoán, từ 1/3/2027 | [Đại biểu Nhân dân, 11/2026](https://daibieunhandan.vn/quoc-hoi-thong-qua-luat-sua-doi-bo-sung-mot-so-dieu-cua-luat-chung-khoan-10443214.html), dự thảo nghị định: [Dân trí, 8/2026](https://dantri.com.vn/kinh-doanh/de-xuat-cho-1000-nha-dau-tu-chuyen-nghiep-dung-ai-danh-chung-khoan-20260829161816806.htm) |
| Uplift | [Gutierrez và Gérardy (2017)](https://proceedings.mlr.press/v67/gutierrez17a.html) |
| Điểm thưởng làm tăng số lần giao dịch | Thử nghiệm của cơ quan quản lý Ontario, qua [Law Times](https://www.lawtimesnews.com/news/general/gamification-found-effective-on-retail-investors-ontario-securities-commission-study/372361) |
| Người dùng Robinhood | [Barber, Huang, Odean và Schwarz (2022)](https://econpapers.repec.org/RePEc:bla:jfinan:v:77:y:2022:i:6:p:3141-3190) |
| Kiểm định model ở ngân hàng Mỹ, 4/2026 | [SR 26-2](https://www.federalreserve.gov/supervisionreg/srletters/SR2602.htm) |
| Mô tả nghề | O*NET: [phân tích định lượng](https://www.onetonline.org/link/summary/13-2099.01), [phân tích tín dụng](https://www.onetonline.org/link/summary/13-2041.00) |
| CFA, FRM, chứng chỉ hành nghề | [CFA Institute](https://www.cfainstitute.org/programs/cfa-program), [GARP](https://www.garp.org/frm), [Thông tư 135/2025/TT-BTC](https://luatvietnam.vn/chung-khoan/thong-tu-135-2025-tt-btc-quy-dinh-moi-ve-hanh-nghe-chung-khoan-tu-bo-tai-chinh-423090-d1.html) |

**Repo tự tính** cho bài G7 tới G14: chạy `uv run python scripts/tinh_phan_g.py`. Mô phỏng gian lận ở G11 và khách hàng ở G14 dùng dữ liệu tự tạo, không phải số liệu của một công ty nào.

## Dự án (phần H)

Dự án H1 và H5 dùng dữ liệu mẫu **giả định** trong thư mục `du-an`. H2 dùng giá cuối năm ở đầu trang này. H3 dùng VN-Index theo ngày nếu bạn đã tải, còn không thì dùng một chuỗi ngẫu nhiên. H4 dùng bộ dữ liệu thẻ tín dụng của UCI ở mục trên. Mọi con số trong bài in lại được bằng cách chạy file cùng tên trong `du-an`.

## Pháp lý

Nguồn của các quy định nằm ở cuối trang [Kênh nào hợp pháp ở Việt Nam](phap-ly.md).
