import requests

API_KEY = "59a552d09800f42f1ce6fb63e23ab804"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def fetch_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()
            display_weather(data)
        elif response.status_code == 404:
            print("City not found. Please enter a valid city name.")
        else:
            print("API Error occurred. Please try again later.")

    except requests.exceptions.RequestException:
        print("Network error. Check your internet connection.")


def display_weather(data):
    city = data["name"]
    temperature = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    condition = data["weather"][0]["description"]

    print("\n--- Weather Report ---")
    print(f"City        : {city}")
    print(f"Temperature : {temperature} °C")
    print(f"Humidity    : {humidity} %")
    print(f"Condition   : {condition.capitalize()}")


def main():
    print("=== Weather Report Fetcher ===")
    city = input("Enter city name: ").strip()

    if not city:
        print("City name cannot be empty.")
        return

    fetch_weather(city)


if __name__ == "__main__":
    main()
