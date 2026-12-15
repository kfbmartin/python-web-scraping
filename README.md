# **World Weather Web Scraping Project**
## **Project Overview**
The Global Weather Dashboard is a Python web scraping and data
visualization project that collects, cleans, stores, and visualizes
weather data from cities around the world.

The project uses Selenium to scrape weather information from
Timeanddate.com, Pandas to clean and transform the data, SQLite
to store the data, and Streamlit and Plotly to create an
interactive dashboard.

## Project Objectives

- Collect global weather data through web scraping.
- Clean and transform raw weather data using Pandas.
- Store raw and cleaned weather data in a SQLite database.
- Create interactive visualizations to explore weather patterns.
- Allow users to filter weather data by country and temperature
  category.

## **Data Source**
https://www.timeandate.com/weather

The dataset contains the following fields:

- City
- Country
- Weather Condition
- Temperature (°F)
- Wind Speed (mph)
- Local Time
- Temperature Category

## **Technologies Used**
- Python
- Selenium
- WebDriver Manager
- Pandas
- SQLite
- Streamlit
- Plotly Express
- Git and GitHub

## **Project Files**
- `weather.py` - Scrapes global weather data using Selenium.
- `clean_weather.py` - Cleans and transforms the scraped weather data.
- `weather_raw.csv` - Contains the original scraped weather data.
- `weather-clean.csv` - Contains the cleaned weather data.
- `db/weather.db` - SQLite database containing raw and cleaned weather data.
- `streamlit_app.py` - Interactive Global Weather Dashboard.
- `requirements.txt` - Required Python libraries.
- `.gitignore` - Specifies files excluded from version control.
- `README.md` - Project documentation.
- `Global_Weather_Dashboard_Data.webp` - Dashboard summary metrics and weather data.
- `Temperature_Bar_Pie_Chart.webp` - Temperature bar chart and pie chart.
- `Weather_Scatter_Plot_Chart.webp` - Temperature and wind speed scatter plot.

## Data Cleaning and Transformation

Pandas was used to clean and transform the scraped weather data.

The data cleaning process included:

- Separating city and country information.
- Removing temperature and wind speed measurement units.
- Converting temperature and wind speed into numeric values.
- Creating temperature categories: Very Hot, Hot, Warm, Cool, Cold,
  and Freezing.
- Preparing the cleaned data for analysis and visualization.

## Database

The weather data is stored in a SQLite database located at:

`db/weather.db`

The database contains two tables:

- `weather_raw` - Stores the original scraped weather data.
- `weather_clean` - Stores the cleaned and transformed weather data.

The Streamlit dashboard retrieves its data from the
`weather_clean` table.

## Interactive Streamlit Dashboard

The Global Weather Dashboard allows users to explore weather
conditions, temperatures, and wind speeds across cities around
the world.

### Dashboard Features

- Interactive country dropdown filter.
- Interactive temperature category dropdown filter.
- Dynamic weather data table.
- Total number of cities.
- Average temperature in Fahrenheit.
- Average wind speed in miles per hour.
- Warning message when no records match the selected filters.

### Data Visualizations

1. **Top 10 Hottest Cities (Bar Chart)**

   Displays the ten cities with the highest temperatures
   within the selected filters.

2. **Temperature Category Distribution (Pie Chart)**

   Displays the percentage of weather records in each
   temperature category.

3. **Temperature vs. Wind Speed (Scatter Plot)**

   Allows users to explore the relationship between
   temperature and wind speed across cities.

All three visualizations, summary metrics, and the weather
data table update dynamically when users change the filters.

## Installation and Setup

### Step 1: Navigate to the project directory

```bash
cd python-web-scraping
```

### Step 2: Install the required Python libraries

```bash
pip install -r requirements.txt
```

### Step 3: Run the Streamlit dashboard

```bash
streamlit run streamlit_app.py
```

The dashboard will open in your web browser.

The SQLite database must be available in the `db` directory
before launching the dashboard.

### Using the Dashboard

- Use the country dropdown to explore weather data by country.
- Use the temperature category dropdown to filter weather conditions.
- Select All in both dropdowns to view the complete dataset.
- Hover over the visualizations to view additional weather information.

## Dashboard Screenshot

### Global Weather Dashboard and Summary Metrics
![Global Weather Dashboard](Global_Weather_Dashboard_Data.webp)

### Top 10 Hottest Cities and Temperature Distribution
![Temperature Bar and Pie Charts](Temperature_Bar_Pie_Chart.webp)

### Temperature vs. Wind Speed
![Temperature and Wind Speed Scatter Plot](Weather_Scatter_Plot_Chart.webp)