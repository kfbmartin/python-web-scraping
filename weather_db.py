import sqlite3
import pandas as pd

# Connect to the SQLite weather database
conn = sqlite3.connect("db/weather.db")

print("Successfully connected to the weather database.")

# Load the raw weather data
df_raw = pd.read_csv("weather_raw.csv")

# Load the cleaned and transformed weather data
df_clean = pd.read_csv("weather_clean.csv")

# View the raw and cleaned DataFrames
print(df_raw.head())
print(df_clean.head())

# Import raw and cleaned weather data into SQLite tables
df_raw.to_sql("weather_raw", conn, if_exists="replace", index=False)

df_clean.to_sql("weather_clean", conn, if_exists="replace", index=False)


# Print sample of the weather tables
print(pd.read_sql_query(
    "SELECT * FROM weather_raw LIMIT 5", conn
))

print(pd.read_sql_query(
    "SELECT * FROM weather_clean LIMIT 5", conn
))

# Verify record counts:
print(pd.read_sql_query(
    "SELECT COUNT(*) FROM weather_raw", conn
))

print(pd.read_sql_query(
    "SELECT COUNT(*) FROM weather_clean", conn
))
# Close database connection
conn.close()