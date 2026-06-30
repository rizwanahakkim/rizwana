from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from datetime import datetime
import time

# Launch Chrome Browser
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# Open CoinMarketCap
driver.get("https://coinmarketcap.com/")

# Wait for page to load
time.sleep(5)

# Display page title
print(driver.title)

# Locate cryptocurrency table rows
rows = driver.find_elements("xpath", "//tbody/tr")

print("Rows found:", len(rows))

# Lists to store data
names = []
symbols = []
prices = []
changes_24h = []
market_caps = []

# Extract Top 10 Cryptocurrencies
for i in range(1, 11):
    data = rows[i].text.split("\n")

    names.append(data[1])
    symbols.append(data[2])
    prices.append(data[4])
    changes_24h.append(data[5].split()[0])
    market_caps.append(data[6])

# Create DataFrame
df = pd.DataFrame({
    "Coin": names,
    "Symbol": symbols,
    "Price": prices,
    "24h Change": changes_24h,
    "Market Cap": market_caps
})

# Add Timestamp
df["Timestamp"] = datetime.now()

# Display DataFrame
print(df)

# Export to CSV
df.to_csv("crypto_data.csv", index=False)

print("CSV file created successfully!")

# Close Browser
input("Press Enter to close...")
driver.quit()

