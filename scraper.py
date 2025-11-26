import os
import json
import requests
from datetime import datetime

# Bhindi API Configuration
BHINDI_API_KEY = os.environ.get('BHINDI_API_KEY')
BHINDI_API_URL = 'https://api.bhindi.io/v1/instagram-scraper'

def scrape_instagram(target_type, target_value):
    """
    Scrape Instagram content using Bhindi API
    target_type: 'profile', 'hashtag', 'post_url'
    target_value: username, hashtag, or post URL
    """
    headers = {
        'Authorization': f'Bearer {BHINDI_API_KEY}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        'type': target_type,
        'target': target_value,
        'resultsLimit': 10
    }
    
    response = requests.post(BHINDI_API_URL, headers=headers, json=payload)
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        return None

def save_results(data, filename):
    """Save scraped data to JSON file"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_dir = 'scraped_data'
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    filepath = f"{output_dir}/{filename}_{timestamp}.json"
    
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"✅ Data saved to {filepath}")
    return filepath

def main():
    # Example: Scrape a profile
    # Change these values to scrape different content
    
    # Option 1: Scrape profile
    profile_data = scrape_instagram('profile', 'instagram')
    if profile_data:
        save_results(profile_data, 'profile_instagram')
    
    # Option 2: Scrape hashtag (uncomment to use)
    # hashtag_data = scrape_instagram('hashtag', 'travel')
    # if hashtag_data:
    #     save_results(hashtag_data, 'hashtag_travel')
    
    # Option 3: Scrape specific post (uncomment to use)
    # post_data = scrape_instagram('post_url', 'https://instagram.com/p/ABC123')
    # if post_data:
    #     save_results(post_data, 'post_data')

if __name__ == '__main__':
    main()
