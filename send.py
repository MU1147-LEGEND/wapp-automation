import time
import urllib.parse
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

# CSV load
df = pd.read_csv("contacts.csv")

# Chrome options
options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

# Open WhatsApp Web
driver.get("https://web.whatsapp.com")
input("QR scan kore login kore Enter chapun...")

for _, row in df.iterrows():
    phone = str(row["phone"]).strip()
    message = str(row["message"]).strip()

    encoded_msg = urllib.parse.quote(message)
    url = f"https://web.whatsapp.com/send?phone={phone}&text={encoded_msg}"

    driver.get(url)
    time.sleep(10)  # page load + chat open

    try:
        send_btn = driver.find_element(
            By.XPATH,
            '//button[@aria-label="Send"]'
        )
        send_btn.click()
        print("Sent:", phone)

    except Exception as e:
        print("Failed:", phone, e)

    time.sleep(8)  # delay between sends

print("Done")
driver.quit()