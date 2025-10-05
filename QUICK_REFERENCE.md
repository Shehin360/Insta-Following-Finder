# Quick Reference Guide

## Run Instructions (macOS)

### 1. Verify Python Installation
```bash
python3 --version
# Should show Python 3.10 or higher
```

### 2. Make Script Executable (Optional)
```bash
cd /Users/shehin/Work_Zone/Instagram-follower-finder
chmod +x ig_not_following_back.py
```

### 3. Run the Script
```bash
# Basic usage
python3 ig_not_following_back.py /path/to/your/instagram_export

# Example with full path
python3 ig_not_following_back.py ~/Downloads/instagram-john_doe-2025-10-05

# With options
python3 ig_not_following_back.py ~/Downloads/instagram_export \
    --out ~/Desktop/results.csv \
    --print-limit 50
```

## Verification Checklist

After running the script, verify:

✅ **Script executed without errors**
   - Check for the success message at the end
   - Warnings about skipped records are OK (usually corrupted data)

✅ **Console output shows correct totals**
   - Total following count matches your expectation
   - Total followers count looks right
   - Not-following-back count is reasonable

✅ **CSV file created**
   - File exists at specified location (default: `./not_following_back.csv`)
   - File size is reasonable (not 0 bytes)

✅ **CSV opens correctly**
   ```bash
   # Test opening in Excel/Numbers
   open not_following_back.csv
   
   # Or view in terminal
   head -20 not_following_back.csv
   ```

✅ **Data looks correct**
   - Usernames are valid Instagram handles
   - Profile URLs are properly formatted
   - Dates are in ISO 8601 format (YYYY-MM-DDTHH:MM:SSZ)
   - Sorted by oldest followed first

✅ **No sensitive errors**
   - If you see warnings, that's normal
   - If you see errors about missing files, check your export path

## Example Console Output

```
🔍 Searching for Instagram data in: /Users/john/Downloads/instagram_export

✅ Found 1 followers file(s)
✅ Found 1 following file(s)

📊 Building following list...
📖 Reading following data from: following.json
✅ Processed 842 accounts you follow

📊 Building followers list...
📖 Reading followers data from: followers_1.json
✅ Processed 756 followers

🔍 Analyzing follow-back status...

======================================================================
📊 INSTAGRAM FOLLOW-BACK ANALYSIS
======================================================================

✅ Total accounts you follow: 842
✅ Total followers: 756
⚠️  Not following you back: 127

----------------------------------------------------------------------
ACCOUNTS NOT FOLLOWING YOU BACK
----------------------------------------------------------------------
#     Username                  Followed At     Profile URL
----------------------------------------------------------------------
1     oldschoolmate            2019-03-15      https://www.instagram.com/oldschoolmate/
2     brand_official           2019-07-22      https://www.instagram.com/brand_official/
3     travel_blogger_pro       2020-01-10      https://www.instagram.com/travel_blogger_pro/
4     celeb_name123            2020-03-28      https://www.instagram.com/celeb_name123/
5     fitness_coach            2020-06-14      https://www.instagram.com/fitness_coach/
6     food_reviewer            2020-09-03      https://www.instagram.com/food_reviewer/
7     tech_news_daily          2021-01-17      https://www.instagram.com/tech_news_daily/
8     fashion_trends           2021-04-22      https://www.instagram.com/fashion_trends/
9     photographer_jane        2021-08-05      https://www.instagram.com/photographer_jane/
10    musician_mike            2021-11-19      https://www.instagram.com/musician_mike/
11    artist_studio            2022-02-14      https://www.instagram.com/artist_studio/
12    coffee_shop_nyc          2022-05-30      https://www.instagram.com/coffee_shop_nyc/
13    bookworm_reads           2022-08-12      https://www.instagram.com/bookworm_reads/
14    gaming_streamer          2022-10-25      https://www.instagram.com/gaming_streamer/
15    yoga_instructor          2023-01-08      https://www.instagram.com/yoga_instructor/
16    pet_lover_daily          2023-03-21      https://www.instagram.com/pet_lover_daily/
17    comedy_clips             2023-06-14      https://www.instagram.com/comedy_clips/
18    motivation_quotes        2023-09-02      https://www.instagram.com/motivation_quotes/
19    weather_updates          2023-11-17      https://www.instagram.com/weather_updates/
20    movie_reviews            2024-01-30      https://www.instagram.com/movie_reviews/
21    science_facts            2024-04-15      https://www.instagram.com/science_facts/
22    history_buffs            2024-07-03      https://www.instagram.com/history_buffs/
23    diy_projects             2024-09-18      https://www.instagram.com/diy_projects/
24    car_enthusiast           2024-12-01      https://www.instagram.com/car_enthusiast/
25    architecture_love        2025-02-14      https://www.instagram.com/architecture_love/
26    crypto_trader            2025-05-22      https://www.instagram.com/crypto_trader/
27    startup_founder          2025-08-10      https://www.instagram.com/startup_founder/
28    deleted_user_xyz         Unknown         https://www.instagram.com/deleted_user_xyz/
----------------------------------------------------------------------

💾 Writing results to: /Users/john/not_following_back.csv
✅ Successfully saved 127 records to CSV

📁 Output file: /Users/john/not_following_back.csv
```

