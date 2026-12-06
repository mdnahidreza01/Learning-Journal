class Vehicle:
    def __init__(self, made, model):
        self.made = made
        self.model = model

    def moves(self):
        print("moves along...")

    def get_made_model(self):
        print(f"I'm a {self.made} {self.model}")

    def horn():
        print("honk!!!")


my_car = Vehicle('Tesla', 'model-3')


print(my_car.model)
print(my_car.made)
my_car.get_made_model()
