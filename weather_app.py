import requests
import os
import streamlit as st
from dotenv import load_dotenv

# Load your API key from .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

st.markdown("""
<style>
.big-title { font-size: 44px; line-height: 1.1; font-weight: 800; margin: 6px 0 4px; }
.subtitle   { color: #6b7280; margin-bottom: 20px; }
.condition  { font-size: 22px; font-weight: 600; margin: 8px 0 16px; }

.weather-card {
  border-radius: 18px;
  padding: 20px 22px;
  background: linear-gradient(135deg, #4f46e5 0%, #06b6d4 100%);
  color: #ffffff;
  box-shadow: 0 10px 24px rgba(0,0,0,0.08);
  margin-top: 8px;
}

.metric { font-size: 20px; margin: 6px 0; }
.metric b { font-weight: 800; }
</style>
""", unsafe_allow_html=True)

def get_weather(city):
    """
    Fetch weather for the given city and print it nicely.
    """
    # 1. Create the API endpoint URL
    url = "https://api.openweathermap.org/data/2.5/weather"
    
    # 2. Set query parameters
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"  # temperature in Celsius
    }
    
    # 3. Make the request
    response = requests.get(url, params=params)
    
    # 4. Parse JSON
    data = response.json()
    
    # 5. Handle potential error
    if "main" not in data:
        st.error(f"Could not fetch weather for **{city}**. "
                 f"{data.get('message','Unknown error')}")
        return
    else: 
        # 5. Extract key info
        city_name = data['name']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description']
        icon = data['weather'][0].get('icon', '01d') 
        pressure = str(data['main']['pressure'])
        wind_speed = str(data['wind']['speed'])

        # 6. Display the weather text, icon and card with more details

        # Display city name
        st.markdown(
        f"""
        <h1 style='text-align: center; font-size: 56px; font-weight: 800; margin-bottom: 10px;'>
            🌍 Weather in {city_name}
        </h1>
        """,
        unsafe_allow_html=True
        )

        # Display description of the weather
        st.markdown(
        f"""
        <p style='text-align: center; font-size: 26px; margin-top: -10px;'>
            {description.capitalize()}
        </p>
        """,
        unsafe_allow_html=True
        )

        # Render icon from response
        st.markdown(
        f"""
        <div style='text-align: center; margin-top: 20px; margin-bottom: 30px;'>
            <img src="https://openweathermap.org/img/wn/{icon}@4x.png" width="160">
        </div>
        """,
        unsafe_allow_html=True
        )


        # Display the card
        st.markdown(f"""
        <div class="weather-card">
        <div class="metric">🌡️ Temperature: <b>{temp}°C</b></div>
        <div class="metric">💧 Humidity: <b>{humidity}%</b></div>
        <div class="metric">🌬️ Wind: <b>{wind_speed} m/s</b></div>
        <div class="metric">🔼 Pressure: <b>{pressure} hPa</b></div>
        </div>
        """, unsafe_allow_html=True)


st.markdown("<h1 style='text-align: center;'>🌦️ Welcome to My Weather App!</h1>", unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #dbeafe 0%, #f0f9ff 100%);
}
</style>
""", unsafe_allow_html=True)

city = st.text_input("", placeholder="e.g., San Francisco, CA")
# Call ONLY when user actually typed something
if city.strip():
    get_weather(city.strip())
else:
    st.info("Type a city above to see the weather.")


