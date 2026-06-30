from selenium import webdriver
import selenium.webdriver.common.by
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Launch Chrome Browser
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install())
)

# Open IMDb Top 250 Movies Page
driver.get("https://www.imdb.com/chart/top/")

print(driver.title)

# Wait for page to load completely
time.sleep(10)

# Lists to store data

movie_names = []
years = []
ratings = []

# Get all movie containers
movies = driver.find_elements(selenium.webdriver.common.by.By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")



for movie in movies:

    try:
        
        lines = movie.text.split("\n")
        
        
        movie_names.append(lines[1])   # Movie Name
        years.append(lines[2][:4])     # Release Year
        ratings.append(lines[3])       # IMDb Rating

    except:
        continue

        

# Create DataFrame
df = pd.DataFrame({
    
    "Movie Name": movie_names,
    "Release Year": years,
    "IMDb Rating": ratings
})

# Save to CSV
df.to_csv("imdb_top250_movies.csv", index=False)

print("Movie data saved successfully!")

# Display first 10 rows
print(df.head(10))

# Close browser
driver.quit()