import time
import pandas as pd

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://x.com/redbullracing"

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

driver.get(URL)
time.sleep(5)

posts = []

# rolar página para carregar mais tweets
for _ in range(5):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

tweets = driver.find_elements(By.XPATH, '//article[@data-testid="tweet"]')

for tweet in tweets:

    try:
        autor = tweet.find_element(By.XPATH, './/div[@data-testid="User-Name"]//a').text
    except:
        autor = None

    try:
        post = tweet.find_element(By.XPATH, './/div[@data-testid="tweetText"]').text
    except:
        post = None

    try:
        data = tweet.find_element(By.XPATH, './/time').get_attribute("datetime")
    except:
        data = None

    try:
        likes = tweet.find_element(By.XPATH, './/div[@data-testid="like"]').text
    except:
        likes = "0"

    try:
        rt = tweet.find_element(By.XPATH, './/div[@data-testid="retweet"]').text
    except:
        rt = "0"

    posts.append({
        "autor": autor,
        "post": post,
        "data": data,
        "likes": likes,
        "RT": rt
    })

driver.quit()

df = pd.DataFrame(posts)

# remove tweets vazios
df = df.dropna(subset=["post"])

df.to_csv("tweets_redbullracing.csv", index=False, encoding="utf-8")

print("Arquivo tweets_redbullracing.csv gerado!")