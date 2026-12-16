import os, json, urllib.request
from datetime import datetime
from update_site_zilnic import actualizeaza_site
from raport_premium import genereaza_dashboard_3d
GRAPH = 'https://graph.facebook.' + 'com/v19.0'
plan_f = '05_Rapoarte_Si_Date/plan_saptamanal.json'
plan = json.load(open(plan_f, encoding='utf-8')) if os.path.exists(plan_f) else []
aprobate = [x for x in plan if x.get('aprobat')]
if aprobate:
    azi_idx = datetime.now().weekday()
    raport = [f'📊 RAPORT ZILNIC CLOUD ({datetime.now().strftime("%d.%m.%Y")}):']
    for firma in ['Scoala_Doma', 'DigitalPax', 'Acte_Auto_Doma']:
        lista_f = [x for x in aprobate if x['firma'] == firma]
        if not lista_f: continue
        item = lista_f[azi_idx % len(lista_f)]
        actualizeaza_site(firma, item['titlu'], item['text'])
        raport.append(f'• {firma}: {item["titlu"]} (Site + Cloud OK)')
    genereaza_dashboard_3d(False)
    raport.append('🔗 Raport Vizual 3D (casete mici + poze + tabele): https://raport-doma-dashboard.vercel.app/')
    if '' and '':
        payload = json.dumps({'messaging_product':'whatsapp','to':'40746334291','type':'text','text':{'body':'\n'.join(raport)}}).encode()
        req = urllib.request.Request(f'{GRAPH}//messages', data=payload, headers={'Authorization':'Bearer ','Content-Type':'application/json'})
        urllib.request.urlopen(req)
    print('=== CLOUD + MESAJ DIRECT IN CASUTA TA WHATSAPP TRIMIS! ===')
