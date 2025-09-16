import asyncio
import sys
from playwright.sync_api import sync_playwright

# Fix for Windows
if sys.platform.startswith('win'):
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())


def test_sync_playwright():
    """Test synchronous Playwright"""
    try:
        with sync_playwright() as p:
            print("Launching browser...")
            browser = p.chromium.launch(headless=False)
            print("Browser launched successfully")

            page = browser.new_page()
            print("New page created")

            page.goto("https://example.com")
            print(f"Page title: {page.title()}")

            page.wait_for_timeout(3000)
            browser.close()
            print("Test completed successfully!")
            return True
    except Exception as e:
        print(f"Sync test failed: {e}")
        return False


async def test_async_playwright():
    """Test asynchronous Playwright"""
    try:
        from playwright.async_api import async_playwright

        async with async_playwright() as p:
            print("Launching async browser...")
            browser = await p.chromium.launch(headless=False)
            print("Async browser launched successfully")

            page = await browser.new_page()
            print("New async page created")

            await page.goto("https://example.com")
            title = await page.title()
            print(f"Async page title: {title}")

            await asyncio.sleep(3)
            await browser.close()
            print("Async test completed successfully!")
            return True
    except Exception as e:
        print(f"Async test failed: {e}")
        return False


if __name__ == "__main__":
    print("Testing Playwright installation...")
    print("=" * 50)

    print("\n1. Testing synchronous Playwright:")
    sync_result = test_sync_playwright()

    print(f"\n2. Testing asynchronous Playwright:")
    try:
        async_result = asyncio.run(test_async_playwright())
    except Exception as e:
        print(f"Async test failed with event loop error: {e}")
        async_result = False

    print("\n" + "=" * 50)
    print("Results:")
    print(f"  Synchronous Playwright: {'✓ WORKS' if sync_result else '✗ FAILED'}")
    print(f"  Asynchronous Playwright: {'✓ WORKS' if async_result else '✗ FAILED'}")

    if sync_result:
        print("\nRecommendation: Use synchronous Playwright in FastAPI with ThreadPoolExecutor")
    else:
        print("\nTroubleshooting needed - Playwright installation issue")





#
#
# async def run_playwright_task(url: str) -> str:
#     """
#     Async Playwright function - should now work with SelectorEventLoopPolicy
#     """
#     try:
#
#         print(f"Starting browser automation for: {url}")
#
#         async with async_playwright() as p:
#             # Launch browser
#             if sys.platform.startswith("win"):
#                 asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
#                 print("Test-browser - playwright Event loop set to:", type(asyncio.get_event_loop_policy()).__name__)
#             browser = await p.chromium.launch(headless=False)  # Set to True for production
#             context = await browser.new_context()
#             page = await context.new_page()
#
#             # Navigate to URL
#             await page.goto(url, timeout=30000)  # 30 second timeout
#
#             # Get page title
#             title = await page.title()
#             print(f"Successfully got page title: {title}")
#
#             # You can add more scraping logic here
#             # For example:
#             # content = await page.content()
#             # elements = await page.query_selector_all('some-selector')
#
#             # Wait a bit (optional)
#             await asyncio.sleep(3)  # 3 seconds
#
#             # Close browser
#             await browser.close()
#             print("Browser closed successfully")
#
#             return title
#
#     except Exception as e:
#         print(f"Playwright error: {str(e)}")
#         return f"Error: {str(e)}"
# @router.get("/test-browser")
# async def test_browser():
#     """Simple endpoint to test if Playwright is working"""
#     try:
#         if sys.platform.startswith("win"):
#             # Force Selector loop policy even inside running request
#             asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
#             print("Test-browser - Event loop set to:", type(asyncio.get_event_loop_policy()).__name__)
#         print(f"Test - Current event loop policy: {type(asyncio.get_event_loop_policy()).__name__}")
#
#         test_url = "https://example.com"
#         result = await run_playwright_task(test_url)
#
#         return JSONResponse(content={
#             "status": "success" if not result.startswith("Error:") else "failed",
#             "url": test_url,
#             "result": result,
#             "message": "Browser test completed",
#             "event_loop_policy": type(asyncio.get_event_loop_policy()).__name__
#         })
#     except Exception as e:
#         return JSONResponse(
#             status_code=500,
#             content={
#                 "status": "failed",
#                 "error": str(e),
#                 "message": "Browser test failed",
#                 "event_loop_policy": type(asyncio.get_event_loop_policy()).__name__
#             }
#         )
#
#
# @router.post("/processing1")
# async def excel_reader(
#         file: UploadFile = File(...),
#         category: str = Form(...)
# ):
#     print("Starting processing...")
#     print(f"Filename: {file.filename}")
#     print(f"Category: {category}")
#     print(f"Current event loop policy: {type(asyncio.get_event_loop_policy()).__name__}")
#
#     try:
#         # 1. Process the uploaded file
#         contents = await file.read()
#         print(f"File content type: {type(contents)}, Size: {len(contents)} bytes")
#
#         if not contents:
#             raise HTTPException(status_code=400, detail="Uploaded file is empty")
#
#         ext = extract_extension(file.filename)
#         if ext == 'Unknown':
#             raise HTTPException(status_code=400, detail="Unsupported file type. Please upload a CSV or Excel file.")
#
#         try:
#             df = await read_input_file(contents, category, ext)
#             print(f"File processed successfully. Shape: {df.shape}")
#             print("First few rows:")
#             print(df.head())
#         except ValueError as e:
#             raise HTTPException(status_code=400, detail=f"File processing error: {str(e)}")
#
#         # 2. Get URL for the category
#         url = settings.SITES.get(category)
#         print(f"URL for category '{category}': {url}")
#
#         # 3. Initialize response data
#         response_data = {
#             "filename": file.filename,
#             "category": category,
#             "rows": df.shape[0],
#             "columns": df.shape[1],
#             "url": url,
#             "page_title": "N/A",
#             "scraping_status": "not_attempted",
#             "processing_time": "N/A",
#             "event_loop_policy": type(asyncio.get_event_loop_policy()).__name__
#         }
#
#         # 4. Run browser automation if URL exists
#         if url:
#             print("Starting browser automation...")
#             import time
#             start_time = time.time()
#
#             try:
#                 page_title = await run_playwright_task(url)
#                 end_time = time.time()
#
#                 response_data["page_title"] = page_title
#                 response_data["scraping_status"] = "success" if not page_title.startswith("Error:") else "failed"
#                 response_data["processing_time"] = f"{end_time - start_time:.2f}s"
#
#                 print(f"Browser automation completed in {end_time - start_time:.2f}s")
#
#             except Exception as browser_error:
#                 print(f"Browser automation failed: {str(browser_error)}")
#                 response_data["page_title"] = f"Browser error: {str(browser_error)}"
#                 response_data["scraping_status"] = "failed"
#                 # Don't fail the entire request - continue with file processing results
#         else:
#             print(f"No URL configured for category: {category}")
#             response_data["scraping_status"] = "no_url_configured"
#
#         return JSONResponse(content=response_data)
#
#     except HTTPException:
#         # Re-raise HTTP exceptions (400, 404, etc.)
#         raise
#     except Exception as e:
#         print(f"Unexpected error in excel_reader: {str(e)}")
#         import traceback
#         traceback.print_exc()
#         raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")
#
#
# # Test endpoint to verify Playwright works
