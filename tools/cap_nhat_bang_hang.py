#!/usr/bin/env python3
"""Cập nhật bảng hàng cho web Hong Gam Realtor từ hệ thống link Drive.

Chạy:  python3 -I tools/cap_nhat_bang_hang.py
Kết quả: ghi đè file bang-hang.js (web tự đọc file này).

Nguồn duy nhất là các link trong NGUON bên dưới. Muốn đổi link bảng hàng
thì chỉ sửa id ở đây. Chỉ lấy căn "Sẵn sàng bán"; KHÔNG đưa lên web các cột
nội bộ (thưởng sales, giỏ bank, check admin, link PTG, tài khoản nhận cọc).
"""
import csv, datetime as dt, io, json, re, sys, urllib.request, os
import openpyxl

NGUON = [
    # Sun Saphia chưa ra hàng: bảng hàng là Google Sheet trong thư mục 1B_nALlskujGejl0yc6zyjTDZ9CvMXJvT
    dict(id='sun-saphia', ten='Sun Saphia Residence', kieu='docquyen', gsheet='1X_49JZjDEIiBFk4xlJzXF-qM-F3RoxBh8AqRMfiPEUA',
         file='', sheet='ĐỘC QUYỀN', csbh=[]),
    dict(id='fours-tower', ten='FourS Tower', kieu='docquyen', file='1jRkHvNAuHiHa0jp6VxhFDQjhE4T_0Eui',
         sheet='ĐỘC QUYỀN', csbh=['CSBH tòa F1 & F5', 'CSBH tòa F2']),
    dict(id='symphony-5', ten='Sun Symphony 5', kieu='docquyen', file='11ZrI9lCZ6S2aNXyHGqH21W8bQDpJhgCG',
         sheet='ĐỘC QUYỀN', csbh=['CSBH']),
    # Bản .xlsx của Cora bị khóa tải; dùng bản Google Sheet cùng thư mục bảng hàng.
    dict(id='cora-tower', ten='Cora Tower', kieu='docquyen', gsheet='1TxHM-VPHzrAljksjE8nVMIGkz5m8g0wA0x8-RH_U8zs',
         file='1E0bLuRD5LHTTviwPAPkmozf4ubT7rmOA', sheet='ĐỘC QUYỀN', csbh=[]),
    dict(id='hai-van-bay', ten='Vinhomes Hải Vân Bay', kieu='docquyen', file='1Z184VTnAYTt4UBQNU0Inpd8Mcytv0duB',
         sheet='QUỸ ĐỘC QUYỀN', csbh=[]),
    dict(id='capital-square', ten='Capital Square', kieu='stacking', file='1e0ln3xQ2aOCCuJAJRwn1Eq5tpoPGx3n9',
         sheets={'STACKING C7': 'C7 · Victory Place', 'STACKING S3': 'S3 · Broadway Place',
                 'STACKING S4': 'S4 · Hudson Place'}, csbh=[]),
]

UA = {'User-Agent': 'Mozilla/5.0'}


def tai(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120).read()


def tai_xlsx(fid):
    b = tai(f'https://drive.google.com/uc?export=download&id={fid}')
    if b[:2] != b'PK':
        raise RuntimeError('không tải được (file chưa mở quyền "Bất kỳ ai có đường liên kết")')
    return openpyxl.load_workbook(io.BytesIO(b), data_only=True)


def tai_gsheet(gid):
    t = tai(f'https://docs.google.com/spreadsheets/d/{gid}/gviz/tq?tqx=out:csv').decode('utf8')
    return list(csv.reader(io.StringIO(t)))


def so(v):
    """Chuyển giá/diện tích về số thực."""
    if v is None or v == '' or v == '-':
        return None
    if isinstance(v, dt.datetime):          # Excel hiểu nhầm 30.1 thành ngày 30/01
        return float(f'{v.day}.{v.month}')
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(',', '')
    if s.count('.') > 1:
        s = s.replace('.', '')
    try:
        return float(s)
    except ValueError:
        return None


