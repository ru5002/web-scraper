#dynamic web scraping with selenium

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd

# Start Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://www.timeanddate.com/weather/@1227604/historic")

print("Page Title:", driver.title)

try:
    # Wait until table loads
    table = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.TAG_NAME, "table"))
    )

    rows = table.find_elements(By.TAG_NAME, "tr")
    cleaned_data = []

    for row in rows:
        cols = [c.text.strip() for c in row.find_elements(By.TAG_NAME, "td")]
        if len(cols) == 3:  # Expecting 3 values: Temp, Humidity, Pressure
            temp, humidity, pressure = cols
            # Extract datetime from brackets if present
            date_time = None
            if "(" in temp:
                temp, date_time = temp.split("(")
                temp = temp.strip()
                date_time = date_time.replace(")", "").strip()

            cleaned_data.append({
                "DateTime": date_time,
                "Temperature": temp,
                "Humidity": humidity,
                "Pressure": pressure
            })

    # Save clean dataset
    if cleaned_data:
        df = pd.DataFrame(cleaned_data)
        df.to_csv("historic_weather_clean.csv", index=False, encoding="utf-8")
        print("✅ Clean data saved to historic_weather_clean.csv")
    else:
        print("⚠️ No structured data extracted")

except Exception as e:
    print("❌ Error:", e)

driver.quit()
