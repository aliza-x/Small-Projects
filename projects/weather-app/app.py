import requests 
api_key = '7d6eb8bdd2d445ca4a59a294a49b4e91'

user_input = input("Enter city name: ")
print(f"User input: {user_input}")
weather_data= requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={user_input}&units=imperial&APPID={api_key}")
if weather_data.status_code == 404:
    print("No City found!")
else: 
    weather = weather_data.json()['weather'][0]['main']
    temperature = weather_data.json()['main']['temp']
    print(f"Weather: {weather}, Temperature: {temperature}°F")
