import pandas as pd
import streamlit as st
import plotly.express as px
import sqlite3

# Configure the dashboard page
st.set_page_config(
    page_title="Global Weather Dashboard",
    page_icon="🌎",
    layout="wide"
)

# Dashboard title and description
st.title("🌎 Global Weather Dashboard")

st.markdown(
    "Explore weather conditions, temperatures, and wind speeds "
    "across cities around the world. Use the sidebar filters "
    "to explore weather data by country and temperature category. "
    "Select All to view all available records."
)

# Connect to the SQLite database
conn = sqlite3.connect("db/weather.db")

# Load cleaned weather data into a DataFrame
df = pd.read_sql_query("SELECT * FROM weather_clean", conn)

# Close the database connection
conn.close()

# Sidebar filters
st.sidebar.header("Filter Options")

# Country dropdown
selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All"] + sorted(df["Country"].dropna().unique().tolist())
)

# Temperature category dropdown
selected_category = st.sidebar.selectbox(
    "Select Temperature Category",
    ["All"] + sorted(df["Temperature_Category"].dropna().unique().tolist())
)

# Create a copy of the original DataFrame
filtered_df = df.copy()

# Filter by country
if selected_country != "All":
    filtered_df = filtered_df[
        filtered_df["Country"] == selected_country
    ]

# Filter by temperature category
if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Temperature_Category"] == selected_category
    ]

# Handle filters with no matching records
if filtered_df.empty:
    st.warning("No weather records match the selected filters.")
    st.stop()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Total Cities",
        filtered_df["City"].nunique()
    )

with col2:
    st.metric(
        "Average Temperature",
        f"{filtered_df['Temperature_F'].mean():.1f} °F"
    )

with col3:
    st.metric(
        "Average Wind Speed",
        f"{filtered_df['Wind_mph'].mean():.1f} mph"
    )

# Display weather data
st.subheader("Global Weather Data")
st.write("Total records:", len(filtered_df))
st.dataframe(filtered_df)

# Visualization 1: Top 10 hottest cities
st.subheader("Top 10 Hottest Cities")

# Sort temperatures and select the top 10
top_10 = filtered_df.sort_values(
    by="Temperature_F",
    ascending=False
).head(10)

# Create an interactive bar chart
chart1 = px.bar(
    top_10,
    x="City",
    y="Temperature_F",
    color="Temperature_F",
    color_continuous_scale="Oranges",
    title="Top 10 Hottest Cities",
    hover_data=["Country", "Condition"],
    labels={"Temperature_F": "Temperature (°F)"}
)

# Display the chart in Streamlit
st.plotly_chart(chart1)

# Visualization 2: Temperature category distribution
st.subheader("Temperature Category Distribution")

# Count the number of cities in each temperature category
temperature_counts = filtered_df["Temperature_Category"].value_counts().reset_index()

# Rename the columns
temperature_counts.columns = ["Temperature_Category", "Count"]
chart2 = px.pie(
    temperature_counts,
    names="Temperature_Category",
    values="Count",
    title="Distribution of Temperature Categories",
    color="Temperature_Category",
    color_discrete_map={
        "Very Hot":"darkred",
        "Hot":"red",
        "Warm":"orange",
        "Cool":"lightblue",
        "Cold":"blue",
        "Freezing":"darkblue"
    }
)

# Display percentages and category labels
chart2.update_traces(textinfo="percent+label")

st.plotly_chart(chart2)

# Visualization 3: Temperature vs Wind Speed
st.subheader("Temperature vs Wind Speed")

# Create a Scatter Plot
chart3 = px.scatter(
    filtered_df,
    x="Temperature_F",
    y="Wind_mph",
    color="Temperature_Category",
    title="Relationship Between Temperature and Wind Speed",
    hover_name="City",
    hover_data=["Country", "Condition"],
    labels={
        "Temperature_F":"Temperature (°F)",
        "Wind_mph":"Wind Speed (mph)",
        "Temperature_Category":"Temperature Category"
    },
    color_discrete_map={
        "Very Hot":"darkred",
        "Hot":"red",
        "Warm":"orange",
        "Cool":"lightblue",
        "Cold":"blue",
        "Freezing":"darkblue"
    }
)

st.plotly_chart(chart3)