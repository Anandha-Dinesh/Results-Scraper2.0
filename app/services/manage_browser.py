from playwright.async_api import async_playwright

async def launch_browser():
    playwright = await async_playwright().start()
    browser = await playwright.chromium.launch(headless=False)
    return playwright, browser

async def close_browser(playwright, browser):
    try:
        if browser:
            await browser.close()
        if playwright:
            await playwright.stop()
    except Exception as e:
        raise Exception(f"Failed to close browser instance: {str(e)}")