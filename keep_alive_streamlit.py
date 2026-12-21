import time
from playwright.sync_api import sync_playwright
URLS=["https://contractedoma.streamlit.app/","https://digitalpax.streamlit.app/"]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True)
 pg=b.new_page()
 for u in URLS:
  print("Accesez:",u)
  pg.goto(u,wait_until="networkidle",timeout=60000)
  time.sleep(5)
  btn=pg.locator("button:has-text('Yes, get this app back up')")
  if btn.count()>0:
   btn.first.click(); time.sleep(25); print("Trezit:",u)
  else:
   print("Activ deja:",u)
 b.close()
