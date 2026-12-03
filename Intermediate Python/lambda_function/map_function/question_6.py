# convert temperature:
celsius = [0, 10, 20, 30, 40]
# Convert each temperature from Celsius to Fahrenheit using map() and a lambda function.
# Requirements:
# - Use map()
# - Use a lambda function
# - Convert the result into a list

results = list(map(lambda c: c * 9 / 5 + 32, celsius))
print(results)

# Part	                        Explanation
# map()	                           Applies the function to every temperature
# lambda celsius:	               Accepts each temperature as input
# celsius * 9 / 5 + 32	              Converts Celsius to Fahrenheit
# list()	                            Converts the map iterator into a list