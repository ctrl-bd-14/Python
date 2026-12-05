import calendar
import datetime

print("Welcome to MyWeatherApp! \n")

city = input("Please enter the city name: ")
temperature = float(input("Please enter the temperature in Celsius: "))

if temperature >= 35:
    print(f"The weather in {city} is extremely hot at {temperature}°C. Stay hydrated!")

elif temperature >= 25:
    print(f"The weather in {city} is warm at {temperature}°C. Enjoy the sunshine!")

elif temperature >= 15:
    print(f"The weather in {city} is mild at {temperature}°C. A perfect day for a walk!")

elif temperature >= 5:
    print(f"The weather in {city} is cool at {temperature}°C. You might need a jacket.")

else:
    print(f"The weather in {city} is cold at {temperature}°C. Make sure to bundle up!")
