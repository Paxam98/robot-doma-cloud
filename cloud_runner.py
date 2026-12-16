import os, json, urllib.request, ssl
from datetime import datetime
from update_site_zilnic import actualizeaza_site
from raport_premium import genereaza_dashboard_3d
from vanator_cloud import extrage_cloud
extrage_cloud()
plan_f = '05_Rapoarte_Si_Date/plan_saptamanal.json'
plan = json.load(open(plan_f, encoding='utf-8')) if os.path.exists(plan_f) else []
aprobate = [x for x in plan if x.get('aprobat')]
wh = 'https://hook.eu1.make.com/ved8swt62h44vc79wo50q4uea1kni4bz'
if aprobate:
    azi_idx = datetime.now().weekday()
    raport = []
    for firma in ['Scoala_Doma', 'DigitalPax', 'Acte_Auto_Doma']:
        lista_f = [x for x in aprobate if x['firma'] == firma]
        if not lista_f: continue
        item = lista_f[azi_idx % len(lista_f)]
        title = item['title'] if 'title' in item else item['titlu']
        actualizeaza_site(firma, title, item['text'])
        if wh:
            try: urllib.request.urlopen(urllib.request.Request(wh, data=json.dumps({'firma':firma,'titlu':title,'text':item['text']}).encode(), headers={'Content-Type':'application/json'}))
            except: pass
        raport.append(f'- {firma}: {title}')
    genereaza_dashboard_3d(False)
    req = urllib.request.Request('https://'+'ntfy.sh/raport_doma_pax_2026', data='\n'.join(raport).encode('utf-8'), headers={'Title': f'Raport Zilnic Cloud ({datetime.now().strftime("%d.%m.%Y")})', 'Click': 'https://'+'raport-doma-dashboard.vercel.app/', 'Tags': 'bar_chart,white_check_mark'})
    urllib.request.urlopen(req, context=ssl._create_unverified_context())
    print('=== CLOUD COMPLET: Site-uri + Vanator B2B + Raport 3D + Notificare OK! ===')
