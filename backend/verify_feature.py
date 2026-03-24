from fastapi.testclient import TestClient
from server import app
import scraper

client = TestClient(app)

def test_scraper_mock_data():
    print("\nTesting Scraper Mock Data...")
    data = scraper.get_mock_data()
    assert data is not None
    assert 'reviews' in data
    assert len(data['reviews']) > 0
    print("✅ Scraper Mock Data OK")

def test_api_analyze_url_demo():
    print("\nTesting API /api/analyze/url with Demo URL...")
    response = client.post("/api/analyze/url", json={"url": "http://demo-url.com"})
    assert response.status_code == 200
    data = response.json()
    assert data['product_title'] is not None
    assert data['total_reviews'] > 0
    assert 'real_adjusted_rating' in data
    print(f"✅ API Response OK. Adjusted Rating: {data['real_adjusted_rating']}")

if __name__ == "__main__":
    test_scraper_mock_data()
    test_api_analyze_url_demo()
