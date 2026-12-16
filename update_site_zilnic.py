import os, json, base64, urllib.request
API = 'https://' + 'api.' + 'github.com'
def actualizeaza_site(firma, titlu, text):
    if not os.path.exists('github_token.txt'): return
    tok = open('github_token.txt', encoding='utf-8').read().strip()
    mapa = {'Scoala_Doma': ('scoala-doma', 'Website_Scoala_Doma'), 'DigitalPax': ('digitalpax', 'Website_DigitalPax'), 'Acte_Auto_Doma': ('acte-auto-doma', 'Website_Acte_Auto')}
    if firma not in mapa: return
    repo, folder = mapa[firma]
    hdr = {'Authorization': 'token ' + tok, 'Accept': 'application/vnd.github.v3+json', 'User-Agent': 'DeployBot'}
    user = json.loads(urllib.request.urlopen(urllib.request.Request(API + '/user', headers=hdr)).read())['login']
    open(os.path.join(folder, 'noutati.json'), 'w', encoding='utf-8').write(json.dumps({'titlu': titlu, 'text': text}, ensure_ascii=False))
    for fn in ['index.html', 'noutati.json']:
        url = f'{API}/repos/{user}/{repo}/contents/{fn}'
        sha = None
        try: sha = json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=hdr)).read()).get('sha')
        except: pass
        b64 = base64.b64encode(open(os.path.join(folder, fn), 'rb').read()).decode()
        payload = {'message': 'Update zilnic automat', 'content': b64}
        if sha: payload['sha'] = sha
        urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(payload).encode(), headers=hdr, method='PUT'))
    print('=== SITE ACTUALIZAT LIVE PE GITHUB/VERCEL:', repo, '===')
