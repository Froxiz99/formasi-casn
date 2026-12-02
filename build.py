"""Membangun docs/index.html dari hasil.json (hasil ambil-data.js)."""
import csv, datetime, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
EVENT = 'Seleksi CASN Nasional 2026'   # ganti jika ingin event lain
OUT = os.path.join(H, 'docs', 'index.html')
UNK = 'Tidak teridentifikasi'

# ---------- pemetaan unit kerja -> provinsi (perkiraan dari nama) ----------
N = lambda s: ' ' + re.sub(r'[^A-Z0-9]+', ' ', s.upper()).strip() + ' '
PN = {r[0]: r[1].strip().title().replace('Di ', 'DI ').replace('Dki', 'DKI') for r in csv.reader(open(f'{H}/data/provinces.csv'))}
PN['52'], PN['53'] = 'Nusa Tenggara Barat', 'Nusa Tenggara Timur'
PN['91'] = PN['94'] = None
for n in ['Papua','Papua Barat','Papua Selatan','Papua Tengah','Papua Pegunungan','Papua Barat Daya']: PN['P:'+n] = n
ent = {}
def add(name, prov):
    k = N(name)
    if len(k.strip()) >= 4 and k not in ent: ent[k] = prov
papua = {'Papua Selatan':'Merauke,Boven Digoel,Mappi,Asmat','Papua Tengah':'Nabire,Mimika,Paniai,Dogiyai,Deiyai,Intan Jaya,Puncak,Puncak Jaya',
 'Papua Pegunungan':'Jayawijaya,Lanny Jaya,Mamberamo Tengah,Nduga,Pegunungan Bintang,Tolikara,Yalimo,Yahukimo',
 'Papua':'Jayapura,Keerom,Sarmi,Mamberamo Raya,Waropen,Biak Numfor,Supiori,Kepulauan Yapen',
 'Papua Barat Daya':'Sorong,Raja Ampat,Maybrat,Sorong Selatan,Tambrauw','Papua Barat':'Fakfak,Kaimana,Teluk Bintuni,Teluk Wondama,Manokwari,Manokwari Selatan,Pegunungan Arfak'}
for p, lst in papua.items():
    for x in lst.split(','): add(x, p); add('Kota '+x, p); add('Kabupaten '+x, p)
for pn in PN.values():
    if pn: add(pn, pn)
AL = {'SUMUT':'Sumatera Utara','SUMBAR':'Sumatera Barat','SUMSEL':'Sumatera Selatan','KALBAR':'Kalimantan Barat','KALTENG':'Kalimantan Tengah','KALSEL':'Kalimantan Selatan','KALTIM':'Kalimantan Timur','KALTARA':'Kalimantan Utara','SULUT':'Sulawesi Utara','SULTENG':'Sulawesi Tengah','SULSEL':'Sulawesi Selatan','SULTRA':'Sulawesi Tenggara','SULBAR':'Sulawesi Barat','NTB':'Nusa Tenggara Barat','NTT':'Nusa Tenggara Timur','DIY':'DI Yogyakarta','YOGYAKARTA':'DI Yogyakarta','METRO JAYA':'DKI Jakarta','JAKARTA':'DKI Jakarta','DKI':'DKI Jakarta','BABEL':'Kepulauan Bangka Belitung','BANGKA BELITUNG':'Kepulauan Bangka Belitung','KEPRI':'Kepulauan Riau','JABAR':'Jawa Barat','JATENG':'Jawa Tengah','JATIM':'Jawa Timur','MALUT':'Maluku Utara'}
for k, v in AL.items(): ent[N(k)] = v
for r in csv.reader(open(f'{H}/data/regencies.csv')):
    pn = PN.get(r[1]); name = re.sub(r'^(KABUPATEN|KOTA)( ADM\.?)? ', '', r[2].strip())
    if pn: add(name, pn); add(r[2], pn)
# unit khusus (taman nasional, DAS, dll.) -- tambahkan baris baru di sini jika ada yang belum terpetakan
EXTRA = {'Batang Gadis':'Sumatera Utara','Teluk Cendrawasih':'Papua Barat','Bukit Barisan Selatan':'Lampung','Lorentz':'Papua Tengah','Betung Kerihun':'Kalimantan Barat','Gunung Leuser':'Sumatera Utara','Wasur':'Papua Selatan','Lore Lindu':'Sulawesi Tengah','Kayan Mentarang':'Kalimantan Utara','Way Kambas':'Lampung','Rawa Aopa':'Sulawesi Tenggara','Tanjung Puting':'Kalimantan Tengah','Aketajawe':'Maluku Utara','Berbak':'Jambi','Sebangau':'Kalimantan Tengah','Bukit Baka':'Kalimantan Barat','Togean':'Sulawesi Tengah','Manusela':'Maluku','Bunaken':'Sulawesi Utara','Bogani Nani':'Sulawesi Utara','Gunung Palung':'Kalimantan Barat','Taman Nasional Kutai':'Kalimantan Timur','Tesso Nilo':'Riau','Bantimurung':'Sulawesi Selatan','Bukit Tiga Puluh':'Riau','Gede Pangrango':'Jawa Barat','Siberut':'Sumatera Barat','Manupeu':'Nusa Tenggara Timur','Bukit Dua Belas':'Jambi','Komodo':'Nusa Tenggara Timur','Alas Purwo':'Jawa Timur','Meru Betiri':'Jawa Timur','Halimun':'Jawa Barat','Ciremai':'Jawa Barat','Bromo Tengger':'Jawa Timur','Kelimutu':'Nusa Tenggara Timur','Karimunjawa':'Jawa Tengah','Tambora':'Nusa Tenggara Barat','Rinjani':'Nusa Tenggara Barat','Merbabu':'Jawa Tengah','Baluran':'Jawa Timur','Gunung Merapi':'DI Yogyakarta','Ujung Kulon':'Banten','Ake Malamo':'Maluku Utara','Jeneberang':'Sulawesi Selatan','Daerah Aliran Sungai Barito':'Kalimantan Selatan','Ketahun':'Bengkulu','Tondano':'Sulawesi Utara','Memberamo':'Papua','Sei Jang Duriangkang':'Kepulauan Riau','Remu Ransiki':'Papua Barat','Kahayan':'Kalimantan Tengah','Banjarbaru':'Kalimantan Selatan','Kutai Kertanegara':'Kalimantan Timur','Sei Gelam':'Jambi','Sungailiat':'Kepulauan Bangka Belitung'}
for k, v in EXTRA.items(): ent[N(k)] = v
KEYS = sorted(ent, key=len, reverse=True)
def prov(lok):
    seg = [s.strip() for s in lok.split('|')]
    t = N(' | '.join(seg[1:] if len(seg) > 1 else seg))
    return next((ent[k] for k in KEYS if k in t), None) or UNK