def ty(v):
    """Giá về đơn vị tỷ đồng (bảng hàng ghi lẫn tỷ / triệu / đồng)."""
    x = so(v)
    if x is None or x <= 0:
        return None
    if x < 1000:
        return round(x, 3)
    if x < 1e6:
        return round(x / 1000, 3)
    return round(x / 1e9, 3)


def chuan(s):
    return re.sub(r'\s+', ' ', str(s or '')).strip().lower()


LOAI = {'stu': 'Studio', 'studio': 'Studio', '1br': '1PN', '1br+': '1PN+', '1pn': '1PN', '1pn+': '1PN+',
        '2br': '2PN', '2pn': '2PN', '3br': '3PN', '3pn': '3PN', '2 pn': '2PN', '3 pn': '3PN', '1 pn': '1PN',
        '2 pn+1': '2PN+1'}


def loai(s):
    s = str(s or '').strip()
    return LOAI.get(s.lower(), s)


def doc_docquyen(rows):
    """rows: list các hàng (list ô). Tìm hàng tiêu đề có 'Mã căn' rồi map cột."""
    hi = next(i for i, r in enumerate(rows) if any('mã căn' in chuan(c) for c in r))
    h = [chuan(c) for c in rows[hi]]

    def cot(*keys, bo=()):
        for j, c in enumerate(h):
            if any(k in c for k in keys) and not any(b in c for b in bo):
                return j
        return None
    C = dict(ma=cot('mã căn'), loai=cot('loại căn', 'loại hình căn') if cot('loại căn') is not None else None,
             dt=cot('dt thông thủy'), dtdat=cot('dt đất'), dtxd=cot('dtxd'), huong=cot('hướng'),
             view=cot('view'), gia=cot('tổng giá gồm vat', 'tổng giá bán đã bao gồm vat', 'giá gồm vat và kpbt'),
             tts=cot('tts 95%', 'tts'), vay=cot('giá vay', 'ttv 70%'), tt=cot('tình trạng'),
             quy=cot('loại quỹ'), khu=cot('khu'), tcbg=cot('tcbg'))
    if C['loai'] is None:
        C['loai'] = cot('loại')
    out, seen, khu = [], set(), ''
    for r in rows[hi + 1:]:
        r = list(r) + [None] * (len(h) - len(r))
        g = lambda k: r[C[k]] if C[k] is not None and C[k] < len(r) else None
        ma = str(g('ma') or '').strip()
        if not ma or ma in seen:
            continue
        seen.add(ma)
        if 'sẵn sàng' not in chuan(g('tt')):
            continue
        u = dict(ma=ma, loai=loai(g('loai')), huong=str(g('huong') or '').strip(), gia=ty(g('gia')),
                 tts=ty(g('tts')), vay=ty(g('vay')))
        if C['dtdat'] is not None:
            u['dtdat'], u['dtxd'] = so(g('dtdat')), so(g('dtxd'))
            u['khu'] = str(g('khu') or '').strip()
            u['tcbg'] = str(g('tcbg') or '').strip()
        else:
            u['dt'] = so(g('dt'))
        if C['view'] is not None and g('view') and not isinstance(g('view'), (int, float)):
            u['view'] = str(g('view')).strip()
        u = {k: v for k, v in u.items() if v not in (None, '')}
        out.append(u)
    return out


def doc_csbh(ws):
    """Lấy phần ưu đãi (trước 'TIẾN ĐỘ THANH TOÁN'), bỏ dòng nội bộ."""
    lines = []
    for r in ws.iter_rows(values_only=True):
        v = ' | '.join(str(x).strip() for x in r if x not in (None, ''))
        if not v:
            continue
        if 'TIẾN ĐỘ THANH TOÁN' in v.upper() or v.upper().startswith('B.') or v.upper().startswith('III.'):
            break
        if any(k in v.lower() for k in ['thưởng sales', 'đại lý', 'hạng thành viên', 'hạng hội viên', 'silver', 'đồng/bạc',
                                         'bạch kim', 'kim cương', 'đối tượng', 'nguyên tắc', 'điều kiện', 'lưu ý', '6.']):
            continue
        lines.append(re.sub(r'\s+', ' ', v))
    return lines[:16]


