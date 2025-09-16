from playwright.sync_api import sync_playwright
from concurrent.futures import ThreadPoolExecutor

thread_pool = ThreadPoolExecutor(max_workers=3)



def scraper(url: str) -> str:
    """Backup sync version if async still doesn't work"""
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            page = browser.new_page()
            page.goto(url=url, timeout=30000, wait_until="load")
            title = page.title()
            page.wait_for_timeout(10000)
            browser.close()
            return title
    except Exception as e:
        return f"Sync Error: {str(e)}"
