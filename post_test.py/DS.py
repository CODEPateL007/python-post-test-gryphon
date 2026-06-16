# Create a list of 8 city names
cities = ["New York", "London", "Tokyo", "Paris", "Delhi", "Sydney", "Berlin", "Toronto"]

# Print first 4 cities
print("First 4 cities:", cities[:4])

# Print last 4 cities
print("Last 4 cities:", cities[-4:])

# Add a new city at end
cities.append("Mumbai")
print("After adding a city:", cities)

# Remove the first city
cities.pop(0) 
print("After removing first city:", cities)

# Convert list to tuple and print
cities_tuple = tuple(cities)
print("Converted to tuple:", cities_tuple)