import asyncio
import sys
from playwright.async_api import async_playwright

# Set policy for Windows
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

async def debug_amazon(url):
    print(f"Debugging URL: {url}")
    async with async_playwright() as p:
        # Run HEADED to see what's happening
        print("Launching browser (headed)...")
        browser = await p.chromium.launch(headless=False, slow_mo=100)
        context = await browser.new_context(
            user_agent='Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36'
        )
        page = await context.new_page()
        
        print("Navigating to homepage...")
        try:
            await page.goto("https://www.amazon.in", timeout=60000, wait_until='domcontentloaded')
            print("Homepage loaded.")
            
            # Click on the first product styling
            print("Looking for product links...")
            
            # Wait for any product link, often in a-carousel or just general grid
            # This selector is very generic, but should find *something*
            link = None
            try:
                # Try specific carousel or grid item
                link = await page.wait_for_selector('div.a-section a[href*="/dp/"]', timeout=30000)
            except:
                print("Specific selector failed. Trying generic a[href*='/dp/']")
                link = await page.wait_for_selector('a[href*="/dp/"]', timeout=10000)

            if link:
                href = await link.get_attribute('href')
                print(f"Found product link: {href}")
                if not href.startswith('http'):
                    href = "https://www.amazon.in" + href
                
                print(f"Navigating to product: {href}")
                await page.goto(href, timeout=60000, wait_until='domcontentloaded')
                
                # Check for blocking
                title = await page.title()
                if "Robot Check" in title or "CAPTCHA" in title:
                    print("CAPTCHA detected on product page!")
                    return

                # Now check for reviews
                print("Waiting for div[data-hook='review']...")
                try:
                    await page.wait_for_selector('div[data-hook="review"]', timeout=10000)
                    print("SUCCESS: Review selector found!")
                    count = await page.locator('div[data-hook="review"]').count()
                    print(f"Found {count} reviews.")
                except:
                    print("Review selector NOT found on product page. Trying 'See all reviews' link...")
                    # Try to find 'See all reviews' link
                    # It usually has text "See all reviews" or "See more reviews"
                    
                    # Try specific data-hook first
                    review_link = await page.query_selector('a[data-hook="see-all-reviews-link-foot"]')
                    if not review_link:
                         # Try searching by text
                         review_link = await page.get_by_text("See all reviews").first
                    
                    if review_link:
                        print("Found 'See all reviews' link. Clicking...")
                        await review_link.click()
                        await page.wait_for_load_state('domcontentloaded')
                        print("Navigated to reviews page.")
                        
                        # Check blocking again
                        title = await page.title()
                        if "Robot Check" in title or "CAPTCHA" in title:
                            print("CAPTCHA detected on reviews page!")
                            return
                            
                        await page.wait_for_selector('div[data-hook="review"]', timeout=20000)
                        print("SUCCESS: Review selector found after click!")
                        count = await page.locator('div[data-hook="review"]').count()
                        print(f"Found {count} reviews.")
                    else:
                        print("Could not find 'See all reviews' link.")
            else:
                print("Could not find any product link on homepage.")
            
        except Exception as e:
            print(f"Error finding/navigating to product: {e} | {type(e)}")
            import traceback
            traceback.print_exc()
            
        await asyncio.sleep(10)
        await browser.close()

if __name__ == "__main__":
    url = "https://www.amazon.in" # Dummy
    asyncio.run(debug_amazon(url))
