from main import oleksandr


class Human:
    def __init__(self, name):
        self.name = name


class Auto:
    def __init__(self, brand):
        self.brand = brand
        self.passengers = []

    def add_passenger(self, *args):
        for passenger in args:
            self.passengers.append(passenger)

    def print_passengers_names(self):
        if self.passengers:
            print(f"Names of{self.brand} passengers")
            for passenger in self.passengers:
                print(passenger.name)
        else:
            print(f"There are no passengers in {self.brand}")


mila = Human("Mila")
oksana = Human("Oksana")
oleksandr_1 = Human("Oleksandr_1")
oleksandr_2 = Human("Oleksandr_2")
maksem = Human("Maksem")
alina = Human("Alina")

car = Auto("Trulebus")

car.add_passenger(mila, oksana, oleksandr_1, oleksandr_2, maksem, alina)
car.print_passengers_names()