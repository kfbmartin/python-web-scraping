# **World Weather Web Scraping Project**
## **Project Overview**
This project collects current weather data from the Time and Date World Weather website using Python and Selenium. The extracted data includes city, country, weather condition, temperature, wind speed, and local time.

Pandas is used to clean, transform, and analyze the extracted data. Both the raw and cleaned datasets are exported as CSV files.

## **Data Source**
https://www.timeandate.com/weather

## **Technologies Used**
- Python
- Selenium and Google Chrome
- Pandas
- CSS selectors and HTML DOM navigation
- CSV files
- Git and GitHub

## **Project Files**
- weather.py
- clean_weather.py
- weather_raw.csv
- weather-clean.csv
- requirements.txt
- .gitignore
- README.md

## **Setup Instructions**
Install the required dependencies:

pip install -r requirements.txt

## **Run the Project**

Run the web scraping program:

python weather.py

Run the data cleaning and transformation program:

python clean_weather.py

## **Output Files**
- weather_raw.csv — Raw weather data.
- weather_clean.csv — Cleaned and transformed weather data.