import asyncio
import logging
from scraper import scrape_amazon, scrape_flipkart

# Configure logging
logging.basicConfig(level=logging.INFO)
import sys
from playwright.async_api import async_playwright

async def test_scraper():
    print("Testing Playwright Scraper...")
    try:
        # Test 1: Mock/Demo URL (should be instant)
        print("\nTest 1: Demo URL")
        
        url = "https://www.amazon.in/dp/B09G9F5T3Z"
        print(f"Attempting to scrape: {url}")
        
        async with async_playwright() as p:
            print("Playwright started")
            start_time = asyncio.get_event_loop().time()
            browser = await p.chromium.launch(headless=True)
            print("Browser launched")
            context = await browser.new_context()
            print("Context created")
            page = await context.new_page()
            print("Page created")
            await page.goto(url, timeout=30000)
            print("Page navigated")
            title = await page.title()
            print(f"Title: {title}")
            await browser.close()
            print("Browser closed")
            
    except Exception as e:
        print(f"❌ Error during scraping: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if sys.platform == 'win32':
        # Check what the default is
        print(f"Default Policy: {type(asyncio.get_event_loop_policy())}")
        # Force Proactor
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
        print("Forced WindowsProactorEventLoopPolicy")
        
    asyncio.run(test_scraper())
