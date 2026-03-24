import scraper
import sys

def test_scraper_mock():
    print("Testing mock data...")
    data = scraper.get_mock_data()
    if data and 'reviews' in data and len(data['reviews']) > 0:
        print("✅ Mock data works")
    else:
        print("❌ Mock data failed")
        sys.exit(1)

def test_scraper_amazon():
    print("Testing Amazon scraper (might fail if blocked or network issues)...")
    # Use a real URL or skip if we want to avoid network
    # For now just test the function exists and returns something or None without crashing
    try:
        url = "https://www.amazon.com/dp/B08HMWZBXC" # Some random product
        data = scraper.scrape_amazon(url)
        if data is None:
            print("⚠️ Amazon scraper returned None (likely blocked or 404), but didn't crash.")
        else:
            print(f"✅ Amazon scraper returned data: {data.get('product_title')}")
    except Exception as e:
        print(f"❌ Amazon scraper crashed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_scraper_mock()
    test_scraper_amazon()
