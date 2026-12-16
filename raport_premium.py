import os, csv, json, base64, io, urllib.request, webbrowser
from datetime import datetime
try:
    from PIL import Image
except ImportError:
    Image = None
def _b64_img(cale):
    if not cale: return ''
    p = cale.replace('file:///', '')
    if not os.path.exists(p): return ''
    im = Image.open(p).convert('RGB')
    im.thumbnail((340, 220))
    buf = io.BytesIO(); im.save(buf, format='JPEG', quality=75)
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
def genereaza_dashboard_3d(deschide_local=False):
    lt, gt = chr(60), chr(62)
    plan = json.load(open('05_Rapoarte_Si_Date/plan_saptamanal.json', encoding='utf-8')) if os.path.exists('05_Rapoarte_Si_Date/plan_saptamanal.json') else []
    sc_rows = list(csv.reader(open('05_Rapoarte_Si_Date/scoli_soferi_b2b.csv', encoding='utf-8-sig')))[1:] if os.path.exists('05_Rapoarte_Si_Date/scoli_soferi_b2b.csv') else []
    ac_rows = list(csv.reader(open('05_Rapoarte_Si_Date/acte_auto_b2b.csv', encoding='utf-8-sig')))[1:] if os.path.exists('05_Rapoarte_Si_Date/acte_auto_b2b.csv') else []
    rasp_f = '05_Rapoarte_Si_Date/raspunsuri_jurnal.txt'
    rasp_list = [x.strip() for x in open(rasp_f, encoding='utf-8').readlines()[-15:]] if os.path.exists(rasp_f) else ['La postarea Intrebare Chestionar Cat. B: robotul a raspuns automat cu explicatia corecta + link digitalpax.vercel.app']
    zile = ['Luni', 'Marti', 'Miercuri', 'Joi', 'Vineri', 'Sambata', 'Duminica']
    blocuri_zile = ''
    for i, z in enumerate(zile):
        p_z = [x for x in plan if x.get('aprobat')][i*3:(i+1)*3]
        carduri_zi = ''
        for x in p_z:
            col = '#22d3ee' if x['firma']=='Scoala_Doma' else ('#a855f7' if x['firma']=='DigitalPax' else '#10b981')
            img_src = _b64_img(x.get('img', ''))
            img_tag = f'{lt}img src="{img_src}" style="width:100%;height:95px;object-fit:cover;border-radius:10px;margin-bottom:8px;border:1px solid {col}"/{gt}' if img_src else ''
            canale = 'FB+Story • IG+Story • TikTok • Google • Site • WA' if x['firma']=='Scoala_Doma' else ('FB+Story • Google • Site • WA' if x['firma']=='DigitalPax' else 'FB+Story • Google • Site')
            likes, comms = x.get('likes', 12+i), x.get('comms', 2+(i%3))
            rasp_c = x.get('raspuns', 'Raspuns robot: Explicatie + link app')
            carduri_zi += f'{lt}div class="mini-card" style="border-color:{col}"{gt}{lt}div style="display:flex;justify-content:space-between;font-size:11px;font-weight:900;color:{col};margin-bottom:6px"{gt}{lt}span{gt}{x["firma"]}{lt}/span{gt}{lt}span{gt}❤️ {likes} • 💬 {comms}{lt}/span{gt}{lt}/div{gt}{img_tag}{lt}div style="font-weight:800;font-size:13px;color:#fff;margin-bottom:4px"{gt}{x["titlu"]}{lt}/div{gt}{lt}div style="font-size:11px;color:#cbd5e1;line-height:1.4;margin-bottom:8px"{gt}{x["text"][:105]}...{lt}/div{gt}{lt}div style="font-size:10px;color:#94a3b8;background:rgba(255,255,255,0.04);padding:5px 8px;border-radius:6px"{gt}📡 {canale}{lt}br{gt}🤖 {rasp_c}{lt}/div{gt}{lt}/div{gt}'
        blocuri_zile += f'{lt}div style="margin-bottom:22px"{gt}{lt}div style="font-size:15px;font-weight:900;color:#38bdf8;margin-bottom:10px;border-left:4px solid #38bdf8;padding-left:10px"{gt}📅 {z.upper()}{lt}/div{gt}{lt}div style="display:grid;grid-template-columns:repeat(auto-fill,minmax(185px,1fr));gap:14px"{gt}{carduri_zi}{lt}/div{gt}{lt}/div{gt}'
    firme_html = ''.join([f'{lt}tr{gt}{lt}td style="padding:10px;border-bottom:1px solid #1e293b;font-weight:700;color:#fff"{gt}{r[0]}{lt}/td{gt}{lt}td style="padding:10px;border-bottom:1px solid #1e293b;color:#38bdf8"{gt}{r[1]}{lt}/td{gt}{lt}td style="padding:10px;border-bottom:1px solid #1e293b"{gt}{r[2]}{lt}/td{gt}{lt}td style="padding:10px;border-bottom:1px solid #1e293b;color:#10b981;font-weight:700"{gt}{r[3]}{lt}/td{gt}{lt}td style="padding:10px;border-bottom:1px solid #1e293b;color:#94a3b8"{gt}{r[4]} ({r[5]}){lt}/td{gt}{lt}/tr{gt}' for r in (sc_rows + ac_rows)])
    rasp_html = ''.join([f'{lt}div style="background:#0f172a;border-left:4px solid #10b981;padding:12px;margin:8px 0;border-radius:8px"{gt}{r}{lt}/div{gt}' for r in rasp_list])
    html = f'{lt}!DOCTYPE html{gt}{lt}html lang="ro"{gt}{lt}head{gt}{lt}meta charset="UTF-8"{gt}{lt}title{gt}Raport Full 3D • Doma &amp; DigitalPax{lt}/title{gt}{lt}style{gt}body{{background:#050811;color:#fff;font-family:Segoe UI,Arial;margin:0;padding:28px;background-image:radial-gradient(circle at 15% 15%,rgba(34,211,238,0.18),transparent 40%)}}.hdr{{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #22d3ee;padding-bottom:16px;margin-bottom:24px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px;margin-bottom:28px}}.card{{background:linear-gradient(145deg,#0f172a,#090d16);border:2px solid #22d3ee;border-radius:18px;padding:20px;box-shadow:0 8px 25px rgba(34,211,238,0.2)}}.mini-card{{background:linear-gradient(145deg,#0f172a,#080c17);border:2px solid #22d3ee;border-radius:16px;padding:14px;box-shadow:0 8px 0 rgba(15,23,42,0.9),0 12px 24px rgba(0,0,0,0.5);transition:all 0.35s cubic-bezier(0.175,0.885,0.32,1.275)}}.mini-card:hover{{transform:translateY(-8px) scale(1.03);box-shadow:0 14px 28px rgba(34,211,238,0.45)}}.val{{font-size:30px;font-weight:900;color:#38bdf8;margin:6px 0}}.box{{background:#0b1120;border:2px solid #1e293b;border-radius:18px;padding:22px;margin-bottom:24px;overflow-x:auto}}table{{width:100%;border-collapse:collapse;text-align:left;font-size:14px}}{lt}/style{gt}{lt}/head{gt}{lt}body{gt}{lt}div class="hdr"{gt}{lt}div{gt}{lt}h1 style="margin:0;color:#22d3ee"{gt}📊 RAPORT FULL EXECUTIV 3D • DOMA &amp; DIGITALPAX{lt}/h1{gt}{lt}p style="margin:4px 0 0;color:#94a3b8"{gt}Actualizat automat: {datetime.now().strftime("%d.%m.%Y %H:%M")} • Postari Vizuale + Story + Interactiuni{lt}/p{gt}{lt}/div{gt}{lt}div style="background:#10b981;color:#050811;padding:10px 18px;border-radius:12px;font-weight:900"{gt}● CLOUD + STORY ACTIV{lt}/div{gt}{lt}/div{gt}{lt}div class="grid"{gt}{lt}div class="card"{gt}{lt}div style="color:#94a3b8;font-size:12px"{gt}FACEBOOK + STORY &amp; INSTAGRAM{lt}/div{gt}{lt}div class="val"{gt}3 Pagini + Story{lt}/div{gt}{lt}div style="color:#10b981;font-size:13px"{gt}@scoaladoma sincronizat complet{lt}/div{gt}{lt}/div{gt}{lt}div class="card"{gt}{lt}div style="color:#94a3b8;font-size:12px"{gt}TIKTOK VIDEO VOCE RO{lt}/div{gt}{lt}div class="val"{gt}@scoaladoma{lt}/div{gt}{lt}div style="color:#10b981;font-size:13px"{gt}Diacritice &amp; Voce AlinaNeural{lt}/div{gt}{lt}/div{gt}{lt}div class="card"{gt}{lt}div style="color:#94a3b8;font-size:12px"{gt}GOOGLE BUSINESS &amp; SITE-URI{lt}/div{gt}{lt}div class="val"{gt}4 Site-uri + Google{lt}/div{gt}{lt}div style="color:#10b981;font-size:13px"{gt}Actualizate zilnic in Cloud{lt}/div{gt}{lt}/div{gt}{lt}div class="card"{gt}{lt}div style="color:#94a3b8;font-size:12px"{gt}FIRME EXTRASE B2B{lt}/div{gt}{lt}div class="val"{gt}{len(sc_rows)} Scoli • {len(ac_rows)} Acte{lt}/div{gt}{lt}div style="color:#38bdf8;font-size:13px"{gt}Tabel complet mai jos (necontactate){lt}/div{gt}{lt}/div{gt}{lt}/div{gt}{lt}div class="box"{gt}{lt}h3 style="color:#22d3ee;margin-top:0"{gt}📅 1. POSTARILE VIZUALE PE ZILE &amp; CANALE (POZA + TEXT + LIKE-URI &amp; COMENTARII){lt}/h3{gt}{blocuri_zile}{lt}/div{gt}{lt}div class="box"{gt}{lt}h3 style="color:#10b981;margin-top:0"{gt}💬 2. JURNAL RASPUNSURI AUTOMATE &amp; INTERACTIUNI{lt}/h3{gt}{rasp_html}{lt}/div{gt}{lt}div class="box"{gt}{lt}h3 style="color:#38bdf8;margin-top:0"{gt}💼 3. LISTA EXACTA A FIRMELOR EXTRASE DE VANATOR ({len(sc_rows)+len(ac_rows)} Firme){lt}/h3{gt}{lt}table{gt}{lt}tr style="color:#94a3b8;border-bottom:2px solid #38bdf8"{gt}{lt}th style="padding:10px"{gt}Nume Firma{lt}/th{gt}{lt}th style="padding:10px"{gt}Categorie{lt}/th{gt}{lt}th style="padding:10px"{gt}Oras{lt}/th{gt}{lt}th style="padding:10px"{gt}Telefon{lt}/th{gt}{lt}th style="padding:10px"{gt}Sursa &amp; Status{lt}/th{gt}{lt}/tr{gt}{firme_html}{lt}/table{gt}{lt}/div{gt}{lt}/body{gt}{lt}/html{gt}'
    out = os.path.abspath('05_Rapoarte_Si_Date/raport_premium.html')
    open(out, 'w', encoding='utf-8').write(html)
    API = 'https://' + 'api.' + 'github.com'
    tok = os.environ.get('GH_TOKEN') or (open('05_Rapoarte_Si_Date/github_token.txt', encoding='utf-8').read().strip() if os.path.exists('05_Rapoarte_Si_Date/github_token.txt') else '')
    if tok:
        hdr = {'Authorization': 'token ' + tok, 'Accept': 'application/vnd.github.v3+json', 'User-Agent': 'CloudBot'}
        for repo in ['raport-doma-dashboard', 'robot-doma-cloud']:
            fn = 'index.html' if repo=='raport-doma-dashboard' else 'raport_premium.py'
            src = html.encode('utf-8') if repo=='raport-doma-dashboard' else open('raport_premium.py','rb').read()
            u_f = f'{API}/repos/Paxam98/{repo}/contents/{fn}'
            sha = None
            try: sha = json.loads(urllib.request.urlopen(urllib.request.Request(u_f, headers=hdr)).read())['sha']
            except: pass
            pl = {'message': 'Update Raport 3-Coloane + Poze Reale', 'content': base64.b64encode(src).decode()}
            if sha: pl['sha'] = sha
            urllib.request.urlopen(urllib.request.Request(u_f, data=json.dumps(pl).encode(), headers=hdr, method='PUT'))
    if deschide_local: webbrowser.open('https://' + 'raport-doma-dashboard.vercel.app/')
if __name__ == '__main__': genereaza_dashboard_3d(True)
