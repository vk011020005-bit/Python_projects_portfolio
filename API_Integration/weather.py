import requests

city = input("Enter city name: ")

url = f"https://wttr.in/{city}?format=j1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    current = data["current_condition"][0]

    print("\n===== Weather Information =====")
    print("City:", city)
    print("Temperature:", current["temp_C"], "°C")
    print("Feels Like:", current["FeelsLikeC"], "°C")
    print("Humidity:", current["humidity"], "%")
    print("Weather:", current["weatherDesc"][0]["value"])

except requests.exceptions.RequestException:
    print("Error: Unable to fetch weather data.")

except (KeyError, IndexError, ValueError):
    print("Error: Invalid API response.")