def mau(c):
    f = c.fill
    if not f or f.fill_type is None or f.fgColor.type != 'rgb':
        return None
    return f.fgColor.rgb


def doc_stacking(ws, toa):
    """Bảng stacking: ô có giá = căn trong quỹ; vàng = đang lock, đỏ = đã bán."""
    out, col_can, col_dt, col_loai, col_huong = [], {}, {}, {}, {}
    for row in ws.iter_rows():
        lab = chuan(row[1].value if len(row) > 1 else '')
        if lab == 'căn':
            col_can = {c.column: str(c.value).replace('.0', '').zfill(2) for c in row[2:] if c.value not in (None, '')}
            col_dt, col_loai, col_huong = {}, {}, {}
            continue
        if lab.startswith('dt thông thủy'):
            col_dt = {c.column: so(c.value) for c in row[2:] if c.value not in (None, '')}
            continue
        if lab.startswith('loại pn'):
            col_loai = {c.column: loai(c.value) for c in row[2:] if c.value not in (None, '')}
            continue
        if lab.startswith('hướng'):
            col_huong = {c.column: str(c.value).strip() for c in row[2:] if c.value not in (None, '')}
            continue
        tang = row[1].value if len(row) > 1 else None
        if tang in (None, '') or not col_can or not re.fullmatch(r'\d+(\.0)?[a-zA-Z]?', str(tang)):
            continue
        tang = str(tang).replace('.0', '')
        for c in row[2:]:
            if c.column not in col_can or c.value in (None, ''):
                continue
            g = ty(c.value)
            m = mau(c)
            if not g or g < 1 or (m and m[2:4] in ('FF', 'CC', 'C0') and m[4:] in ('0000',)):  # đỏ = đã bán
                continue
            if m == 'FFFFFF00':                                                       # vàng = lock
                continue
            u = dict(ma=f"{toa.split(' ')[0]}-{tang.zfill(2)}{col_can[c.column]}", toa=toa,
                     loai=col_loai.get(c.column, ''), dt=col_dt.get(c.column), huong=col_huong.get(c.column, ''), gia=g)
            out.append({k: v for k, v in u.items() if v not in (None, '')})
    return out


def main():
    kq = dict(capnhat=dt.datetime.now().strftime('%d/%m/%Y'), duan=[])
    for n in NGUON:
        d = dict(id=n['id'], ten=n['ten'], can=[], csbh={})
        try:
            if n['kieu'] == 'stacking':
                wb = tai_xlsx(n['file'])
                for s, toa in n['sheets'].items():
                    d['can'] += doc_stacking(wb[s], toa)
            else:
                wb = None
                try:
                    wb = tai_xlsx(n['file']) if n['file'] else None
                except Exception:
                    if not n.get('gsheet'):
                        raise
                if wb:
                    ws = next(w for w in wb.worksheets if w.title.strip() == n['sheet'])
                    d['can'] = doc_docquyen([list(r) for r in ws.iter_rows(values_only=True)])
                    for s in n['csbh']:
                        d['csbh'][s.replace('CSBH', '').strip() or 'Chung'] = doc_csbh(wb[s])
                else:
                    d['can'] = doc_docquyen(tai_gsheet(n['gsheet']))
            print(f"{n['ten']}: {len(d['can'])} căn sẵn sàng bán", file=sys.stderr)
        except Exception as e:
            print(f"!! {n['ten']}: {e}", file=sys.stderr)
            d['loi'] = str(e)
        kq['duan'].append(d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'bang-hang.js')
    with open(out, 'w', encoding='utf8') as f:
        f.write('/* Tự sinh bởi tools/cap_nhat_bang_hang.py – không sửa tay */\n')
        f.write('window.BANG_HANG=' + json.dumps(kq, ensure_ascii=False, indent=1) + ';\n')
    print('Đã ghi', os.path.normpath(out), file=sys.stderr)


if __name__ == '__main__':
    main()
