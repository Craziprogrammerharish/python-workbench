## Exercise 04 - Variables and Names


# Store the starting values in variables with meaningful names.
cars = 100
# 4.0 is a float, while 100, 30 and 90 are integers.
space_in_a_car = 4.0
drivers = 30
passengers = 90
# The number of cars left is the total minus the number of drivers.
cars_not_driven = cars - drivers
# One driver is available per car that is driven.
cars_driven = drivers
# Total seating capacity = driven cars * space in each car.
carpool_capacity = cars_driven * space_in_a_car
# Divide the passengers evenly across the driven cars.
average_passengers_per_car = passengers / cars_driven


# print() separates these arguments with a space.
print("There are", cars, "cars available.")
print("There are only", drivers, "drivers available.")
print("There will be", cars_not_driven, "empty cars today.")
print("We can transport", carpool_capacity, "people today.")
print("We have", passengers, "to carpool today.")
# The print statement continues onto the next line inside the parentheses.
print("We need to put about", average_passengers_per_car,
      "in each car.")
