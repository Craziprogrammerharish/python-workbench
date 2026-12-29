## Exercise 42 - Is-A, Has-A, Objects, and Classes


# This example creates objects but does not print them.

## Animal is-a object (yes, sort of confusing) look at the extra credit
# Animal is the parent class.
class Animal(object):
    pass

## ??
# Dog is an Animal.
class Dog(Animal):

    def __init__(self, name):
        ## ??
        self.name = name

## ??
# Cat is an Animal.
class Cat(Animal):

    def __init__(self, name):
        ## ??
        self.name = name

## ??
# A person can have a pet.
class Person(object):

    def __init__(self, name):
        ## ??
        self.name = name

        ## Person has-a pet of some kind
        self.pet = None

## ??
# Employee inherits Person.
class Employee(Person):

    def __init__(self, name, salary):
        ## ?? hmm what is this strange magic?
        # Initialize the parent before setting salary.
        super(Employee, self).__init__(name)
        ## ??
        self.salary = salary

## ??
# Fish is a separate base class.
class Fish(object):
    pass

## ??
# Salmon and Halibut inherit Fish.
class Salmon(Fish):
    pass

## ??
class Halibut(Fish):
    pass


## rover is-a Dog
rover = Dog("Rover")

## ??
satan = Cat("Satan")

## ??
mary = Person("Mary")

## ??
# Mary has a Cat.
mary.pet = satan

## ??
frank = Employee("Frank", 120000)

## ??
# Frank has a Dog.
frank.pet = rover

## ??
flipper = Fish()

## ??
crouse = Salmon()

## ??
harry = Halibut()
