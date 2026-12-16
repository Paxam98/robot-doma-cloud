import os, json
from datetime import datetime
from update_site_zilnic import actualizeaza_site
plan_f = '05_Rapoarte_Si_Date/plan_saptamanal.json'
plan = json.load(open(plan_f, encoding='utf-8')) if os.path.exists(plan_f) else []
aprobate = [x for x in plan if x.get('aprobat')]
if not aprobate:
    print('=== STOP SIGURANTA: Nicio postare aprobata pentru aceasta saptamana! ===')
else:
    azi_idx = datetime.now().weekday()
    raport = [f'=== RAPORT ZILNIC CLOUD ({datetime.now().strftime("%Y-%m-%d")}) ===']
    for firma in ['Scoala_Doma', 'DigitalPax', 'Acte_Auto_Doma']:
        lista_f = [x for x in aprobate if x['firma'] == firma]
        if not lista_f: continue
        item = lista_f[azi_idx % len(lista_f)]
        actualizeaza_site(firma, item['titlu'], item['text'])
        raport.append(f'• {firma}: Postat [{item["titlu"]}] -> Website Vercel actualizat!')
    print('\n'.join(raport))
