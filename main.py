import requests
OWN_Endpoint = "https://api.openweathermap.org/data/2.5/forecast"
API_KEY = "97d48074c3055af6dc27f316db6d659e"
weather_params={
    "lat": 20.593683,
    "lon": 78.962883,
    "appid": API_KEY,
    "cnt": 4
}
response = requests.get(OWN_Endpoint, params=weather_params)
response.raise_for_status()
weather = response.json()
# print(weather["list"][0]["weather"][0]["id"])
will_rain = False
for hour_data in weather["list"]:
    condition_code = hour_data["weather"][0]["id"]
    if int(condition_code) < 700:
        will_rain = True
if will_rain:
    print("Bring an umbrella.")