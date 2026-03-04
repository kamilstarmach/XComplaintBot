# 🚀 Internet Speed Twitter Complaint Bot

This project was built as part of Day 51 of the 100 Days of Code Python Bootcamp by App Brewery.

The bot automatically:

1. Checks your internet speed using Speedtest.net
2. Compares it with your promised speed
3. Logs into Twitter
4. Sends a complaint tweet if the speed is lower than expected

---

## 📌 Features

- Automated internet speed testing
- Automatic Twitter login
- Complaint tweet generation
- Environment variable protection for credentials
- Fully automated workflow

---

## 🛠 Technologies Used

- Python 3
- Selenium
- Chrome WebDriver
- python-dotenv

---

## ⚙️ Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/internet-speed-twitter-bot.git
cd internet-speed-twitter-bot
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file in the root directory:

```
PROMISED_DOWN=150
PROMISED_UP=20
TWITTER_EMAIL=your_email
TWITTER_PASSWORD=your_password
```

4. Download and install ChromeDriver compatible with your Chrome version.

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

If your current speed is below the promised speed, the bot will automatically post a complaint tweet.

---

## ⚠️ Disclaimer

- Twitter (X) frequently updates its login flow, so selectors may need updating.
- Automating social media platforms may violate their terms of service.
- This project is for educational purposes only.
