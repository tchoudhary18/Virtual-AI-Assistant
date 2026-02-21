import requests

API_KEY = "93d7db936f3bf631630c2b65478b27f8"

def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"
    
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()

        data = response.json()

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"].title()

        return f"The temperature in {data['name']} is {temperature} degree Celsius with {description}"

    except:
        return "Sorry, I could not fetch the weather."