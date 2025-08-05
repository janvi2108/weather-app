import requests
import streamlit as st  # Add this to allow error display in the app

API_KEY = "bf1e156a1381f148276d30660870296c"


def get_data(place, forecast_days):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}&units=metric"
    
    # Debug print
    st.text(f"DEBUG URL:\n{url}")
    
    response = requests.get(url)
    
    # Print response details
    st.text(f"DEBUG Status Code: {response.status_code}")
    st.text(f"DEBUG Response Text:\n{response.text}")

    if response.status_code != 200:
        return []

    data = response.json()
    filtered_data = []

    num_values = forecast_days * 8

    for entry in data["list"][:num_values]:
        filtered_data.append({
            "datetime": entry["dt_txt"],
            "temperature": entry["main"]["temp"],
            "sky": entry["weather"][0]["main"]
        })

    return filtered_data
