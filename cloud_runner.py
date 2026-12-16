import os, json, random, urllib.request, urllib.parse
from update_site_zilnic import actualizeaza_site
def post_fb(tok, msg):
    if not tok: return
    try:
        data = urllib.parse.urlencode({'message': msg, 'access_token': tok}).encode()
        urllib.request.urlopen('https://' + 'https://facebook.com', data=data)
        print('Postat FB cu succes!')
    except Exception as e: print('Eroare FB:', e)
recl = json.load(open('05_Rapoarte_Si_Date/reclame_gata.json', encoding='utf-8'))
toks = {'Scoala_Doma': os.environ.get('FB_SCOALA',''), 'DigitalPax': os.environ.get('FB_DP',''), 'Acte_Auto_Doma': os.environ.get('FB_ACTE','')}
for firma in ['Scoala_Doma', 'DigitalPax', 'Acte_Auto_Doma']:
    r = random.choice([x for x in recl if x['firma'] == firma])
    actualizeaza_site(firma, r['titlu'], r['text'])
    post_fb(toks[firma], f"{r['titlu']}\n\n{r['text']}")
print('=== CLOUD FB & SITE OK ===')
