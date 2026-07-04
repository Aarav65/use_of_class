class MobilePhone:
    def __init__(self, brand, model, color, storage):
        self.brand = brand
        self.model = model
        self.color = color
        self.storage = storage

    def start(self):
        print(f"{self.brand} {self.model} is now starting...")

    def display_info(self):
        print("----- Mobile Phone Information -----")
        print("Brand   :", self.brand)
        print("Model   :", self.model)
        print("Color   :", self.color)
        print("Storage :", self.storage)
        print()

    def perform_action(self):
        print(f"{self.brand} {self.model} is making a phone call.\n")


# Creating two objects
phone1 = MobilePhone("Apple", "iPhone 16", "Black", "256 GB")
phone2 = MobilePhone("Samsung", "Galaxy S25", "Blue", "512 GB")

# Calling methods
phone1.start()
phone1.display_info()
phone1.perform_action()

phone2.start()
phone2.display_info()
phone2.perform_action()