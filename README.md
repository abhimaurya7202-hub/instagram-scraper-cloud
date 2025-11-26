# 🤖 Instagram Scraper Cloud

Fully automated cloud-based Instagram scraper using GitHub Actions and Bhindi API.

## ✨ Features

- ☁️ **100% Cloud-based** - No local setup required
- ⏰ **Automated scheduling** - Runs daily automatically
- 🔄 **Auto-commits results** - Data saved to repository
- 🆓 **Free to run** - Uses GitHub Actions free tier

## 🚀 Setup Instructions

### Step 1: Get Your Bhindi API Key

1. Go to [Bhindi Dashboard](https://bhindi.io)
2. Navigate to Settings → API Keys
3. Copy your API key

### Step 2: Add API Key to GitHub Secrets

1. Go to your repository **Settings**
2. Click **Secrets and variables** → **Actions**
3. Click **New repository secret**
4. Name: `BHINDI_API_KEY`
5. Value: Paste your Bhindi API key
6. Click **Add secret**

### Step 3: Customize Scraper (Optional)

Edit `scraper.py` to change what you want to scrape:

```python
# Scrape a profile
profile_data = scrape_instagram('profile', 'username_here')

# Scrape a hashtag
hashtag_data = scrape_instagram('hashtag', 'travel')

# Scrape a specific post
post_data = scrape_instagram('post_url', 'https://instagram.com/p/ABC123')
```

### Step 4: Run the Scraper

**Option A: Manual Run**
1. Go to **Actions** tab
2. Click **Instagram Scraper** workflow
3. Click **Run workflow**

**Option B: Automatic (Daily)**
- Runs automatically every day at 9:00 AM UTC (2:30 PM IST)
- Change schedule in `.github/workflows/scrape.yml`

## 📁 Output

Scraped data is saved in `scraped_data/` folder with timestamps:
- `profile_username_20231126_143000.json`
- `hashtag_travel_20231126_143000.json`

## 🔧 Customization

### Change Schedule

Edit `.github/workflows/scrape.yml`:

```yaml
schedule:
  - cron: '0 9 * * *'  # Daily at 9 AM UTC
  # - cron: '0 */6 * * *'  # Every 6 hours
  # - cron: '0 0 * * 1'  # Every Monday
```

### Scrape Multiple Targets

Add more scraping calls in `scraper.py`:

```python
targets = ['user1', 'user2', 'user3']
for target in targets:
    data = scrape_instagram('profile', target)
    save_results(data, f'profile_{target}')
```

## 📊 View Results

All scraped data is automatically committed to the `scraped_data/` folder. View it directly on GitHub!

## 🛠️ Troubleshooting

- **Workflow not running?** Check if `BHINDI_API_KEY` secret is set
- **No data scraped?** Verify API key is valid
- **Need help?** Open an issue or contact Bhindi support

---

Built with ❤️ using [Bhindi](https://bhindi.io)
