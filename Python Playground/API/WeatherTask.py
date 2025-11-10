import requests
def get_weather_data(city, api_key):
    url_today = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response_today = requests.get(url_today)
    if response_today.status_code != 200:
        print(f"Error fetching today's weather data: {response_today.status_code}")
        return None, None
    url_forecast = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={api_key}&units=metric"
    response_forecast = requests.get(url_forecast)
    if response_forecast.status_code != 200:
        print(f"Error fetching 5-day forecast data: {response_forecast.status_code}")
        return None, None
    return response_today.json(), response_forecast.json()
def display_weather(today_data, forecast_data, city):
    # Today's Weather
    temp_today = today_data['main']['temp']
    weather_today = today_data['weather'][0]['description']
    humidity_today = today_data['main']['humidity']
    wind_speed_today = today_data['wind']['speed']
    print(f"Weather Information for {city.capitalize()}:")
    print(f"Temperature: {temp_today}°C")
    print(f"Weather: {weather_today.capitalize()}")
    print(f"Humidity: {humidity_today}%")
    print(f"Wind Speed: {wind_speed_today} m/s")
    print("\n5-Day Weather Forecast:")
    for forecast in forecast_data['list'][:5]:
        temp = forecast['main']['temp']
        weather = forecast['weather'][0]['description']
        print(f"Temp: {temp}°C | Weather: {weather.capitalize()}")
def main():
    api_key = '582b99fe3a1ce2dd7e7ceaac44d44412'
    city = input("Enter city name: ")
    today_data, forecast_data = get_weather_data(city, api_key)
    if today_data and forecast_data:
        display_weather(today_data, forecast_data, city)
if __name__ == "__main__":
    main()