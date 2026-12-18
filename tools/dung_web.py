"""Dựng toàn bộ website Hồng Gấm Luxury Living (nhiều trang) từ một nguồn.

Chạy:  python3 tools/dung_web.py
Sinh ra: index.html, bat-dong-san.html, du-an-*.html, bds-nghi-duong.html, bds-cho-thue.html,
         tu-van-dau-tu.html, tin-tuc.html, tin-*.html, lien-he.html, gioi-thieu.html, bang-hang.html,
         404.html, sitemap.xml, robots.txt và i18n-trang.js (bản tiếng Anh của câu chữ mới).

Muốn sửa menu, chân trang, thông tin dự án hay bài viết: sửa trong file này rồi chạy lại.
Giao diện chung ở site.css, chức năng chung ở site.js.
Email liên hệ hiện trên web: đặt trong biến môi trường HG_EMAIL hoặc file tools/email.txt (một dòng).
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = 'https://honggamluxuryliving.vn'
BRAND = 'Hồng Gấm Luxury Living'
TAGLINE = 'Chọn chuẩn không gian sống, tận hưởng giá trị xứng tầm.'
PHONE, PHONE_SHOW = '0935082086', '0935 082 086'
ZALO = 'https://zalo.me/0935082086'
_mail_file = os.path.join(ROOT, 'tools', 'email.txt')
EMAIL = os.environ.get('HG_EMAIL', '').strip() or (open(_mail_file).read().strip() if os.path.exists(_mail_file) else '')

# ---------------------------------------------------------------- song ngữ
EXTRA = {}


def w(vi, en):
    """Câu ngắn: tiếng Việt nằm trong trang, tiếng Anh đưa vào từ điển i18n."""
    k = ' '.join(vi.split())
    if k in EXTRA and EXTRA[k] != en:
        raise SystemExit(f'Hai bản dịch khác nhau cho: {k}')
    EXTRA[k] = en
    return vi


def E(tag, vi, en, attrs=''):
    """Đoạn có thẻ bên trong (in đậm, link): đổi cả khối khi chuyển ngôn ngữ."""
    a = (' ' + attrs) if attrs else ''
    return f'<{tag}{a} data-en="{html.escape(en, quote=True)}">{vi}</{tag}>'


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- dữ liệu dự án
CDT = [
    ('sun-group', 'Sun Group', w('Nhà phát triển Bà Nà Hills, Cầu Vàng và chuỗi căn hộ ven biển, ven sông tại Đà Nẵng.',
                                 'Developer of Ba Na Hills, the Golden Bridge and a series of seaside and riverside residences in Da Nang.'),
     ['sun-saphia', 'symphony-5', 'fours-tower', 'cora-tower']),
    ('vinhomes', 'Vinhomes', w('Thương hiệu bất động sản của Vingroup, phát triển các đại đô thị có hệ tiện ích VinWonders, Vinschool, Vinmec.',
                               "Vingroup's real estate brand, building large townships with VinWonders, Vinschool and Vinmec amenities."),
     ['hai-van-bay']),
]
NGHI_DUONG = ['sun-saphia', 'symphony-5', 'hai-van-bay']

DUAN = [
    dict(id='sun-saphia', ten='Sun Saphia Residence', eb='Căn hộ mặt biển · Sun Group', hero='ss1', vr='https://kuula.co/post/LCNQW',
         sub='Căn hộ mặt biển · Sun Group', khu='Đà Nẵng · Căn hộ mặt biển',
         the='Tháp căn hộ 30 tầng cách biển 300m, kiến trúc Champa đương đại.', tt_ban=('Sắp ra hàng', 'Coming soon'),
         gt='Dự án căn hộ mặt biển đầu tiên của Sun Group tại Đà Nẵng. Tháp căn hộ đưa nét điêu khắc Champa vào hình khối đương đại, ban công đón bình minh trên biển, chỉ cách bãi tắm khoảng 300m. Phù hợp để ở, nghỉ dưỡng và khai thác cho thuê lưu trú.',
         f=[['30 + 2', 'tầng nổi + tầng hầm'], ['782', 'căn hộ'], ['Studio → 2PN', 'dòng căn hộ'], ['11/2028', 'dự kiến bàn giao']],
         tt=[['Vị trí', 'Ngã ba Võ Nguyên Giáp – Trường Sa – Nguyễn Đức Thuận, Đà Nẵng'], ['Chủ đầu tư', 'Sun Group'],
             ['Quy mô', '1 tháp cao 114 m, 30 tầng nổi, 2 tầng hầm, khu đất 3.720,1 m², 782 căn'],
             ['Loại hình', 'Studio 30–31 m² (513 căn), 1PN+ 50–51 m² (108 căn), 2PN 60–70 m² (133 căn), 28 căn loại khác'],
             ['Loại sản phẩm', 'Căn hộ thương mại dịch vụ, sổ hồng sở hữu 50 năm'], ['Bàn giao', 'Dự kiến tháng 11/2028'],
             ['Tiện ích', 'Hồ bơi hướng biển, gym & yoga, kid club, shophouse khối đế'], ['Tầm nhìn', 'Biển, bình minh, thành phố, Ngũ Hành Sơn']],
         img=['ss1', 'ss4', 'ss5', 'ss6', 'ss2', 'ss7', 'ss9', 'ss3', 'ss8']),
    dict(id='hai-van-bay', ten='Vinhomes Hải Vân Bay', eb='Đô thị vịnh biển · Vinhomes', hero='hv2', vr='',
         sub='Đô thị vịnh biển · Vinhomes', khu='Đà Nẵng · Đô thị vịnh biển',
         the='512 ha dưới chân đèo Hải Vân, bốn phân khu Bạch Vân, Vịnh Mây, Đảo Ngọc, Tinh Vân.', tt_ban=('Đang mở bán', 'Now selling'),
         gt='Đại đô thị nghỉ dưỡng dưới chân đèo Hải Vân với bốn miền sống: Bạch Vân cho an cư thường nhật, Vịnh Mây biệt thự sườn đồi cảm hứng Malibu, Đảo Ngọc ven biển phong cách Ý và Tinh Vân nghỉ dưỡng kiểu Nhật. Đi kèm tổ hợp VinWonders Hải Vân Bay.',
         f=[['512 ha', 'tổng quy mô'], ['4 phân khu', 'Bạch Vân · Vịnh Mây · Đảo Ngọc · Tinh Vân'], ['24,8 ha', 'VinWonders Hải Vân Bay'], ['15 phút', 'tới trung tâm Đà Nẵng']],
         tt=[['Vị trí', 'Chân đèo Hải Vân, phường Hải Vân (Liên Chiểu cũ), Đà Nẵng'], ['Chủ đầu tư', 'Vinhomes'], ['Quy mô', '512 ha'],
             ['Loại hình', 'Nhà phố liền kề, biệt thự song lập, đơn lập'], ['Tiện ích', 'VinWonders, hơn 100 công viên, suối và hồ cảnh quan'],
             ['Kết nối', '10–15 phút vào trung tâm, khoảng 20 phút ra sân bay']],
         img=['hv1', 'hv3', 'hv7', 'hv4', 'hv5', 'hv6', 'hv8', 'hv2']),
    dict(id='fours-tower', ten='FourS Tower', eb='Căn hộ Nam Đà Nẵng · Sun Group', hero='fo1', vr='https://kuula.co/post/LMQpV',
         sub='Hòa Quý – Đồng Nò · Sun Group', khu='Đà Nẵng · Hòa Quý – Đồng Nò',
         the='Bốn toà tháp 20 tầng cảm hứng bốn mùa, căn hộ studio đến 3PN và căn sân vườn.', tt_ban=('Đang mở bán', 'Now selling'),
         gt='Tháp Bốn Mùa trong hệ sinh thái Sun Group, thuộc khu đô thị ven sông Hòa Quý – Đồng Nò, trên trục Nguyễn Phước Lan – Minh Mạng. Bốn toà tháp lấy cảm hứng từ bộ tranh tứ bình, có dòng căn hộ sân vườn FourS Jardin và hệ tiện ích ngay dưới chân nhà.',
         f=[['4 tháp', '20 tầng + tum, 2 tầng hầm'], ['2.392', 'căn hộ'], ['Studio → 3PN', 'khoảng 31–74 m²'], ['FourS Jardin', 'căn hộ sân vườn']],
         tt=[['Vị trí', 'Lô A3-3, A3-4, A3-5, A3-10 khu đô thị ven sông Hòa Quý – Đồng Nò, đường Nguyễn Phước Lan – Minh Mạng, phường Ngũ Hành Sơn, Đà Nẵng'],
             ['Chủ đầu tư', 'Công ty Cổ phần Địa Cầu (hệ sinh thái Sun Group)'], ['Quy mô', '4 tháp F1, F2, F3, F5 · 20 tầng + tum, 2 tầng hầm · 2.392 căn'],
             ['Pháp lý', 'Sở Xây dựng xác nhận đủ điều kiện bán (VB 17239/SXD-QLN ngày 19/9/2026); bảo lãnh Techcombank'],
             ['Nhận nhà', 'Sun Early Key: dự kiến 31/03/2028 (F1, F5), 31/05/2028 (F2)'], ['Loại hình', 'Studio, 1PN, 2PN, 3PN, căn sân vườn FourS Jardin'],
             ['Tiện ích', 'Hồ bơi, gym, yoga, spa, khu vui chơi trẻ em, thương mại dịch vụ']],
         img=['fo1', 'fo2', 'fo3', 'fo4']),
    dict(id='symphony-5', ten='Sun Symphony 5', eb='Căn hộ ven sông Hàn · Sun Group', hero='sy1', vr='https://kuula.co/post/LkDJw',
         sub='Ven sông Hàn · Sun Group', khu='Đà Nẵng · Ven sông Hàn',
         the='Toà tháp 31 tầng, 1.228 căn hộ, nhìn thẳng sông Hàn và pháo hoa DIFF.', tt_ban=('Đang mở bán', 'Now selling'),
         gt='Mảnh ghép cuối cùng của tổ hợp Sun Symphony Residence, trên đường Lê Văn Duyệt ven sông Hàn. Từ ban công nhìn ra sông Hàn, cầu Rồng, biển và pháo hoa DIFF; phù hợp an cư lẫn khai thác cho thuê.',
         f=[['31 tầng', '1 tầng hầm'], ['1.228', 'căn hộ'], ['Studio → Penthouse', 'dòng căn hộ'], ['Sông Hàn', 'tầm view pháo hoa DIFF']],
         tt=[['Vị trí', 'Đường Lê Văn Duyệt, ven sông Hàn, Đà Nẵng'], ['Chủ đầu tư', 'Sun Group (Sun Property)'],
             ['Quy mô', 'Khu đất 11.371 m², 31 tầng nổi, 1 tầng hầm, 1.228 căn'],
             ['Loại hình', 'Studio 30–33 m² (725 căn), 1PN+ 45–53 m² (331 căn), 2PN 67–70 m² (160 căn), 12 penthouse'],
             ['Loại sản phẩm', 'Căn hộ du lịch (condotel), thời hạn sở hữu 50 năm'], ['Nhận nhà', 'Sun Early Key: dự kiến 30/06/2028'],
             ['Tầm nhìn', 'Sông Hàn, cầu Rồng, biển, pháo hoa DIFF']],
         img=['sy1', 'sy2', 'sy3', 'sy4']),
    dict(id='cora-tower', ten='Cora Tower', eb='Căn hộ Sun Neo City · Sun Group', hero='co1', vr='https://kuula.co/post/LsDcb',
         sub='Sun Neo City · Sun Group', khu='Đà Nẵng · Sun Neo City',
         the='Hai toà tháp 22 tầng, căn hộ studio đến duplex, khối đế shophouse.', tt_ban=('Đang mở bán', 'Now selling'),
         gt='Tổ hợp căn hộ của Sun Group ở lõi khu đô thị Sun Neo City, giao điểm Nguyễn Phước Lan – 29/3, Hoà Xuân. Khối đế shophouse sầm uất, căn hộ từ studio đến duplex, tầm nhìn sông Cẩm Lệ và thành phố.',
         f=[['2 tháp', '22 tầng, 3 tầng hầm'], ['Studio → Duplex', 'khoảng 32–200 m²'], ['Sun Neo City', 'khu đô thị'], ['Shophouse', 'khối đế thương mại']],
         tt=[['Vị trí', 'Giao điểm Nguyễn Phước Lan – 29/3, Hoà Xuân, Đà Nẵng'], ['Chủ đầu tư', 'Sun Group (Sun Property)'], ['Quy mô', '2 tháp, 22 tầng, 3 tầng hầm'],
             ['Loại hình', 'Studio, 1PN, 3PN, duplex, shophouse khối đế'], ['Tiện ích', 'Gym, yoga, spa, khu vui chơi trẻ em, thương mại, công viên']],
         img=['co1', 'co2', 'co3', 'co4']),
]
BY = {d['id']: d for d in DUAN}
for d in DUAN:
    w(d['tt_ban'][0], d['tt_ban'][1])

# Lý do mỗi dự án thuộc nhóm nghỉ dưỡng
ND_LYDO = {
    'sun-saphia': (w('Căn hộ thương mại dịch vụ cách biển khoảng 300m, sổ hồng 50 năm. Hợp để vừa nghỉ dưỡng vừa cho thuê lưu trú ngắn ngày.',
                     'Serviced apartments about 300 m from the beach, 50-year ownership. Suited to holiday use and short-stay rental.')),
    'symphony-5': (w('Căn hộ du lịch (condotel) ven sông Hàn, nhìn thẳng pháo hoa DIFF. Hợp với khách lưu trú theo mùa lễ hội và du lịch.',
                     'Condotel units on the Han River facing the DIFF fireworks. Suited to festival-season and tourist stays.')),
    'hai-van-bay': (w('Đại đô thị nghỉ dưỡng 512 ha với biệt thự, nhà phố ven vịnh và VinWonders. Hợp với ngôi nhà thứ hai của gia đình.',
                      'A 512 ha resort township with bayside villas, townhouses and VinWonders. Suited to a family second home.')),
}

# ---------------------------------------------------------------- bài viết (Điểm tin)
BAI = [
    dict(id='tin-fours-tower-du-dieu-kien-ban', anh='fo2', ngay='18/12/2026', duan='FourS Tower',
         tieu=('FourS Tower đủ điều kiện bán: người mua cần biết gì?', 'FourS Tower is cleared for sale: what buyers should know'),
         tom=('Sở Xây dựng Đà Nẵng đã xác nhận đủ điều kiện bán, kèm bảo lãnh Techcombank. Tóm tắt pháp lý, lịch nhận nhà và chính sách đang áp dụng.',
              'The Da Nang Department of Construction has cleared the project for sale, with a Techcombank guarantee. A summary of legal status, handover dates and current policy.'),
         than=[
             ('p', 'FourS Tower là tổ hợp bốn tòa tháp F1, F2, F3, F5 cao 20 tầng (thêm tum), 2 tầng hầm, tổng 2.392 căn hộ, nằm trong khu đô thị ven sông Hòa Quý – Đồng Nò, trục Nguyễn Phước Lan – Minh Mạng, phường Ngũ Hành Sơn. Chủ đầu tư là Công ty Cổ phần Địa Cầu, thuộc hệ sinh thái Sun Group.',
              'FourS Tower is a complex of four towers (F1, F2, F3, F5), 20 floors plus a rooftop level and 2 basements, with 2,392 apartments in the Hoa Quy – Dong No riverside township on the Nguyen Phuoc Lan – Minh Mang axis, Ngu Hanh Son ward. The developer is Dia Cau JSC, part of the Sun Group ecosystem.'),
             ('h2', 'Pháp lý đã có', 'Legal documents in place'),
             ('p', 'Ngày 19/9/2026, Sở Xây dựng có văn bản số 17239/SXD-QLN xác nhận nhà ở hình thành trong tương lai của dự án đủ điều kiện đưa vào kinh doanh. Dự án có bảo lãnh của Ngân hàng Techcombank. Đây là hai giấy tờ anh chị nên xem trước khi ký bất kỳ văn bản giữ chỗ nào.',
              'On 19/9/2026 the Department of Construction issued document 17239/SXD-QLN confirming that the off-plan homes are eligible for sale. The project carries a Techcombank guarantee. These are the two documents to check before signing any reservation.'),
             ('h2', 'Khi nào nhận nhà?', 'When can buyers move in?'),
             ('p', 'Theo chương trình Sun Early Key, thời điểm nhận nhà dự kiến là 31/03/2028 với tòa F1, F5 và 31/05/2028 với tòa F2. Với tòa F1 và F5, khách thanh toán đến 70% là được nhận nhà sử dụng.',
              'Under the Sun Early Key programme, expected move-in is 31/03/2028 for towers F1 and F5 and 31/05/2028 for F2. In F1 and F5, buyers can move in once 70% has been paid.'),
             ('h2', 'Chính sách bán hàng từ 26/11/2026', 'Sales policy from 26/11/2026'),
             ('ul', ['Tòa F1, F5: chiết khấu Early Bird 5% và không vay 5%; vay tới 70%, hỗ trợ lãi suất tới 30 tháng; miễn phí quản lý 1 năm.',
                     'Tòa F2: chiết khấu Early Bird 3% và không vay 3%; vay tới 70%, hỗ trợ lãi suất tới 24 tháng; miễn phí quản lý 2 năm.',
                     'Thanh toán sớm có chiết khấu riêng theo từng mức 50%, 70%, 95%, hạn áp dụng 25/12/2026.'],
              ['Towers F1, F5: 5% Early Bird and 5% no-loan discounts; loans up to 70% with up to 30 months of interest support; 1 year free management fee.',
               'Tower F2: 3% Early Bird and 3% no-loan discounts; loans up to 70% with up to 24 months of interest support; 2 years free management fee.',
               'Early payment of 50%, 70% or 95% earns separate discounts, valid until 25/12/2026.']),
             ('p', 'Con số chính xác cho từng căn nằm trong phiếu tính giá. Anh chị xem căn đang mở trong bảng hàng, rồi nhắn chị để nhận phiếu tính giá theo đúng phương án thanh toán mình chọn.',
              'Exact figures for each unit are in its price sheet. Check the available units in the price list, then message me for a price sheet based on the payment plan you prefer.'),
         ]),
    dict(id='tin-sun-early-key', anh='sy3', ngay='18/12/2026', duan='Nhiều dự án',
         tieu=('Sun Early Key: lịch nhận nhà sớm tại FourS Tower và Sun Symphony 5', 'Sun Early Key: early move-in dates at FourS Tower and Sun Symphony 5'),
         tom=('Chương trình nhận nhà sớm của Sun Group giúp người mua sử dụng căn hộ trước khi thanh toán đủ. Lịch dự kiến của từng tòa.',
              "Sun Group's early move-in programme lets buyers use their apartment before paying in full. Expected dates for each tower."),
         than=[
             ('p', 'Sun Early Key là chương trình của Sun Group cho phép khách nhận nhà và đưa căn hộ vào sử dụng khi chưa thanh toán hết giá trị hợp đồng. Với người mua để ở, đây là cách dọn vào sớm. Với người mua đầu tư, căn hộ có thể bắt đầu cho thuê sớm hơn.',
              'Sun Early Key is a Sun Group programme that lets buyers take over and use their apartment before the full contract value is paid. Home buyers can move in earlier; investors can start renting out sooner.'),
             ('h2', 'Lịch nhận nhà dự kiến', 'Expected move-in dates'),
             ('ul', ['FourS Tower tòa F1, F5: 31/03/2028, nhận nhà khi thanh toán 70%.',
                     'FourS Tower tòa F2: 31/05/2028.',
                     'Sun Symphony 5: 30/06/2028.'],
              ['FourS Tower towers F1, F5: 31/03/2028, move in after paying 70%.',
               'FourS Tower tower F2: 31/05/2028.',
               'Sun Symphony 5: 30/06/2028.']),
             ('h2', 'Anh chị nên tính gì trước?', 'What to work out first'),
             ('p', 'Nên đặt lịch nhận nhà cạnh tiến độ thanh toán và khoản vay: tháng nào cần có bao nhiêu tiền, lãi suất được hỗ trợ đến khi nào, và từ lúc nhận nhà đến lúc có khách thuê mất bao lâu. Chị lập bảng dòng tiền theo từng căn để anh chị nhìn rõ trước khi quyết định.',
              'Put the move-in date next to the payment schedule and the loan: how much is needed each month, how long interest support lasts, and how long it takes from handover to the first tenant. I prepare a unit-by-unit cash-flow table so you can see it clearly before deciding.'),
             ('p', 'Ngày nhận nhà là ngày dự kiến theo chính sách bán hàng của chủ đầu tư và có thể được điều chỉnh. Chị luôn gửi kèm văn bản chính sách gốc khi tư vấn.',
              "Move-in dates are expected dates under the developer's sales policy and may change. I always send the original policy document with my advice."),
         ]),
    dict(id='tin-sun-saphia-sap-ra-hang', anh='ss4', ngay='18/12/2026', duan='Sun Saphia Residence',
         tieu=('Sun Saphia Residence: thông tin cần biết trước ngày ra hàng', 'Sun Saphia Residence: what to know before units are released'),
         tom=('Tháp căn hộ mặt biển đầu tiên của Sun Group tại Đà Nẵng chưa ra hàng. Quy mô, cơ cấu căn và cách nhận bảng hàng sớm.',
              "Sun Group's first beachfront tower in Da Nang has not released units yet. Scale, unit mix and how to get the price list early."),
         than=[
             ('p', 'Sun Saphia Residence nằm ở ngã ba Võ Nguyên Giáp – Trường Sa – Nguyễn Đức Thuận, cách bãi biển khoảng 300m. Dự án gồm 1 tháp cao 114 m, 30 tầng nổi, 2 tầng hầm, trên khu đất 3.720,1 m², tổng 782 căn hộ. Kiến trúc đưa nét điêu khắc Champa vào hình khối đương đại.',
              'Sun Saphia Residence stands at the junction of Vo Nguyen Giap, Truong Sa and Nguyen Duc Thuan, about 300 m from the beach. It is a single 114 m tower with 30 floors and 2 basements on a 3,720.1 m² site, 782 apartments in total. The architecture brings Cham sculpture into a contemporary form.'),
             ('h2', 'Cơ cấu căn hộ', 'Unit mix'),
             ('ul', ['Studio 30–31 m²: 513 căn.', '1PN+ 50–51 m²: 108 căn.', '2PN 60–70 m²: 133 căn.', '28 căn loại khác.'],
              ['Studio 30–31 m²: 513 units.', '1BR+ 50–51 m²: 108 units.', '2BR 60–70 m²: 133 units.', '28 other units.']),
             ('h2', 'Pháp lý và bàn giao', 'Legal status and handover'),
             ('p', 'Sản phẩm là căn hộ thương mại dịch vụ, sổ hồng sở hữu 50 năm. Thời điểm bàn giao dự kiến là tháng 11/2028. Dự án ra quân đội ngũ kinh doanh ngày 23/10/2026.',
              'The units are serviced (commercial) apartments with a 50-year ownership certificate. Handover is expected in November 2028. The sales launch event took place on 23/10/2026.'),
             ('h2', 'Nhận bảng hàng ngay khi mở bán', 'Get the price list as soon as sales open'),
             ('p', 'Hiện dự án chưa ra hàng nên chưa có giá từng căn. Anh chị có thể tham quan VR 360° và để lại nhu cầu (tầng, hướng, loại căn, ngân sách). Khi có bảng hàng, chị gửi ngay những căn khớp nhu cầu.',
              'Units have not been released, so there are no unit prices yet. You can take the VR 360° tour and leave your preferences (floor, facing, unit type, budget). When the price list comes out, I will send the matching units straight away.'),
         ]),
]
for b in BAI:
    w(b['tieu'][0], b['tieu'][1])
    w(b['tom'][0], b['tom'][1])

# ---------------------------------------------------------------- khung trang
NAV = [
    ('bat-dong-san', w('Bất động sản', 'Real estate'), 'bat-dong-san.html'),
    ('nghi-duong', w('BĐS nghỉ dưỡng', 'Resort property'), 'bds-nghi-duong.html'),
    ('cho-thue', w('BĐS cho thuê', 'Rentals'), 'bds-cho-thue.html'),
    ('tu-van', w('Tư vấn đầu tư', 'Investment advice'), 'tu-van-dau-tu.html'),
    ('tin-tuc', w('Tin tức', 'News'), 'tin-tuc.html'),
    ('lien-he', w('Liên hệ', 'Contact'), 'lien-he.html'),
]


def plink(i):
    return f'du-an-{i}.html'


def sub_menu(key):
    if key == 'bat-dong-san':
        cols = []
        for cid, ten, _, ids in CDT:
            cols.append(f'<div><a class="gh" href="bat-dong-san.html#{cid}"><span>{w("Chủ đầu tư", "Developer")}</span> · {ten}</a>' +
                        ''.join(f'<a href="{plink(i)}">{BY[i]["ten"]}<small>{BY[i]["sub"]}</small></a>' for i in ids) + '</div>')
        cols.append(f'<div><span class="gh">{w("Tra cứu", "Look up")}</span>'
                    f'<a href="bang-hang.html">{w("Bảng hàng", "Price list")}<small>{w("Căn sẵn sàng bán", "Units available")}</small></a>'
                    f'<a href="bat-dong-san.html">{w("Tất cả dự án", "All projects")}<small>{w("Theo chủ đầu tư", "By developer")}</small></a>'
                    f'<a href="bat-dong-san.html#loai-hinh">{w("Theo loại hình", "By property type")}<small>{w("Căn hộ, nhà phố, biệt thự", "Apartments, townhouses, villas")}</small></a></div>')
        return '<div class="sub mega">' + ''.join(cols) + '</div>'
    if key == 'nghi-duong':
        return '<div class="sub">' + ''.join(f'<a href="{plink(i)}">{BY[i]["ten"]}<small>{BY[i]["sub"]}</small></a>' for i in NGHI_DUONG) + \
            f'<a href="bds-nghi-duong.html#luu-y">{w("Lưu ý khi mua nghỉ dưỡng", "Before buying resort property")}</a></div>'
    if key == 'cho-thue':
        return (f'<div class="sub"><a href="bds-cho-thue.html#tim-thue">{w("Tìm căn thuê", "Find a rental")}</a>'
                f'<a href="bds-cho-thue.html#ky-gui">{w("Ký gửi cho thuê", "List your property")}</a>'
                f'<a href="bds-cho-thue.html#quy-trinh">{w("Quy trình cho thuê", "Rental process")}</a></div>')
    if key == 'tu-van':
        return (f'<div class="sub"><a href="tu-van-dau-tu.html#dich-vu">{w("Dịch vụ tư vấn", "Advisory services")}</a>'
                f'<a href="tu-van-dau-tu.html#tai-chinh">{w("Phương án tài chính", "Financial planning")}</a>'
                f'<a href="tu-van-dau-tu.html#phap-ly">{w("Kiểm tra pháp lý", "Legal checklist")}</a>'
                f'<a href="tu-van-dau-tu.html#hoi-dap">{w("Hỏi đáp", "FAQ")}</a></div>')
    if key == 'tin-tuc':
        return (f'<div class="sub"><a href="tin-tuc.html#diem-tin">{w("Điểm tin dự án", "Project briefs")}</a>'
                f'<a href="tin-tuc.html#bao-chi">{w("Báo chí viết về dự án", "In the press")}</a>'
                f'<a href="tin-tuc.html#cot-moc">{w("Cột mốc 2026", "2026 milestones")}</a></div>')
    if key == 'lien-he':
        return (f'<div class="sub"><a href="tel:{PHONE}">{w("Gọi 0935 082 086", "Call 0935 082 086")}</a>'
                f'<a href="{ZALO}" target="_blank" rel="noopener">{w("Nhắn Zalo", "Message on Zalo")}</a>'
                f'<a href="lien-he.html#lien-he">{w("Để lại thông tin", "Leave your details")}</a>'
                f'<a href="gioi-thieu.html">{w("Về Hồng Gấm", "About Hong Gam")}</a></div>')
    return ''


LOGO = ('<a class="logo" href="index.html" data-noi18n aria-label="Hồng Gấm Luxury Living · Trang chủ">'
        '<img class="lm" src="logo-mark.svg" alt="" width="48" height="60">'
        '<span class="lt"><span class="ln">Hồng Gấm</span><span class="lr">Luxury Living</span></span></a>')


def header(active):
    items = ''.join(f'<div class="mi{" on" if k == active else ""}"><a href="{href}"{" aria-current=page" if k == active else ""}>{ten}</a>{sub_menu(k)}</div>'
                    for k, ten, href in NAV)
    return f'''<a class="skip" href="#main">{w("Bỏ qua menu", "Skip to content")}</a>
<header>
  <div class="wrap hrow">
    <button class="mbtn" id="mbtn" type="button" aria-expanded="false" aria-controls="menu" aria-label="{w("Mở menu", "Open menu")}"><i></i><i></i><i></i></button>
    {LOGO}
    <div class="hright" aria-hidden="true"></div>
  </div>
  <nav class="menu" id="menu" aria-label="{w("Mục chính", "Main menu")}">{items}</nav>
</header>'''


def footer():
    duan = ''.join(f'<a href="{plink(d["id"])}">{d["ten"]}</a>' for d in DUAN)
    mail = f'<a href="mailto:{EMAIL}">{EMAIL}</a>' if EMAIL else ''
    return f'''<footer><div class="wrap">
  <div class="fcols">
    <div class="fbrand">{LOGO}<p class="tg">{TAGLINE}</p><p>{w("Căn hộ nghỉ dưỡng cao cấp tại Đà Nẵng", "Luxury resort apartments in Da Nang")}</p></div>
    <nav aria-label="{w("Dự án", "Projects")}"><b>{w("Bất động sản", "Real estate")}</b>{duan}<a href="bang-hang.html">{w("Bảng hàng", "Price list")}</a></nav>
    <nav aria-label="{w("Dịch vụ", "Services")}"><b>{w("Dịch vụ", "Services")}</b><a href="bds-nghi-duong.html">{w("BĐS nghỉ dưỡng", "Resort property")}</a><a href="bds-cho-thue.html">{w("BĐS cho thuê", "Rentals")}</a><a href="tu-van-dau-tu.html">{w("Tư vấn đầu tư", "Investment advice")}</a><a href="tin-tuc.html">{w("Tin tức", "News")}</a><a href="gioi-thieu.html">{w("Về chúng tôi", "About us")}</a></nav>
    <div><b>{w("Liên hệ", "Contact")}</b><a href="tel:{PHONE}">{PHONE_SHOW}</a><a href="{ZALO}" target="_blank" rel="noopener">Zalo</a>{mail}<a href="https://www.facebook.com/honggamdc/" target="_blank" rel="noopener">Facebook</a><a href="https://www.tiktok.com/@gam14595" target="_blank" rel="noopener">TikTok</a></div>
  </div>
  <div class="fb"><span>© 2026 Hồng Gấm Luxury Living · {TAGLINE}</span><span>Hình ảnh dự án thuộc chủ đầu tư Sun Group và Vinhomes · Thông tin mang tính tham khảo</span></div>
</div></footer>'''


CHUNG_CUOI = '''<div id="lb" role="dialog" aria-label="Xem ảnh lớn"><img alt=""><p></p><button id="lbx" aria-label="Đóng">×</button><button id="lbp" aria-label="Ảnh trước">←</button><button id="lbn" aria-label="Ảnh sau">→</button></div>
<div id="chat" role="dialog" aria-label="Trò chuyện tư vấn" hidden>
 <div class="ch-h"><img src="portrait.png" alt=""><div><b>Hồng Gấm Luxury Living</b><small id="ch-st">Đang trực tuyến · trả lời trong 5 phút</small></div><button id="ch-x" type="button" aria-label="Đóng">×</button></div>
 <div id="ch-b" class="ch-b" aria-live="polite"></div>
 <div class="ch-ch"><a href="tel:0935082086">Gọi 0935 082 086</a><a href="https://zalo.me/0935082086" target="_blank" rel="noopener">Zalo</a><a href="https://wa.me/84935082086" target="_blank" rel="noopener">WhatsApp</a><a href="https://t.me/honggam_cskh_bot" target="_blank" rel="noopener">Telegram</a><a href="https://m.me/honggamdc" target="_blank" rel="noopener">Messenger</a><a href="https://www.tiktok.com/@gam14595" target="_blank" rel="noopener">TikTok</a></div>
</div>
<button id="teaser" type="button" hidden>Gấm gửi anh chị bảng giá tháng 12 ngay nhé, bấm để chat</button>
<div class="fl3"><a class="fp" href="https://zalo.me/0935082086" target="_blank" rel="noopener">Zalo</a><a class="fp" href="tel:0935082086">Gọi ngay</a><button class="btn" id="fab" type="button" aria-expanded="false" aria-controls="chat">✦ Trợ lý</button></div>'''

PAGES = []  # đường dẫn cho sitemap


def page(fname, title, desc, body, active='', og='hv2', banghang=False):
    full = BRAND + ' · Bất động sản cao cấp Đà Nẵng' if fname == 'index.html' else f'{title} · {BRAND}'
    path = '' if fname == 'index.html' else fname
    scripts = ('<script src="bang-hang.js"></script>' if banghang else '') + \
        '<script src="i18n-trang.js"></script><script src="i18n.js"></script>' + \
        ('<script src="bang-hang-ui.js"></script>' if banghang else '') + '<script src="site.js"></script>'
    doc = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{DOMAIN}/{path}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{DOMAIN}/img/{og}.jpg">
<meta property="og:url" content="{DOMAIN}/{path}">
<meta name="theme-color" content="#0b0b0b">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Be+Vietnam+Pro:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css">
</head>
<body>
{header(active)}
<main id="main">
{body}
</main>
{footer()}
{CHUNG_CUOI}
{scripts}
</body>
</html>
'''
    open(os.path.join(ROOT, fname), 'w').write(doc)
    PAGES.append(path)


# ---------------------------------------------------------------- khối dùng lại
def page_head(img, crumbs, eb, h1, lead=''):
    bc = f'<a href="index.html">{w("Trang chủ", "Home")}</a>' + ''.join(
        f' &nbsp;/&nbsp; <a href="{h}">{t}</a>' if h else f' &nbsp;/&nbsp; <span>{t}</span>' for t, h in crumbs)
    return f'''<section class="dh sm" style="background-image:url(img/{img}.jpg)"><div class="wrap">
  <nav class="bc" aria-label="{w("Đường dẫn", "Breadcrumb")}">{bc}</nav><span class="eb">{eb}</span><h1>{h1}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}
</div></section>'''


def card(d):
    return (f'<a class="card" href="{plink(d["id"])}"><figure><img src="img/{d["hero"]}.jpg" alt="{d["ten"]}" loading="lazy"></figure>'
            f'<div><span class="eb">{d["khu"]}</span><h3>{d["ten"]}</h3><p>{d["the"]}</p><cite>{d["sub"].split(" · ")[-1]}</cite>'
            f'<b class="{"soon" if d["tt_ban"][1] == "Coming soon" else ""}">{d["tt_ban"][0]}</b></div></a>')


def proj_row(d, rev=False, ly_do=''):
    kv = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in d['f'])
    vr = f'<a class="vr" href="{d["vr"]}" target="_blank" rel="noopener">Tham quan VR 360°</a>' if d['vr'] else ''
    return f'''<article class="proj{" rev" if rev else ""} rv" id="{d["id"]}">
    <div class="art"><img src="img/{d["hero"]}.jpg" alt="{d["ten"]}" loading="lazy"></div>
    <div><span class="eb">{d["eb"]}</span><h3>{d["ten"]}</h3><p>{ly_do or d["gt"]}</p>
      <div class="kv">{kv}</div>
      <div class="albums"><a class="pg" href="{plink(d["id"])}">Xem trang dự án →</a><a href="bang-hang.html?duan={d["id"]}">{w("Bảng hàng", "Price list")}</a>{vr}</div>
      <a class="btn" href="#lien-he" data-proj="{d["ten"]}">{w("Nhận bảng giá", "Get the price list")}</a>
    </div>
  </article>'''


DA_OPTS = ['Sun Saphia Residence', 'Vinhomes Hải Vân Bay', 'FourS Tower', 'Sun Symphony 5', 'Cora Tower', 'Capital Square', 'Nhiều dự án',
           w('Chưa chọn dự án', 'Not decided yet')]
MUC_OPTS = ['Để ở', 'Nghỉ dưỡng', 'Đầu tư cho thuê', w('Tìm căn thuê', 'Find a rental'), w('Ký gửi cho thuê', 'List your property'),
            w('Tư vấn đầu tư', 'Investment advice')]


def contact(proj='', muc='', title=None, lead=None):
    title = title or w('Liên hệ', 'Contact')
    lead = lead or 'Để lại nhu cầu, chị gửi anh chị bảng hàng, chính sách và căn đẹp còn trống trong ngày.'
    da = ''.join(f'<option{" selected" if o == proj else ""}>{o}</option>' for o in DA_OPTS)
    mc = ''.join(f'<option{" selected" if o == muc else ""}>{o}</option>' for o in MUC_OPTS)
    mail = f'<div><i>@</i><span><small>Email</small><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></span></div>' if EMAIL else ''
    return f'''<section id="lien-he"><div class="wrap ct">
  <div class="rv">
    <span class="eb">{w("Liên hệ", "Contact")}</span>
    <h2>{title}</h2>
    <p class="lead">{lead}</p>
    <div class="ways">
      <div><i>☎</i><span><small>Hotline / Zalo</small><span><a id="phone" href="tel:{PHONE}">{PHONE_SHOW}</a> · <a href="{ZALO}" target="_blank" rel="noopener">Zalo</a></span></span></div>
      <div><i>✉</i><span><small>WhatsApp / Telegram</small><span><a href="https://wa.me/84935082086" target="_blank" rel="noopener">WhatsApp</a> · <a href="https://t.me/honggam_cskh_bot" target="_blank" rel="noopener">Telegram (tư vấn tự động 24/7)</a> · 0935 082 086</span></span></div>
      {mail}
      <div><i>f</i><span><small>Fanpage / TikTok</small><span><a href="https://www.facebook.com/honggamdc/" target="_blank" rel="noopener">facebook.com/honggamdc</a> · <a href="https://www.tiktok.com/@gam14595" target="_blank" rel="noopener">@gam14595</a></span></span></div>
      <div><i>⌂</i><span><small>Khu vực làm việc</small><span>Đà Nẵng · Ngũ Hành Sơn · Liên Chiểu</span></span></div>
    </div>
  </div>
  <form id="f" class="rv">
    <div class="row">
      <label>Họ và tên<input id="n" required autocomplete="name"></label>
      <label>Số điện thoại<input id="p" type="tel" required autocomplete="tel"></label>
    </div>
    <div class="row">
      <label>Dự án quan tâm<select id="d">{da}</select></label>
      <label>Mục đích<select id="m">{mc}</select></label>
    </div>
    <label>Lời nhắn<textarea id="t" placeholder="Ví dụ: cần căn 2PN view biển, ngân sách khoảng…"></textarea></label>
    <div><button class="btn" type="submit" id="sb">Gửi yêu cầu tư vấn</button><a class="btn" id="sbw" target="_blank" rel="noopener" style="display:none">Gửi yêu cầu tư vấn</a></div>
    <div id="ok" role="status"><b id="okt">Tin nhắn đã sẵn sàng.</b> <span id="okd">Bấm chép rồi dán vào Zalo, hoặc gửi thẳng qua WhatsApp để chị phản hồi ngay.</span><pre id="msg"></pre><div id="okb" style="display:flex;flex-wrap:wrap;gap:10px"><button class="btn" type="button" id="cp">Chép tin nhắn</button><a class="btn ghost" id="wa" target="_blank" rel="noopener">Gửi qua WhatsApp</a><a class="btn ghost" href="{ZALO}" target="_blank" rel="noopener">Mở Zalo</a></div></div>
  </form>
</div></section>'''


def cta(eb, h, p, btns):
    b = ''.join(f'<a class="btn{" ol" if i else ""}" href="{href}">{t}</a>' for i, (t, href) in enumerate(btns))
    return f'''<section class="cta"><div class="wrap center rv"><span class="eb">{eb}</span><h2>{h}</h2><p class="lead">{p}</p><div class="acts">{b}</div></div></section>'''


def news_card(b):
    return (f'<a href="{b["id"]}.html"><time>{b["ngay"]} · <span>{w("Điểm tin", "Brief")}</span></time><h3>{b["tieu"][0]}</h3>'
            f'<p>{b["tom"][0]}</p><u>{w("Đọc tiếp", "Read more")}</u></a>')


TYPES = '''<div class="types rv">
    <a class="ty" href="bds-nghi-duong.html"><img src="img/ss1.jpg" alt="" loading="lazy"><h3>Căn hộ mặt biển</h3><span>Sun Saphia · Symphony 5 · FourS · Cora Tower</span><u>Xem dự án →</u></a>
    <a class="ty" href="du-an-hai-van-bay.html"><img src="img/hv4.jpg" alt="" loading="lazy"><h3>Nhà phố liền kề</h3><span>Bạch Vân, Đảo Ngọc · Vinhomes Hải Vân Bay</span><u>Xem dự án →</u></a>
    <a class="ty" href="du-an-hai-van-bay.html"><img src="img/hv3.jpg" alt="" loading="lazy"><h3>Biệt thự đơn lập, song lập</h3><span>Vịnh Mây, Bạch Vân · Vinhomes Hải Vân Bay</span><u>Xem dự án →</u></a>
    <a class="ty" href="bds-cho-thue.html"><img src="img/hv8.jpg" alt="" loading="lazy"><h3>Nghỉ dưỡng và cho thuê</h3><span>Gần VinWonders, biển và trung tâm Đà Nẵng</span><u>Xem dự án →</u></a>
  </div>'''

PRESS = '''<div class="news rv">
    <a href="https://tuoitre.vn/ra-mat-vinhomes-hai-van-bay-bieu-tuong-do-thi-vinh-bien-toan-cau-20260420130000161.htm" target="_blank" rel="noopener"><time>20/04/2026 · Tuổi Trẻ</time><h3>Vinhomes Hải Vân Bay chính thức ra mắt</h3><p>Đại đô thị vịnh biển đi kèm tổ hợp VinWonders vận động – thể thao mạo hiểm quy mô 24,8 ha.</p><u>Đọc bài</u></a>
    <a href="https://vtcnews.vn/giai-ma-suc-hut-cua-quy-dinh-thu-trien-doi-huong-vinh-tai-vinh-may-ar1034612.html" target="_blank" rel="noopener"><time>19/08/2026 · VTC News</time><h3>Sức hút dinh thự triền đồi Vịnh Mây</h3><p>Quần thể biệt thự khép kín hướng vịnh, giữa hệ hơn 100 công viên, suối và hồ cảnh quan.</p><u>Đọc bài</u></a>
    <a href="https://anninhthudo.vn/1500-chuyen-vien-kinh-doanh-khuay-dong-su-kien-ra-quan-du-an-sun-saphia-residence-tai-da-nang-post673313.antd" target="_blank" rel="noopener"><time>23/10/2026 · An ninh Thủ đô</time><h3>Sun Saphia Residence ra quân với 1.500 chuyên viên</h3><p>Lễ kick-off “Đón ánh dương, giao hoà nhịp sống” hâm nóng thị trường Đà Nẵng cuối năm.</p><u>Đọc bài</u></a>
    <a href="https://doanhnhan.baophapluat.vn/sun-saphia-residence-khi-vu-dieu-di-san-an-chua-trong-hinh-hai-duong-dai.html" target="_blank" rel="noopener"><time>11/11/2026 · Báo Pháp luật Việt Nam</time><h3>Kiến trúc Champa trong hình hài đương đại</h3><p>Điểm khác biệt về thiết kế của tháp căn hộ mặt biển đầu tiên do Sun Group phát triển tại Đà Nẵng.</p><u>Đọc bài</u></a>
    <a href="https://tienphong.vn/dao-ngoc-mien-dat-cua-nhung-trai-nghiem-mang-tam-voc-diem-den-quoc-te-post1874877.tpo" target="_blank" rel="noopener"><time>Tiền Phong</time><h3>Đảo Ngọc – trái tim trải nghiệm</h3><p>Quy hoạch lấy cảm hứng từ bờ biển Costa Smeralda, phục vụ cả du khách lẫn cư dân lâu dài.</p><u>Đọc bài</u></a>
    <a href="https://tienphong.vn/bach-van-gia-san-an-cu-tron-ven-cho-gia-dinh-da-the-he-tai-vinhomes-hai-van-bay-post1868192.tpo" target="_blank" rel="noopener"><time>Tiền Phong</time><h3>Bạch Vân cho gia đình nhiều thế hệ</h3><p>Khoảng 10–15 phút vào trung tâm, 20 phút ra sân bay quốc tế Đà Nẵng.</p><u>Đọc bài</u></a>
  </div>'''

STEPS = '''<div class="steps rv" id="quy-trinh">
    <div><h3>Lắng nghe</h3><p>Hiểu mục đích, ngân sách và kỳ vọng của anh chị trước khi giới thiệu bất kỳ căn nào.</p></div>
    <div><h3>Đi xem thực tế</h3><p>Cùng thăm dự án, nhà mẫu và tầm view để quyết định dựa trên điều mắt thấy.</p></div>
    <div><h3>Chốt căn an toàn</h3><p>Rà soát pháp lý, chính sách và tiến độ thanh toán, giữ chỗ đúng quy trình.</p></div>
    <div><h3>Đồng hành lâu dài</h3><p>Theo sát tới bàn giao, hoàn thiện và khai thác cho thuê.</p></div>
  </div>'''

MOC = '''<div class="tl" id="cot-moc">
    <div class="ti rv"><div class="tx"><b>04/2026</b><h3>Vinhomes Hải Vân Bay ra mắt</h3><p>Ngày 20/04/2026 dự án ra mắt thị trường, mở bán phân khu Bạch Vân.</p></div><img src="img/hv4.jpg" alt="Khu Bạch Vân" loading="lazy"></div>
    <div class="ti rv"><div class="tx"><b>08/2026</b><h3>Biệt thự triền đồi Vịnh Mây</h3><p>Quỹ biệt thự Vịnh Mây thu hút nhà đầu tư nhờ tầm nhìn ôm trọn vịnh biển.</p></div><img src="img/hv3.jpg" alt="Vịnh Mây" loading="lazy"></div>
    <div class="ti rv"><div class="tx"><b>09/2026</b><h3>''' + w('FourS Tower đủ điều kiện bán', 'FourS Tower cleared for sale') + '</h3><p>' + \
    w('Sở Xây dựng xác nhận đủ điều kiện bán ngày 19/9/2026, bảo lãnh Techcombank.', 'The Department of Construction confirmed eligibility for sale on 19/9/2026, with a Techcombank guarantee.') + \
    '''</p></div><img src="img/fo2.jpg" alt="FourS Tower" loading="lazy"></div>
    <div class="ti rv"><div class="tx"><b>10/2026</b><h3>Sun Saphia Residence ra quân</h3><p>Ngày 23/10/2026 – dự án căn hộ mặt biển đầu tiên của Sun Group tại Đà Nẵng.</p></div><img src="img/ss7.jpg" alt="Sảnh Sun Saphia" loading="lazy"></div>
    <div class="ti rv"><div class="tx"><b>12/2026</b><h3>Bảng hàng mới</h3><p>''' + \
    w('Bảng hàng và chính sách bán hàng tháng 12 của các dự án đang phân phối đã được cập nhật trên website.', 'December price lists and sales policies for all projects I distribute are now on the website.') + \
    '''</p></div><img src="img/ss6.jpg" alt="Hồ bơi Sun Saphia" loading="lazy"></div>
  </div>'''

SVC = '''<div class="svc rv">
    <div id="dv1"><em>01</em><i><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg></i><h3>Chọn căn đúng nhu cầu</h3><p>So sánh tầng, trục, hướng view và mặt bằng để chọn căn hợp ở, nghỉ dưỡng hay cho thuê.</p></div>
    <div id="dv2"><em>02</em><i><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M4 19V9m6 10V5m6 14v-7m4 7H2"/></svg></i><h3>Phương án tài chính</h3><p>Tính dòng tiền theo chính sách bán hàng, tiến độ thanh toán và các gói vay ngân hàng.</p></div>
    <div id="dv3"><em>03</em><i><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M6 3h9l4 4v14H6z"/><path d="M9 12h7M9 16h7M9 8h3"/></svg></i><h3>Pháp lý minh bạch</h3><p>Đọc kỹ hợp đồng, pháp lý dự án và tiêu chuẩn bàn giao cùng anh chị trước khi xuống tiền.</p></div>
    <div id="dv4"><em>04</em><i><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></i><h3>Đồng hành sau bàn giao</h3><p>Hỗ trợ nhận nhà, hoàn thiện nội thất và kết nối khai thác cho thuê lưu trú.</p></div>
  </div>'''


def ul(items_vi, items_en, cls='chk'):
    return E('ul', ''.join(f'<li>{x}</li>' for x in items_vi), ''.join(f'<li>{x}</li>' for x in items_en), f'class="{cls}"')


# ================================================================= TRANG CHỦ
def trang_chu():
    cats = [
        ('bat-dong-san.html', 'ss1', w('Bất động sản', 'Real estate'), w('Dự án căn hộ theo chủ đầu tư Sun Group, Vinhomes', 'Apartment projects by Sun Group and Vinhomes')),
        ('bds-nghi-duong.html', 'hv7', w('BĐS nghỉ dưỡng', 'Resort property'), w('Căn hộ biển, condotel, biệt thự ven vịnh', 'Beach apartments, condotels, bayside villas')),
        ('bds-cho-thue.html', 'sy3', w('BĐS cho thuê', 'Rentals'), w('Tìm căn thuê hoặc ký gửi căn của anh chị', 'Find a rental or list your own property')),
        ('tu-van-dau-tu.html', 'fo3', w('Tư vấn đầu tư', 'Investment advice'), w('Dòng tiền, pháp lý, chọn căn đúng mục tiêu', 'Cash flow, legal checks, choosing the right unit')),
    ]
    tiles = ''.join(f'<a class="ty" href="{h}"><img src="img/{i}.jpg" alt="" loading="lazy"><h3>{t}</h3><span>{s}</span><u>{w("Xem chi tiết →", "View details →")}</u></a>' for h, i, t, s in cats)
    body = f'''<section class="hero" id="top">
  <div class="hbg" aria-hidden="true"><i class="on" style="background-image:url(img/hv2.jpg)" data-c="Vinhomes Hải Vân Bay · Đà Nẵng"></i><i style="background-image:url(img/ss1.jpg)" data-c="Sun Saphia Residence · Đà Nẵng"></i><i style="background-image:url(img/hv7.jpg)" data-c="Đảo Ngọc · Vinhomes Hải Vân Bay"></i><i style="background-image:url(img/hv3.jpg)" data-c="Vịnh Mây · Vinhomes Hải Vân Bay"></i></div><div class="hcap" id="hcap">Vinhomes Hải Vân Bay · Đà Nẵng</div>
  <div class="wrap">
    <div class="htxt">
      <span class="eb">Căn hộ nghỉ dưỡng cao cấp tại Đà Nẵng</span>
      <h1>Sở hữu một góc biển Đà Nẵng,<br><em>an tâm từ căn đầu tiên.</em></h1>
      <p class="tg">{TAGLINE}</p>
      <p>{w("Tư vấn căn hộ, căn hộ nghỉ dưỡng và biệt thự của Sun Group, Vinhomes tại Đà Nẵng: chọn đúng căn để ở, nghỉ dưỡng hay khai thác dòng tiền.", "Advice on apartments, resort apartments and villas by Sun Group and Vinhomes in Da Nang: the right unit to live in, holiday in or rent out.")}</p>
      <div class="crumb">Curated by Hồng Gấm</div>
      <div class="acts"><a class="btn" href="bang-hang.html">{w("Xem bảng hàng", "View price list")}</a><a class="btn ol" href="bat-dong-san.html">Xem dự án</a></div>
      <div class="facts">
        <div><b>300m</b><span>Sun Saphia cách biển</span></div>
        <div><b>30 tầng</b><span>Tháp căn hộ Sun Saphia</span></div>
        <div><b>512 ha</b><span>Đại đô thị Hải Vân Bay</span></div>
      </div>
    </div>
    <div class="hpic"><img src="portrait.png" alt="Chân dung chuyên viên tư vấn trong áo vest trắng"></div>
  </div>
</section>
<div class="mq" aria-hidden="true"><div>{"".join(f"<span>{d['ten']}</span><span>✦</span>" for d in DUAN * 2)}</div></div>
<section id="danh-muc"><div class="wrap">
  <div class="center rv"><span class="eb">{w("Danh mục", "Categories")}</span>{E("h2", "Anh chị đang tìm <em>điều gì?</em>", "What are you <em>looking for?</em>")}
  <p class="lead">{w("Mỗi danh mục là một trang riêng, có đủ dự án, bảng hàng và cách chị đồng hành.", "Each category has its own page with projects, price lists and how I can help.")}</p></div>
  <div class="types rv">{tiles}</div>
</div></section>
<section id="du-an" style="background:var(--deep)"><div class="wrap">
  <div class="head2 rv"><div><span class="eb">Bộ sưu tập</span><h2 data-en="Project &lt;em&gt;collection&lt;/em&gt;">Bộ sưu tập <em>dự án</em></h2></div><p class="tg">Không nhiều, nhưng mỗi dự án đều đáng để sở hữu.</p></div>
  <div class="cards rv">{"".join(card(d) for d in DUAN)}</div>
  <div class="center" style="margin-top:36px"><a class="btn ol" href="bat-dong-san.html">{w("Tất cả dự án theo chủ đầu tư", "All projects by developer")}</a></div>
</div></section>
<section class="pvt" id="quy-can"><div class="wrap">
  <div class="rv"><span class="eb">Quỹ căn độc quyền · <span id="qc-ngay">Tháng 12/2026</span></span><h2>Căn đẹp hiếm.<br><em>Giới thiệu riêng.</em></h2>
  <p class="tg">Có những căn chỉ xuất hiện trong bảng hàng nội bộ.</p>
  <p class="lead">Quỹ căn độc quyền được cập nhật theo bảng hàng chủ đầu tư từng tuần. Chị gửi riêng danh sách căn còn trống, giá và chính sách phù hợp với nhu cầu của anh chị.</p>
  <div class="acts"><a class="btn" href="bang-hang.html">Xem bảng hàng</a><a class="btn ol" href="lien-he.html">{w("Nhận tư vấn riêng", "Get personal advice")}</a></div>
  <small>Tận tâm · Minh bạch · Bảo mật</small></div>
  <div class="pl rv" id="qc-tom"></div>
</div></section>
<section class="quote"><div class="wrap rv">
  <blockquote>Một căn nhà tốt là căn nhà khiến anh chị yên tâm cả khi ở lẫn khi đầu tư.</blockquote>
  <cite>Hồng Gấm Luxury Living</cite>
</div></section>
<section id="tin-tuc"><div class="wrap">
  <div class="head2 rv"><div><span class="eb">{w("Điểm tin BĐS", "Property briefs")}</span><h2>{w("Tin mới từ dự án", "Latest from the projects")}</h2></div><a class="btn ol" href="tin-tuc.html">{w("Tất cả tin tức", "All news")}</a></div>
  <div class="news rv">{"".join(news_card(b) for b in BAI)}</div>
</div></section>
<section id="ve-toi" style="background:var(--deep)"><div class="wrap about">
  <div class="ph rv"><img src="portrait.png" alt="Chân dung Hồng Gấm" loading="lazy"></div>
  <div class="rv">
    <span class="eb">Về chúng tôi · Hồng Gấm Luxury Living</span>
    <h2 class="nm">Hồng Gấm</h2>
    <p class="tg">{TAGLINE}</p>
    <p class="lead">Chị là chuyên viên tư vấn bất động sản tại Đà Nẵng, tập trung vào dòng sản phẩm ven biển của Sun Group và Vinhomes. Chị chọn làm ít dự án nhưng hiểu thật sâu từng dự án — từ mặt bằng, trục căn đến chính sách bán hàng — để mỗi lời khuyên đều có cơ sở.</p>
    <div class="acts2"><a class="btn" href="gioi-thieu.html">{w("Tìm hiểu thêm", "Learn more")}</a><a class="btn ol" href="lien-he.html">Đặt lịch tư vấn riêng</a></div>
  </div>
</div></section>
{contact()}'''
    page('index.html', BRAND, 'Hồng Gấm Luxury Living – tư vấn căn hộ nghỉ dưỡng cao cấp, căn hộ và biệt thự Sun Group, Vinhomes tại Đà Nẵng. Bảng hàng cập nhật, tư vấn đầu tư, cho thuê.',
         body, banghang=True)


# ================================================================= BẤT ĐỘNG SẢN
def bat_dong_san():
    groups = ''
    for cid, ten, mo, ids in CDT:
        rows = ''.join(proj_row(BY[i], rev=k % 2 == 1) for k, i in enumerate(ids))
        groups += f'''<section class="cdt" id="{cid}"><div class="wrap">
  <div class="head2 rv"><div><span class="eb">{w("Chủ đầu tư", "Developer")}</span><h2>{ten}</h2></div><p class="tg">{len(ids)} <span>{w("dự án chị đang phân phối", "projects I distribute")}</span></p></div>
  <p class="lead rv">{mo}</p>
  {rows}
</div></section>'''
    jump = ''.join(f'<a href="#{cid}">{ten}<small>{len(ids)}</small></a>' for cid, ten, _, ids in CDT)
    body = page_head('hv1', [(w('Bất động sản', 'Real estate'), '')], w('Dự án căn hộ · Đà Nẵng', 'Apartment projects · Da Nang'),
                     w('Bất động sản', 'Real estate'),
                     w('Các dự án chị đang trực tiếp phân phối, chia theo chủ đầu tư. Mỗi dự án có trang riêng với thông tin, hình ảnh, VR 360° và bảng hàng.',
                       'The projects I distribute directly, grouped by developer. Each has its own page with details, photos, a VR 360° tour and the price list.')) + \
        f'<div class="wrap"><nav class="jump" aria-label="{w("Chủ đầu tư", "Developer")}">{jump}<a href="bang-hang.html">{w("Bảng hàng", "Price list")}</a></nav></div>' + groups + \
        f'''<section id="loai-hinh" style="background:var(--deep)"><div class="wrap">
  <div class="rv"><span class="eb">Khám phá theo loại hình</span><h2>Anh chị đang tìm<br><em>một nơi như thế nào?</em></h2>
  <p class="lead">Có người muốn ngắm bình minh từ ban công trên cao, có người tìm một căn nhà phố gần biển cho cả gia đình. Mỗi loại hình mở ra một cách sống riêng.</p></div>
  {TYPES}
</div></section>''' + contact()
    page('bat-dong-san.html', w('Bất động sản', 'Real estate'),
         'Dự án căn hộ Sun Group và Vinhomes tại Đà Nẵng: Sun Saphia Residence, Sun Symphony 5, FourS Tower, Cora Tower, Vinhomes Hải Vân Bay.',
         body, 'bat-dong-san', 'hv1')


# ================================================================= TRANG DỰ ÁN
def du_an():
    for k, d in enumerate(DUAN):
        nx, pv = DUAN[(k + 1) % len(DUAN)], DUAN[k - 1]
        cdt = next(c for c in CDT if d['id'] in c[3])
        facts = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in d['f'])
        tt = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in d['tt'])
        vr = f'<a class="btn ol" href="{d["vr"]}" target="_blank" rel="noopener">◎ Tham quan VR 360°</a>' if d['vr'] else ''
        imgs = ''.join(f'<img src="img/{i}.jpg" alt="{d["ten"]}" loading="lazy">' for i in d['img'])
        nd = f'<p>{ND_LYDO[d["id"]]}</p>' if d['id'] in ND_LYDO else ''
        body = f'''<section class="dh" style="background-image:url(img/{d["hero"]}.jpg)"><div class="wrap"><nav class="bc" aria-label="Đường dẫn"><a href="index.html">Trang chủ</a> &nbsp;/&nbsp; <a href="bat-dong-san.html">Bất động sản</a> &nbsp;/&nbsp; <a href="bat-dong-san.html#{cdt[0]}">{cdt[1]}</a> &nbsp;/&nbsp; <span>{d["ten"]}</span></nav><span class="eb">{d["eb"]}</span><h1>{d["ten"]}</h1></div></section>
<div class="wrap"><div class="dfacts">{facts}</div>
<div class="dov"><div><span class="eb">Tổng quan</span><h2>Về <em>{d["ten"]}</em></h2><p class="lead">{d["gt"]}</p>{nd}
<div class="dacts"><a class="btn" href="#lien-he" data-proj="{d["ten"]}">Nhận bảng giá</a><a class="btn ol" href="bang-hang.html?duan={d["id"]}">{w("Xem bảng hàng", "View price list")}</a>{vr}</div></div>
<div><span class="eb">Thông tin dự án</span><dl class="dtab">{tt}</dl></div></div>
<span class="eb">Thư viện hình ảnh</span><h2 data-en="Project &lt;em&gt;gallery&lt;/em&gt;">Hình ảnh <em>dự án</em></h2>
<div class="mz" style="columns:{2 if len(d["img"]) <= 4 else 3} 300px">{imgs}</div>
<div style="padding:clamp(64px,8vw,100px) 0"><span class="eb">Khám phá tiếp</span><div class="dnav">
<a href="{plink(pv["id"])}" style="background-image:url(img/{pv["hero"]}.jpg)"><small>← Dự án trước</small><b>{pv["ten"]}</b></a>
<a href="bat-dong-san.html" style="background-image:url(img/hv1.jpg)"><small>Quay lại</small><b>{w("Tất cả dự án", "All projects")}</b></a>
<a href="{plink(nx["id"])}" style="background-image:url(img/{nx["hero"]}.jpg)"><small>Dự án tiếp →</small><b>{nx["ten"]}</b></a></div></div></div>
{contact(d["ten"])}'''
        page(plink(d['id']), d['ten'], f'{d["ten"]} – {d["gt"]}', body, 'bat-dong-san', d['hero'])


# ================================================================= BĐS NGHỈ DƯỠNG
def nghi_duong():
    rows = ''.join(proj_row(BY[i], k % 2 == 1, ND_LYDO[i]) for k, i in enumerate(NGHI_DUONG))
    luu_y = [
        ('Thời hạn sở hữu', 'Ownership term',
         'Căn hộ du lịch và căn hộ thương mại dịch vụ thường có thời hạn sở hữu 50 năm, khác căn hộ ở lâu dài. Sun Saphia và Sun Symphony 5 đều là 50 năm.',
         'Condotels and serviced apartments usually come with a 50-year term, unlike long-term residential apartments. Sun Saphia and Sun Symphony 5 are both 50 years.'),
        ('Cách khai thác', 'How it is operated',
         'Hỏi rõ căn được tự cho thuê hay giao cho đơn vị vận hành, phí quản lý bao nhiêu và quy định của tòa nhà về khách lưu trú ngắn ngày.',
         'Ask whether you can rent the unit yourself or must use an operator, what the management fee is, and what the building rules say about short stays.'),
        ('Mùa du lịch', 'Tourist seasons',
         'Đà Nẵng đông khách vào mùa hè và dịp lễ hội pháo hoa DIFF. Nên tính doanh thu cho thuê theo cả mùa cao điểm lẫn mùa thấp điểm.',
         'Da Nang is busiest in summer and during the DIFF fireworks festival. Estimate rental income for both peak and low seasons.'),
        ('Dòng tiền thật', 'Real cash flow',
         'Lấy giá thuê trừ phí quản lý, phí vận hành, lãi vay và thời gian trống phòng. Chị không hứa lợi nhuận; chị lập bảng tính để anh chị tự kiểm tra từng giả định.',
         'Take rent minus management and operating fees, loan interest and vacancy. I do not promise returns; I build a spreadsheet so you can check every assumption.'),
    ]
    cards = ''.join(f'<div><h3>{w(a, b)}</h3><p>{w(c, d)}</p></div>' for a, b, c, d in luu_y)
    body = page_head('hv7', [(w('BĐS nghỉ dưỡng', 'Resort property'), '')], w('Nghỉ dưỡng · Đà Nẵng', 'Resort living · Da Nang'),
                     w('BĐS nghỉ dưỡng', 'Resort property'),
                     w('Một căn nhà bên biển để gia đình về nghỉ, và để căn hộ làm việc khi anh chị vắng nhà.',
                       'A home by the sea for family holidays, and a unit that earns while you are away.')) + f'''
<section><div class="wrap">
  <div class="center rv"><span class="eb">{w("Dự án nghỉ dưỡng", "Resort projects")}</span><h2>{w("Ba dự án chị chọn", "Three projects I recommend")}</h2>
  <p class="lead">{w("Bất động sản nghỉ dưỡng hợp với người cần ngôi nhà thứ hai gần biển, hoặc muốn cho khách du lịch thuê. Đây là ba dự án chị đang phân phối thuộc nhóm này.", "Resort property suits buyers who want a second home near the sea or plan to rent to tourists. These are the three projects I distribute in this group.")}</p></div>
  {rows}
</div></section>
<section id="luu-y" style="background:var(--deep)"><div class="wrap">
  <div class="center rv"><span class="eb">{w("Trước khi xuống tiền", "Before you commit")}</span><h2>{w("Bốn điều cần biết", "Four things to know")}</h2></div>
  <div class="tips rv">{cards}</div>
</div></section>
{cta(w("Bảng hàng", "Price list"), w("Xem căn nghỉ dưỡng đang mở bán", "See resort units now on sale"), w("Bảng hàng cập nhật theo từng dự án, kèm chính sách bán hàng đang áp dụng.", "Price lists are updated per project, with the current sales policy."), [(w("Xem bảng hàng", "View price list"), "bang-hang.html?duan=symphony-5"), (w("Nhận tư vấn riêng", "Get personal advice"), "#lien-he")])}
{contact("", "Nghỉ dưỡng")}'''
    page('bds-nghi-duong.html', w('BĐS nghỉ dưỡng', 'Resort property'),
         'Bất động sản nghỉ dưỡng Đà Nẵng: Sun Saphia Residence cách biển 300m, căn hộ du lịch Sun Symphony 5 ven sông Hàn, biệt thự Vinhomes Hải Vân Bay.',
         body, 'nghi-duong', 'hv7')


# ================================================================= BĐS CHO THUÊ
def cho_thue():
    thue = ['Căn hộ studio, 1–3 phòng ngủ, nhà phố, biệt thự tại Đà Nẵng.', 'Thuê dài hạn để ở, hoặc ngắn hạn theo tháng, theo mùa.',
            'Chị gửi căn phù hợp qua Zalo kèm ảnh thật, giá và điều kiện thuê.', 'Hẹn xem nhà, thương lượng và đọc hợp đồng cùng anh chị.']
    thue_en = ['Studios, 1–3 bedroom apartments, townhouses and villas in Da Nang.', 'Long-term leases, or short stays by the month or season.',
               'I send matching homes on Zalo with real photos, rent and terms.', 'I arrange viewings, negotiate and go through the lease with you.']
    gui = ['Định giá thuê theo khu vực, tầng, hướng và nội thất.', 'Chụp ảnh, viết thông tin và giới thiệu căn tới khách có nhu cầu.',
           'Dẫn khách xem nhà, kiểm tra thông tin người thuê.', 'Soạn hợp đồng, bàn giao căn, ghi nhận hiện trạng tài sản.']
    gui_en = ['Rent valuation by area, floor, facing and furnishing.', 'Photos, a written listing and introductions to suitable tenants.',
              'Viewings with tenants and checks on their details.', 'Lease drafting, handover and a record of the property condition.']
    qt = [('Nhận nhu cầu', 'Your brief', 'Khu vực, loại căn, ngân sách, thời gian thuê.', 'Area, unit type, budget and lease length.'),
          ('Gửi căn phù hợp', 'Matching homes', 'Danh sách căn kèm ảnh và điều kiện thuê.', 'A shortlist with photos and lease terms.'),
          ('Xem nhà', 'Viewings', 'Hẹn lịch xem thực tế, so sánh từng căn.', 'Scheduled viewings and side-by-side comparison.'),
          ('Ký hợp đồng', 'Signing', 'Rà soát điều khoản, bàn giao và ghi nhận hiện trạng.', 'Terms reviewed, handover and condition recorded.')]
    steps = ''.join(f'<div><h3>{w(a, b)}</h3><p>{w(c, d)}</p></div>' for a, b, c, d in qt)
    body = page_head('sy3', [(w('BĐS cho thuê', 'Rentals'), '')], w('Cho thuê · Đà Nẵng', 'Rentals · Da Nang'), w('BĐS cho thuê', 'Rentals'),
                     w('Tìm căn để thuê, hoặc giao căn của anh chị cho chị tìm khách thuê.', 'Find a place to rent, or let me find tenants for your property.')) + f'''
<section><div class="wrap">
  <div class="two">
    <div class="box rv" id="tim-thue"><span class="eb">{w("Dành cho người thuê", "For tenants")}</span><h2>{w("Tìm căn thuê", "Find a rental")}</h2>
      {ul(thue, thue_en)}<a class="btn" href="?muc=T%C3%ACm%20c%C4%83n%20thu%C3%AA#lien-he">{w("Gửi nhu cầu thuê", "Send your rental brief")}</a></div>
    <div class="box rv" id="ky-gui"><span class="eb">{w("Dành cho chủ nhà", "For owners")}</span><h2>{w("Ký gửi cho thuê", "List your property")}</h2>
      {ul(gui, gui_en)}<a class="btn" href="?muc=K%C3%BD%20g%E1%BB%ADi%20cho%20thu%C3%AA#lien-he">{w("Ký gửi căn hộ", "List your unit")}</a></div>
  </div>
  <p class="note rv">{w("Căn cho thuê thay đổi hằng ngày nên chị không đăng danh sách cố định trên web. Anh chị để lại nhu cầu, chị gửi riêng những căn còn trống qua Zalo.", "Rental availability changes daily, so I do not post a fixed list here. Leave your brief and I will send available homes on Zalo.")}</p>
</div></section>
<section id="quy-trinh" style="background:var(--deep)"><div class="wrap">
  <div class="center rv"><span class="eb">{w("Quy trình", "Process")}</span><h2>{w("Thuê nhà trong bốn bước", "Renting in four steps")}</h2></div>
  <div class="steps rv">{steps}</div>
</div></section>
<section><div class="wrap center rv"><span class="eb">{w("Sau khi nhận nhà", "After handover")}</span><h2>{w("Mua để cho thuê?", "Buying to rent out?")}</h2>
  <p class="lead">{w("Với khách mua căn hộ tại các dự án chị phân phối, chị hỗ trợ nhận nhà, hoàn thiện nội thất và kết nối khai thác cho thuê ngay khi bàn giao.", "For buyers in the projects I distribute, I help with handover, interior fit-out and finding tenants as soon as the unit is delivered.")}</p>
  <div class="acts" style="justify-content:center"><a class="btn ol" href="bds-nghi-duong.html">{w("Xem BĐS nghỉ dưỡng", "See resort property")}</a><a class="btn ol" href="tu-van-dau-tu.html">{w("Tư vấn đầu tư", "Investment advice")}</a></div>
</div></section>
{contact("Chưa chọn dự án", "Tìm căn thuê", w("Gửi nhu cầu thuê hoặc ký gửi", "Send a rental brief or listing"), w("Cho chị biết khu vực, loại căn, ngân sách và thời gian thuê. Chủ nhà ký gửi ghi rõ dự án, mã căn và giá mong muốn.", "Tell me the area, unit type, budget and lease length. Owners, please include the project, unit code and asking rent."))}'''
    page('bds-cho-thue.html', w('BĐS cho thuê', 'Rentals'),
         'Cho thuê căn hộ, nhà phố, biệt thự tại Đà Nẵng: tìm căn thuê dài hạn, ngắn hạn hoặc ký gửi căn để Hồng Gấm tìm khách thuê.',
         body, 'cho-thue', 'sy3')


# ================================================================= TƯ VẤN ĐẦU TƯ
def tu_van():
    tc = [('Thanh toán sớm', 'Early payment', 'Trả 50%, 70% hoặc 95% sớm để nhận chiết khấu cao nhất. Hợp với người có sẵn tiền và muốn giá vốn thấp.',
           'Pay 50%, 70% or 95% early for the largest discount. Suits buyers with cash on hand who want the lowest cost.'),
          ('Vay ngân hàng', 'Bank loan', 'Vay tới 70% giá trị căn, chủ đầu tư hỗ trợ lãi suất trong một thời gian. Cần tính kỹ khoản trả khi hết hỗ trợ.',
           'Borrow up to 70% with developer interest support for a period. Work out repayments after the support ends.'),
          ('Theo tiến độ', 'Staged payments', 'Thanh toán từng đợt theo tiến độ xây dựng, áp lực tài chính nhẹ hơn nhưng chiết khấu thấp hơn.',
           'Pay in instalments as construction progresses: lighter on cash flow, smaller discount.')]
    tcards = ''.join(f'<div><h3>{w(a, b)}</h3><p>{w(c, d)}</p></div>' for a, b, c, d in tc)
    pl = ['Văn bản của Sở Xây dựng xác nhận dự án đủ điều kiện bán nhà hình thành trong tương lai.', 'Bảo lãnh của ngân hàng cho nghĩa vụ bàn giao của chủ đầu tư.',
          'Loại sản phẩm và thời hạn sở hữu: căn hộ ở, căn hộ thương mại dịch vụ hay căn hộ du lịch.', 'Hợp đồng mua bán: tiến độ thanh toán, phạt chậm, tiêu chuẩn bàn giao.',
          'Giữ chỗ, đặt cọc theo quy trình của chủ đầu tư, có chứng từ rõ ràng; không chuyển tiền vào tài khoản cá nhân.']
    pl_en = ["The Department of Construction's confirmation that off-plan units are eligible for sale.", "A bank guarantee covering the developer's handover obligation.",
             'Product type and ownership term: residential, serviced apartment or condotel.', 'The sale contract: payment schedule, late-payment penalties, handover standard.',
             "Reservations and deposits through the developer's process with proper receipts; never pay into a personal account."]
    hd = [('Phiếu tính giá là gì?', 'What is a price sheet?',
           'Là bảng tính giá chi tiết của một căn theo phương án thanh toán anh chị chọn: giá niêm yết, các khoản chiết khấu, tiến độ từng đợt. Chị gửi phiếu tính giá cho từng căn anh chị quan tâm.',
           'A detailed calculation for one unit under the payment plan you choose: list price, discounts and each instalment. I send one for every unit you are interested in.'),
          ('Sổ hồng 50 năm khác sở hữu lâu dài thế nào?', 'How does 50-year ownership differ from long-term ownership?',
           'Căn hộ du lịch và căn hộ thương mại dịch vụ được cấp giấy chứng nhận có thời hạn (thường 50 năm), theo thời hạn sử dụng đất của dự án. Căn hộ ở thường gắn với đất ở lâu dài. Chị chỉ rõ loại sản phẩm của từng dự án khi tư vấn.',
           "Condotels and serviced apartments receive a certificate with a fixed term (usually 50 years) tied to the project's land-use term. Residential apartments are usually on long-term residential land. I point out each project's product type when advising."),
          ('Bảng hàng trên web có phải giá cuối cùng?', 'Are the website prices final?',
           'Không. Giá trên bảng hàng là giá tạm tính, cập nhật theo bảng hàng chủ đầu tư. Giá chính xác theo phiếu tính giá tại thời điểm giữ căn.',
           "No. Price-list figures are estimates updated from the developer's list. The exact price is on the price sheet at the time of reservation."),
          ('Tôi ở xa, có mua được không?', 'Can I buy from another city?',
           'Được. Chị gửi video, VR 360°, mặt bằng và phiếu tính giá; anh chị có thể xem nhà mẫu qua video call và ký giấy tờ theo quy trình của chủ đầu tư.',
           "Yes. I send videos, the VR 360° tour, floor plans and price sheets; you can view the show unit by video call and sign through the developer's process.")]
    faq = ''.join(f'<details class="rv"><summary>{w(a, b)}</summary><p>{w(c, d)}</p></details>' for a, b, c, d in hd)
    body = page_head('fo3', [(w('Tư vấn đầu tư', 'Investment advice'), '')], 'Tư vấn và giải pháp đầu tư', w('Tư vấn đầu tư', 'Investment advice'),
                     w('Chọn căn bằng con số: dòng tiền, pháp lý và chính sách bán hàng, đặt cạnh nhau trước khi anh chị quyết định.',
                       'Choose with numbers: cash flow, legal status and sales policy side by side before you decide.')) + f'''
<section id="dich-vu"><div class="wrap">
  <div class="center rv"><span class="eb">Dịch vụ</span><h2>{w("Chị làm gì cho anh chị", "How I help")}</h2>
  <p class="lead">Mỗi khách hàng có một bài toán riêng. Chị đi cùng anh chị từ lúc chọn căn tới khi nhận nhà và khai thác.</p></div>
  {SVC}
</div></section>
<section id="tai-chinh" style="background:var(--deep)"><div class="wrap">
  <div class="center rv"><span class="eb">Phương án tài chính</span><h2>{w("Ba cách thanh toán", "Three ways to pay")}</h2>
  <p class="lead">{w("Cùng một căn, mỗi cách thanh toán cho ra một giá vốn và một dòng tiền khác nhau. Chị lập phiếu tính giá cho cả ba để anh chị so sánh.", "The same unit gives a different cost and cash flow under each plan. I prepare price sheets for all three so you can compare.")}</p></div>
  <div class="tips three rv">{tcards}</div>
  <p class="center rv" style="margin-top:30px"><a class="btn ol" href="bang-hang.html">{w("Xem chính sách đang áp dụng", "See current sales policies")}</a></p>
</div></section>
<section id="phap-ly"><div class="wrap two">
  <div class="rv"><span class="eb">Pháp lý minh bạch</span><h2>{w("Năm giấy tờ cần xem", "Five documents to check")}</h2>
  <p class="lead">{w("Trước khi giữ chỗ, chị cùng anh chị đọc từng giấy tờ dưới đây. Dự án nào thiếu, chị nói rõ.", "Before any reservation, we go through each document below together. If a project lacks one, I will tell you.")}</p></div>
  <div class="rv">{ul(pl, pl_en)}</div>
</div></section>
<section style="background:var(--deep)"><div class="wrap">
  <div class="center rv"><span class="eb">{w("Quy trình", "Process")}</span><h2>Cách chị làm việc</h2></div>
  {STEPS}
</div></section>
<section id="hoi-dap"><div class="wrap narrow">
  <div class="center rv"><span class="eb">{w("Hỏi đáp", "FAQ")}</span><h2>{w("Câu hỏi thường gặp", "Common questions")}</h2></div>
  <div class="faq">{faq}</div>
</div></section>
{contact("", "Tư vấn đầu tư", w("Đặt lịch tư vấn", "Book a consultation"))}'''
    page('tu-van-dau-tu.html', w('Tư vấn đầu tư', 'Investment advice'),
         'Tư vấn đầu tư bất động sản Đà Nẵng: chọn căn đúng nhu cầu, so sánh phương án thanh toán, kiểm tra pháp lý dự án Sun Group, Vinhomes.',
         body, 'tu-van', 'fo3')


# ================================================================= TIN TỨC
def tin_tuc():
    body = page_head('ss7', [(w('Tin tức', 'News'), '')], w('Tin tức · Điểm tin BĐS', 'News · Property briefs'), w('Tin tức', 'News'),
                     w('Điểm tin ngắn từ tài liệu dự án, bài báo đáng đọc và các cột mốc của thị trường Đà Nẵng.',
                       'Short briefs from project documents, press coverage worth reading and milestones in the Da Nang market.')) + f'''
<section id="diem-tin"><div class="wrap">
  <div class="rv"><span class="eb">{w("Điểm tin dự án", "Project briefs")}</span><h2>{w("Chị tóm tắt cho anh chị", "Summaries from me")}</h2></div>
  <div class="news rv">{"".join(news_card(b) for b in BAI)}</div>
</div></section>
<section id="bao-chi" style="background:var(--deep)"><div class="wrap">
  <div class="rv"><span class="eb">{w("Báo chí", "Press")}</span><h2>{w("Báo chí viết về dự án", "In the press")}</h2>
  <p class="lead">Những tin đáng chú ý về hai dự án và thị trường ven biển Đà Nẵng, tổng hợp từ báo chí.</p></div>
  {PRESS}
</div></section>
<section><div class="wrap">
  <div class="center rv"><span class="eb">Hành trình</span><h2>{w("Cột mốc 2026", "2026 milestones")}</h2></div>
  {MOC}
</div></section>
{contact()}'''
    page('tin-tuc.html', w('Tin tức', 'News'), 'Tin tức, điểm tin bất động sản Đà Nẵng: FourS Tower, Sun Symphony 5, Sun Saphia Residence, Vinhomes Hải Vân Bay.',
         body, 'tin-tuc', 'ss7')
    for b in BAI:
        parts = ''
        for x in b['than']:
            if x[0] == 'ul':
                parts += ul(x[1], x[2], 'chk')
            else:
                parts += E(x[0], x[1], x[2])
        khac = ''.join(news_card(o) for o in BAI if o is not b)
        body = page_head(b['anh'], [(w('Tin tức', 'News'), 'tin-tuc.html')], f'{b["ngay"]} · <span>{w("Điểm tin", "Brief")}</span>', b['tieu'][0], b['tom'][0]) + f'''
<article class="bai"><div class="wrap narrow">{parts}
  <p class="src">{w("Nguồn: tài liệu bán hàng và chính sách của chủ đầu tư do Hồng Gấm tổng hợp. Thông tin mang tính tham khảo, có thể thay đổi theo chủ đầu tư.", "Source: developer sales documents and policies, summarised by Hong Gam. For reference only; subject to change by the developer.")}</p>
  <div class="acts"><a class="btn" href="#lien-he" data-proj="{b["duan"]}">{w("Nhận tư vấn", "Get advice")}</a><a class="btn ol" href="bang-hang.html">{w("Xem bảng hàng", "View price list")}</a></div>
</div></article>
<section style="background:var(--deep)"><div class="wrap"><div class="rv"><span class="eb">{w("Đọc thêm", "Read more")}</span></div><div class="news rv">{khac}</div></div></section>
{contact(b["duan"] if b["duan"] in DA_OPTS else "")}'''
        page(b['id'] + '.html', b['tieu'][0], b['tom'][0], body, 'tin-tuc', b['anh'])


# ================================================================= LIÊN HỆ / GIỚI THIỆU / BẢNG HÀNG
def lien_he():
    body = page_head('hv3', [(w('Liên hệ', 'Contact'), '')], w('Liên hệ', 'Contact'), w('Liên hệ Hồng Gấm', 'Contact Hong Gam'),
                     w('Gọi, nhắn Zalo hoặc để lại thông tin. Giờ trực 8h–21h hằng ngày; ngoài giờ chị phản hồi trước 9h sáng hôm sau.',
                       'Call, message on Zalo or leave your details. Available 8 am–9 pm daily; outside those hours I reply before 9 am the next day.')) + \
        contact('', '', w('Để lại thông tin', 'Leave your details')) + f'''
<section style="background:var(--deep)"><div class="wrap">
  <div class="tips three rv">
    <div><h3>{w("Xem nhà mẫu", "Show units")}</h3><p>{w("Chị đưa đón anh chị xem nhà mẫu và thực địa dự án tại Đà Nẵng. Đặt lịch trước một ngày.", "I can take you to show units and project sites in Da Nang. Please book a day ahead.")}</p></div>
    <div><h3>{w("Ở xa Đà Nẵng", "Outside Da Nang")}</h3><p>{w("Xem qua video call, VR 360°, mặt bằng và phiếu tính giá gửi qua Zalo.", "View by video call, VR 360°, floor plans and price sheets sent on Zalo.")}</p></div>
    <div><h3>{w("Bảo mật", "Privacy")}</h3><p>{w("Thông tin anh chị gửi chỉ dùng để tư vấn, không chia sẻ cho bên khác.", "Your details are used only to advise you and are never shared.")}</p></div>
  </div>
</div></section>'''
    page('lien-he.html', w('Liên hệ', 'Contact'), 'Liên hệ Hồng Gấm Luxury Living: hotline, Zalo 0935 082 086, đặt lịch xem nhà mẫu tại Đà Nẵng.', body, 'lien-he', 'hv3')


def gioi_thieu():
    body = page_head('hv6', [(w('Về chúng tôi', 'About us'), '')], 'Về chúng tôi · Hồng Gấm Luxury Living', 'Hồng Gấm Luxury Living', TAGLINE) + f'''
<section id="ve-toi"><div class="wrap about">
  <div class="ph rv"><img src="portrait.png" alt="Chân dung Hồng Gấm" loading="lazy"></div>
  <div class="rv">
    <span class="eb">{w("Câu chuyện", "Our story")}</span>
    <h2 class="nm">Hồng Gấm</h2>
    <p class="tg">{TAGLINE}</p>
    <p class="lead">Chị là chuyên viên tư vấn bất động sản tại Đà Nẵng, tập trung vào dòng sản phẩm ven biển của Sun Group và Vinhomes. Chị chọn làm ít dự án nhưng hiểu thật sâu từng dự án — từ mặt bằng, trục căn đến chính sách bán hàng — để mỗi lời khuyên đều có cơ sở.</p>
    <p>{w("Hồng Gấm Luxury Living ra đời từ một ý nghĩ đơn giản: chọn nơi ở là chọn cách sống. Vì vậy chị không bắt đầu bằng bảng giá, mà bằng câu hỏi anh chị muốn sống, nghỉ ngơi và để dành tài sản như thế nào.", "Hong Gam Luxury Living began with a simple idea: choosing a home is choosing a way of life. So I do not start with a price list, but with how you want to live, rest and build your assets.")}</p>
    <div class="vals" id="gia-tri">
      <div><b>Trung thực</b><span>Nói rõ cả ưu và nhược của từng căn.</span></div>
      <div><b>Tận tâm</b><span>Phản hồi nhanh, theo sát đến cùng.</span></div>
      <div><b>Am hiểu</b><span>Nắm chắc pháp lý và thị trường địa phương.</span></div>
      <div><b>Bảo mật</b><span>Thông tin khách hàng được giữ kín.</span></div>
    </div>
  </div>
</div></section>
<section class="quote"><div class="wrap rv">
  <blockquote>Một căn nhà tốt là căn nhà khiến anh chị yên tâm cả khi ở lẫn khi đầu tư.</blockquote>
  <cite>Hồng Gấm Luxury Living</cite>
</div></section>
<section id="hanh-trinh" style="background:var(--deep)"><div class="wrap">
  <div class="center rv"><span class="eb">Hành trình</span><h2>Cách chị làm việc</h2></div>
  {STEPS}
  {MOC}
</div></section>
{contact()}'''
    page('gioi-thieu.html', w('Về chúng tôi', 'About us'), 'Về Hồng Gấm Luxury Living – chuyên viên tư vấn căn hộ nghỉ dưỡng cao cấp Sun Group, Vinhomes tại Đà Nẵng.', body, 'lien-he', 'hv6')


def bang_hang():
    body = page_head('ss5', [(w('Bất động sản', 'Real estate'), 'bat-dong-san.html'), (w('Bảng hàng', 'Price list'), '')], 'Quỹ căn độc quyền',
                     w('Bảng hàng', 'Price list')) + '''
<section id="bang-hang"><div class="wrap">
  <div class="center rv"><span class="eb">Bảng hàng</span><h2>Căn đang <em>sẵn sàng bán</em></h2>
  <p class="lead">Danh sách lấy trực tiếp từ bảng hàng dự án, cập nhật ngày <b id="bh-ngay"></b>. Giá là giá tạm tính; con số chính xác theo phiếu tính giá của từng căn.</p></div>
  <div class="bh-tabs" id="bh-tabs" role="tablist"></div>
  <div class="bh-bar"><div class="bh-loai" id="bh-loai"></div><span class="bh-dem" id="bh-dem"></span></div>
  <div class="bh-wrap"><table class="bh"><thead id="bh-h"></thead><tbody id="bh-b"></tbody></table></div>
  <div class="bh-cs" id="bh-cs"></div>
  <p class="bh-note">Giá gồm VAT &amp; phí bảo trì, đơn vị tỷ đồng. "TT sớm 95%" là giá khi thanh toán sớm 95%, "Vay" là giá khi dùng gói vay hỗ trợ lãi suất. Bảng hàng thay đổi liên tục, anh chị nhắn chị để giữ căn và nhận phiếu tính giá.</p>
</div></section>
''' + contact()
    page('bang-hang.html', w('Bảng hàng', 'Price list'), 'Bảng hàng căn hộ đang sẵn sàng bán tại Đà Nẵng: FourS Tower, Sun Symphony 5, Cora Tower, Vinhomes Hải Vân Bay, Capital Square. Cập nhật hằng tuần.',
         body, 'bat-dong-san', 'ss5', banghang=True)


def loi_404():
    body = page_head('hv2', [], '404', w('Không tìm thấy trang', 'Page not found'),
                     w('Đường link có thể đã đổi. Anh chị xem các dự án hoặc quay lại trang chủ nhé.', 'The link may have changed. Try the projects page or go back home.')) + \
        f'<section><div class="wrap center"><div class="acts" style="justify-content:center"><a class="btn" href="index.html">{w("Về trang chủ", "Back to home")}</a><a class="btn ol" href="bat-dong-san.html">Xem dự án</a></div></div></section>'
    page('404.html', w('Không tìm thấy trang', 'Page not found'), 'Không tìm thấy trang.', body)
    PAGES.remove('404.html')


def main():
    trang_chu()
    bat_dong_san()
    du_an()
    nghi_duong()
    cho_thue()
    tu_van()
    tin_tuc()
    lien_he()
    gioi_thieu()
    bang_hang()
    loi_404()
    open(os.path.join(ROOT, 'i18n-trang.js'), 'w').write(
        '/* Bản tiếng Anh cho câu chữ các trang. File này do tools/dung_web.py sinh ra, đừng sửa tay. */\n'
        'window.HG_EN=' + json.dumps(EXTRA, ensure_ascii=False, indent=0) + ';\n')
    open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        ''.join(f'<url><loc>{DOMAIN}/{p}</loc></url>\n' for p in PAGES) + '</urlset>\n')
    open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n')
    print(len(PAGES) + 1, 'trang ·', len(EXTRA), 'câu song ngữ', '· email:', 'có' if EMAIL else 'CHƯA CÓ (ẩn dòng email)')


if __name__ == '__main__':
    main()
