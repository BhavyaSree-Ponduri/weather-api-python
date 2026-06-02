import requests

# API key
api_key = "11cc53b8ab3b43c3767f4a15bc7abc65"

# Ask user for city
city = input("Enter city name: ")

# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

try:
    response = requests.get(url)

    data = response.json()

    print(data)   # IMPORTANT FOR DEBUGGING

    if data["cod"] != 200:
        print("City not found or API issue!")
    else:
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["main"]

        print(f"\nWeather in {city}")
        print(f"Temperature: {temperature}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {condition}")

except Exception as e:
    print("Error:", e)