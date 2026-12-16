import os, csv, re, urllib.request, urllib.parse
def extrage_cloud():
    os.makedirs('05_Rapoarte_Si_Date', exist_ok=True)
    for tip, fn in [('scoala de soferi', 'scoli_soferi_b2b.csv'), ('birou acte auto', 'acte_auto_b2b.csv')]:
        cale = os.path.join('05_Rapoarte_Si_Date', fn)
        ex = open(cale, encoding='utf-8').read() if os.path.exists(cale) else ''
        nou = not os.path.exists(cale)
        with open(cale, 'a', newline='', encoding='utf-8-sig') as f:
            w = csv.writer(f)
            if nou: w.writerow(['Nume Firma', 'Categorie', 'Oras', 'Telefon', 'Sursa', 'Status'])
            for oras in ['Sibiu', 'Pitesti', 'Craiova', 'Brasov']:
                try:
                    q = urllib.parse.quote(f'{tip} {oras} telefon 07')
                    req = urllib.request.Request('https://'+'html.duckduckgo.'+'com/html/?q='+q, headers={'User-Agent':'Mozilla/5.0'})
                    html = urllib.request.urlopen(req, timeout=10).read().decode('utf-8','ignore')
                    for titlu, snip in re.findall(r'result__a[^>]*>(.*?)</a>.*?result__snippet[^>]*>(.*?)</a>', html, re.S)[:5]:
                        nume = re.sub(r'<[^>]+>', '', titlu).split('|')[0].split('-')[0].strip()[:45]
                        tels = re.findall(r'07\d{2}[\s.-]?\d{3}[\s.-]?\d{3}', re.sub(r'<[^>]+>', '', snip))
                        if tels and tels[0] not in ex and len(nume) > 4:
                            w.writerow([nume, tip, oras, tels[0], 'Cloud Web', 'Doar extras (necontactat)'])
                            ex += tels[0] + '\n'
                except: pass
if __name__ == '__main__': extrage_cloud()
