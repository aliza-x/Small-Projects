import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

API_KEY = "7d6eb8bdd2d445ca4a59a294a49b4e91" 

class WeatherApp(QWidget):
    def __init__(self):# self refers to the instance of the class 
        super().__init__()
        self.setWindowTitle("Weather App")
        self.setGeometry(100, 100, 500, 500)

        self.cityLabel = QLabel("Enter city name:", self)
        self.cityInput = QLineEdit(self)
        self.getWeatherBtn = QPushButton("Get Weather", self)
        self.weatherResult = QLabel("", self)
        self.weatherResult.setWordWrap(True)

   
        layout = QVBoxLayout()
        layout.addWidget(self.cityLabel)
        layout.addWidget(self.cityInput)
        layout.addWidget(self.getWeatherBtn)
        layout.addWidget(self.weatherResult)
        self.setLayout(layout)

 
        self.getWeatherBtn.clicked.connect(self.showWeather)

    def showWeather(self):
        city = self.cityInput.text()
        if not city:
            self.weatherResult.setText("Please enter a city name.")
            return

        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            response = requests.get(url)
            data = response.json()

            if data.get("cod") != 200:
                self.weatherResult.setText(f"City '{city}' not found.")
                return

            temp = data["main"]["temp"]
            desc = data["weather"][0]["description"].title()
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]

            self.weatherResult.setText(
                f"Weather in {city}:\nTemperature: {temp}°C\n"
                f"Condition: {desc}\nHumidity: {humidity}%\nWind Speed: {wind_speed} m/s"
            )

        except Exception as e:
            self.weatherResult.setText(f"Error fetching weather: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = WeatherApp()
    weather_app.show()
    sys.exit(app.exec_())
