# Session Cycling Bot

Automates fresh browser sessions to click a button on the target website.

## Setup

### 1. Install Python

### 2. Install dependencies
pip install -r requirements.txt
playwright install chromium

### 3. Configure
Open app.py and update:
- TARGET_URL — your website URL
- CYCLES — total number of sessions
- CONCURRENT — how many run at once (keep at 3–5) depending on your PC's RAM

### 4. Run
python app.py don't run app_1.py, haven't  fixed it yet. there's an error

## Notes
- headless=True runs silently in background
- headless=False shows browser windows
- Don't exceed 5 concurrent sessions or your pc may crash like mine did  lol