## Example CSV Content

```csv
username,profile_url,followed_at
oldschoolmate,https://www.instagram.com/oldschoolmate/,2019-03-15T14:23:45Z
brand_official,https://www.instagram.com/brand_official/,2019-07-22T09:12:30Z
travel_blogger_pro,https://www.instagram.com/travel_blogger_pro/,2020-01-10T18:45:12Z
celeb_name123,https://www.instagram.com/celeb_name123/,2020-03-28T22:16:54Z
fitness_coach,https://www.instagram.com/fitness_coach/,2020-06-14T11:34:28Z
food_reviewer,https://www.instagram.com/food_reviewer/,2020-09-03T15:47:33Z
tech_news_daily,https://www.instagram.com/tech_news_daily/,2021-01-17T08:22:19Z
fashion_trends,https://www.instagram.com/fashion_trends/,2021-04-22T19:55:41Z
photographer_jane,https://www.instagram.com/photographer_jane/,2021-08-05T13:28:07Z
musician_mike,https://www.instagram.com/musician_mike/,2021-11-19T20:14:52Z
deleted_user_xyz,https://www.instagram.com/deleted_user_xyz/,
```

## Common Use Cases

### 1. Find accounts you followed years ago
```bash
# The CSV is sorted by oldest first - check the top rows
head -30 not_following_back.csv
```

### 2. Clean up celebrity/brand accounts
```bash
# Look for verified accounts or brands in the list
# These often don't follow back
```

### 3. Identify inactive accounts
```bash
# Accounts with very old follow dates might be inactive
# Consider manually checking if they're still active before unfollowing
```

### 4. Export for spreadsheet analysis
```bash
# Open in Excel/Numbers/Google Sheets for filtering and sorting
open not_following_back.csv
```

### 5. Compare over time
```bash
# Run monthly and compare results
python3 ig_not_following_back.py ~/Downloads/export_oct \
    --out results_2025_10.csv

python3 ig_not_following_back.py ~/Downloads/export_nov \
    --out results_2025_11.csv

# Then use diff or spreadsheet to compare
```

## Tips & Best Practices

### 🎯 Before Unfollowing
- **Check if the account is still active** - They might have deleted their account
- **Consider mutual friends** - Are they friends with your friends?
- **Think about context** - Is it a professional contact, family member, or potential connection?
- **Be selective** - Not everyone needs to follow you back

### 📊 Analyzing Results
- **Sort by date** - Oldest follows might be forgotten accounts
- **Filter by name patterns** - Look for brands vs. personal accounts
- **Check profile URLs** - Verify accounts still exist before unfollowing
- **Use spreadsheet features** - Excel/Sheets have great filtering tools

### 🔄 Regular Maintenance
- **Run monthly** - Keep your following list current
- **Archive results** - Save CSVs to track changes over time
- **Set goals** - Decide on a healthy following/followers ratio
- **Be gradual** - Don't unfollow 100+ accounts at once (Instagram might flag it)

### ⚠️ Things to Remember
- **Mutual follows take time** - If you just followed someone, wait a few days
- **Private accounts** - They might not have seen your follow request
- **Instagram limits** - Don't rapidly unfollow/follow (can trigger restrictions)
- **Be respectful** - Use this tool for cleanup, not for ego metrics

## Troubleshooting Quick Fixes

### Script won't run
```bash
# Try with full python3 path
/usr/bin/python3 ig_not_following_back.py /path/to/export
```

### Can't find JSON files
```bash
# List your export structure to verify
find /path/to/export -name "*.json" -type f
```

### CSV won't open
```bash
# Try viewing first few lines
cat not_following_back.csv | head -20

# Or use Python to validate
python3 -c "import csv; print(len(list(csv.reader(open('not_following_back.csv')))))"
```

### Need help
```bash
# Show help message
python3 ig_not_following_back.py --help
```

---

**Quick Command Reference:**

```bash
# Standard usage
python3 ig_not_following_back.py ~/Downloads/instagram_export

# Custom everything
python3 ig_not_following_back.py /path/to/export --out ~/Desktop/results.csv --print-limit 25

# View CSV in terminal
cat not_following_back.csv | column -t -s, | less

# Count results
wc -l not_following_back.csv

# Open in default app
open not_following_back.csv
```
