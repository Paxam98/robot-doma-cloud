import os, json, random
from update_site_zilnic import actualizeaza_site
recl = json.load(open('05_Rapoarte_Si_Date/reclame_gata.json', encoding='utf-8'))
for firma in ['Scoala_Doma', 'DigitalPax', 'Acte_Auto_Doma']:
    r = random.choice([x for x in recl if x['firma'] == firma])
    actualizeaza_site(firma, r['titlu'], r['text'])
print('=== CLOUD OK ===')
