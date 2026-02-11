class Dog:
    # class variable
    animal = "Dog"

    # constructor
    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

    # method to display details
    def display_details(self):
        print("Animal:", Dog.animal)
        print("Breed:", self.breed)
        print("Colour:", self.colour)
        print()


# creating two different dog objects
dog1 = Dog("Rottweiler", "Black and Tan")
dog2 = Dog("German Shepherd", "Black and Brown")

# displaying details of both dogs
dog1.display_details()
dog2.display_details()