# ---------- bangun data ----------
raw = json.load(open(f'{H}/hasil.json', encoding='utf-8'))['data']
d = [r for r in raw if r['nama_event'] == EVENT]
if len(d) < 100: sys.exit(f'Terlalu sedikit data untuk "{EVENT}" ({len(d)} baris), dibatalkan.')
dic = {k: {} for k in ['ev','ins','pg','fm','jab','gp','np','lok','t','jd']}
def ix(k, v):
    if v is None or v == '': return -1
    return dic[k].setdefault(v, len(dic[k]))
clean = lambda s: re.sub(r'\s*\n\s*', '\n', re.sub(r'<[^>]+>', '', s.replace('\r\n', '\n'))).strip()
pr = [prov(r['lokasi_formasi']) for r in d]
pvs = sorted(set(pr) - {UNK}) + [UNK]; pvi = {p: i for i, p in enumerate(pvs)}
reqs, rows = {}, []
for r, p in zip(d, pr):
    key = tuple((ix('t', clean(x['nama'])), x['mandatory']) for x in r['persyaratan'])
    reqs.setdefault(key, len(reqs))
    rows.append([ix('ev',r['nama_event']),ix('ins',r['instansi']),ix('pg',r['jenis_pengadaan']),ix('fm',r['jenis_formasi']),ix('jab',r['nama_jabatan']),ix('gp',r['group_pendidikan']),ix('np',r['nama_pendidikan']),ix('lok',r['lokasi_formasi']),r['jumlah'] or 0,r['usia_min'] or 0,r['usia_max'] or 99,1 if str(r['is_disabilitas'])=='1' else 0,reqs[key],pvi[p],r['penghasilan_min'] or 0,r['penghasilan_max'] or 0,ix('jd', clean(r['jobdesc']) if r['jobdesc'] else None)])
out = {k: list(v) for k, v in dic.items()}; out['pv'] = pvs; out['req'] = [[list(x) for x in k] for k in reqs]; out['rows'] = rows
# ---------- data pelamar resmi BKN per instansi (diisi manual di data/pelamar.csv) ----------
PEL = os.path.join(H, 'data', 'pelamar.csv')
pel, pelw = {}, ''
if os.path.exists(PEL):
    nm = lambda s: re.sub(r'\s+', ' ', s).strip().lower()
    byn = {nm(k): v for k, v in dic['ins'].items()}
    snap = {}
    for r in csv.DictReader(open(PEL, encoding='utf-8')):
        i = byn.get(nm(r['instansi']))
        if i is None: print('PERINGATAN: instansi di pelamar.csv tidak ada di data formasi:', r['instansi']); continue
        w = r['waktu'].strip()
        if i not in snap or w >= snap[i][0]: snap[i] = (w, int(r['pelamar']), int(r['submit']))
    pel = {i: [p, s] for i, (w, p, s) in snap.items()}
    pelw = max((w for w, _, _ in snap.values()), default='')
    print(f'Data pelamar: {len(pel)} instansi, per {pelw}')
out['pel'] = pel; out['pelw'] = pelw
js = json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
kuota = sum(r[8] for r in rows)

# ---------- bandingkan dengan versi sebelumnya ----------
M = re.compile(r'(<script id="d" type="application/json">)(.*?)(</script>)', re.S)
if os.path.exists(OUT):
    m = M.search(open(OUT, encoding='utf-8').read())
    if m:
        if m.group(2) == js and '--paksa' not in sys.argv: print('Tidak ada perubahan data.'); sys.exit(0)
        old = json.loads(m.group(2))['rows']
        print(f'Formasi: {len(old)} -> {len(rows)} | Kuota: {sum(r[8] for r in old)} -> {kuota}')
# ---------- catat riwayat ringkas (untuk melihat tren dari hari ke hari) ----------
RW = os.path.join(H, 'data', 'riwayat.csv')
os.makedirs(os.path.dirname(RW), exist_ok=True)
stamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).strftime('%Y-%m-%d %H:%M')
if not os.path.exists(RW): open(RW, 'w', encoding='utf-8').write('waktu_wib,formasi,kuota\n')
open(RW, 'a', encoding='utf-8').write(f'{stamp},{len(rows)},{kuota}\n')
BL = ['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember']
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7)))
tgl = f'{now.day} {BL[now.month-1]} {now.year}'
html = open(f'{H}/template.html', encoding='utf-8').read().replace('/*DATA*/', js).replace('/*TANGGAL*/', tgl)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(html)
print(f'Selesai: {len(rows)} formasi, kuota {kuota}, provinsi terpetakan {sum(p != UNK for p in pr)} baris. docs/index.html {len(html)//1024} KB')
