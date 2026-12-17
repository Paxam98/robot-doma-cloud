import time
from playwright.sync_api import sync_playwright

STREAMLIT_URLS = [
    "https://contractedoma.streamlit.app/",
]

def wake_up_apps():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36")
        page = context.new_page()
        for url in STREAMLIT_URLS:
            print(f"[*] Accesez: {url}")
            try:
                page.goto(url, wait_until="networkidle", timeout=60000)
                time.sleep(5)
                wake_button = page.locator("button:has-text('Yes, get this app back up')")
                if wake_button.count() > 0:
                    print(f"[!] Trezesc aplicatia: {url}")
                    wake_button.first.click()
                    time.sleep(25)
                    print(f"[+] Aplicatia {url} a fost trezita!")
                else:
                    print(f"[OK] Aplicatia {url} este deja activa.")
            except Exception as e:
                print(f"[EROARE] {url}: {e}")
        browser.close()

if __name__ == "__main__":
    wake_up_apps()
