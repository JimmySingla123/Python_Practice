import requests
import json

def get_weather(city, api_key):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url)
    return response.json()

def save_to_file(filename, city, data):
    with open(filename, "a") as f:
        f.write("User Input (City): " + city + "\n")
        f.write("API Response:\n")
        f.write(json.dumps(data, indent=4))
        f.write("\n---------------------\n")

# MAIN PROGRAM 

api_key = "f2d9c853e922169c00da6d4c8f8c8582"     
city = input("Enter a city name: ")
print("API KEY:", repr(api_key))


weather_data = get_weather(city, api_key)

print("\nWeather API Response:")
print(weather_data)

save_to_file("weather_output.txt", city, weather_data)

print("\n Data saved to weather_output.txt")
