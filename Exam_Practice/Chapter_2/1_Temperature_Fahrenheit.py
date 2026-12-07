cities = ["Pune", "Mumbai", "Delhi", "Nagpur", "Nashik", "Kolkata", "Chennai", "Bhopal", "Jaipur", "Indore"]
temperatures = list(map(float, input("Enter temperatures of 10 cities in Celsius: ").split()))

fahrenheit = list(map(lambda celsius: (celsius * 9 / 5) + 32, temperatures))

for city, celsius, fahrenheit_value in zip(cities, temperatures, fahrenheit):
    print(city, ":", celsius, "C =", fahrenheit_value, "F")
