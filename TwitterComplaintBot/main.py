import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains

# Load environment variables
load_dotenv()

PROMISED_DOWN = float(os.getenv("PROMISED_DOWN"))
PROMISED_UP = float(os.getenv("PROMISED_UP"))
TWITTER_EMAIL = os.getenv("TWITTER_EMAIL")
TWITTER_PASSWORD = os.getenv("TWITTER_PASSWORD")

class InternetSpeedTwitterBot:

    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_argument("--start-maximized")
        self.driver = webdriver.Chrome(options=options)
        self.down = 0
        self.up = 0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        time.sleep(5)

        go_button = self.driver.find_element(By.CLASS_NAME, "start-text")
        go_button.click()

        # Wait for test to finish
        time.sleep(60)

        self.down = self.driver.find_element(By.CLASS_NAME, "download-speed").text
        self.up = self.driver.find_element(By.CLASS_NAME, "upload-speed").text

        print(f"Download Speed: {self.down}")
        print(f"Upload Speed: {self.up}")

    def tweet_at_provider(self):
        self.driver.get("https://twitter.com/login")
        time.sleep(5)

        email_input = self.driver.find_element(By.NAME, "text")
        email_input.send_keys(TWITTER_EMAIL)
        email_input.send_keys(Keys.ENTER)
        time.sleep(3)

        password_input = self.driver.find_element(By.NAME, "password")
        password_input.send_keys(TWITTER_PASSWORD)
        password_input.send_keys(Keys.ENTER)
        time.sleep(5)

        tweet_message = (
            f"Hey Internet Provider, why is my internet speed "
            f"{self.down}down/{self.up}up "
            f"when I pay for {PROMISED_DOWN}down/{PROMISED_UP}up?"
        )

        tweet_box = self.driver.find_element(By.CSS_SELECTOR, "div[aria-label='Tweet text']")
        tweet_box.send_keys(tweet_message)
        time.sleep(2)

        tweet_button = self.driver.find_element(By.XPATH, "//div[@data-testid='tweetButtonInline']")
        tweet_button.click()

        print("Tweet sent successfully!")

        time.sleep(5)
        self.driver.quit()


bot = InternetSpeedTwitterBot()
bot.get_internet_speed()

if float(bot.down) < PROMISED_DOWN or float(bot.up) < PROMISED_UP:
    bot.tweet_at_provider()