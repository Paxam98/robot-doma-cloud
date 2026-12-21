import os,re,json,urllib.request,urllib.parse,ssl
from datetime import datetime
from update_site_zilnic import actualizeaza_site
from raport_premium import genereaza_dashboard_3d
try:
 import keep_alive_streamlit
 keep_alive_streamlit.wake() if hasattr(keep_alive_streamlit,"wake") else keep_alive_streamlit.wake_up_apps()
except Exception as e: print("Keep-alive:",e)
RAW="https://raw.githubusercontent.com/Paxam98/robot-doma-cloud/main"
WH=os.environ.get("MAKE_WEBHOOK") or (open("make_webhook.txt",encoding="utf-8").read().strip() if os.path.exists("make_webhook.txt") else "")
plan=json.load(open("05_Rapoarte_Si_Date/plan_saptamanal.json",encoding="utf-8")) if os.path.exists("05_Rapoarte_Si_Date/plan_saptamanal.json") else []
inv=json.load(open("05_Rapoarte_Si_Date/poze_reale_index.json",encoding="utf-8")) if os.path.exists("05_Rapoarte_Si_Date/poze_reale_index.json") else {}
aprobate=[x for x in plan if x.get("aprobat")]
def curata(t):
 for w in ["lei","ron","euro","eur","€"]: t=re.sub(r"\\b\\d+\\s*"+w+r"\\b","",t,flags=re.I)
 t=re.sub(r"\\b07\\d{2}[\\s.-]?\\d{3}[\\s.-]?\\d{3}\\b","",t)
 return re.sub(r"\\s{2,}"," ",t).strip()
CANALE={"Scoala_Doma":{"site":"https://scoala-doma.vercel.app","wa":"40746334291","ig":True,"tiktok":True,"gb":True,"wa_on":True},"DigitalPax":{"site":"https://digitalpax-software.vercel.app","wa":"40749478542","ig":False,"tiktok":False,"gb":True,"wa_on":True},"Acte_Auto_Doma":{"site":"https://acte-auto-doma.vercel.app","wa":"","ig":False,"tiktok":False,"gb":True,"wa_on":False}}
if aprobate:
 idx=datetime.now().timetuple().tm_yday
 rap=[]
 for f in ["Scoala_Doma","DigitalPax","Acte_Auto_Doma"]:
  lf=[x for x in aprobate if x["firma"]==f]
  if not lf: continue
  it=lf[idx%len(lf)]
  tit=it.get("title") or it.get("titlu") or ""
  txt=curata(it.get("text",""))
  pz=inv.get(f,[])
  img=f"{RAW}/{f}/poze_reale/{urllib.parse.quote(pz[idx%len(pz)])}" if pz else ""
  actualizeaza_site(f,tit,txt)
  c=CANALE[f]
  pay={"firma":f,"titlu":tit,"text":txt,"img_url":img,"site_url":c["site"],"wa_nr":c["wa"],"are_ig":c["ig"],"are_tiktok":c["tiktok"],"are_gb":c["gb"],"are_wa":c["wa_on"]}
  try:
   urllib.request.urlopen(urllib.request.Request(WH,data=json.dumps(pay).encode("utf-8"),headers={"Content-Type":"application/json","User-Agent":"DomaCloud"}),timeout=20,context=ssl._create_unverified_context())
   print("[MAKE OK]",f,img)
  except Exception as e: print("[MAKE ERR]",f,e)
  rap.append(f"- {f}: {tit}")
 genereaza_dashboard_3d(False)
 urllib.request.urlopen(urllib.request.Request("https://ntfy.sh/raport_doma_pax_2026",data="\\n".join(rap).encode("utf-8"),headers={"Title":f"Raport Zilnic Cloud ({datetime.now().strftime("%d.%m.%Y")})","Click":"https://raport-doma-dashboard.vercel.app","Tags":"bar_chart,white_check_mark"}),context=ssl._create_unverified_context())
 print("=== GATA CLOUD + MAKE + NOTIFICARE! ===")
if datetime.now().weekday() in [2,6]:
 urllib.request.urlopen(urllib.request.Request("https://ntfy.sh",data="Revizuieste pozele si textele pentru urmatoarele zile in Dashboard!".encode("utf-8"),headers={"Title":"Aprobare Plan Postari (Miercuri/Duminica)","Click":"https://vercel.app","Tags":"eyes,calendar"}))
