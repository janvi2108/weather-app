import streamlit as st
import plotly.express as px
import pandas as pd
import requests

# ✅ Working API Key
API_KEY = "bf1e156a1381f148276d30660870296c"

# 🔑 API call function
def get_data(place, forecast_days):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}&units=metric"
    response = requests.get(url)

    if response.status_code != 200:
        return []

    data = response.json()
    filtered_data = []

    num_values = forecast_days * 8  # 8 entries/day (every 3 hours)

    for entry in data["list"][:num_values]:
        filtered_data.append({
            "datetime": entry["dt_txt"],
            "temperature": entry["main"]["temp"],
            "sky": entry["weather"][0]["main"]
        })

    return filtered_data

# 🌤️ Streamlit UI
st.title("🌦 Weather Forecast App")

place = st.text_input("📍 Place:")
forecast_days = st.slider("📅 Forecast Days:", min_value=1, max_value=5)
option = st.selectbox("📊 Select data to view", ("Temperature", "Sky"))

if place:
    forecast = get_data(place, forecast_days)

    if forecast:
        df = pd.DataFrame(forecast)
        st.subheader(f"{option} for the next {forecast_days} days in {place.title()}")

        if option == "Temperature":
            fig = px.line(df, x="datetime", y="temperature", title="Temperature Forecast (°C)")
            st.plotly_chart(fig)

        elif option == "Sky":
            sky_map = {
                "Clear": "☀️",
                "Clouds": "☁️",
                "Rain": "🌧️",
                "Snow": "❄️",
                "Thunderstorm": "⛈️",
                "Drizzle": "🌦️",
                "Mist": "🌫️"
            }

            for index, row in df.iterrows():
                emoji = sky_map.get(row["sky"], "❔")
                st.write(f"{row['datetime']}: {emoji} {row['sky']}")

    else:
        st.error("⚠️ Could not fetch data. Please check the city name.")
