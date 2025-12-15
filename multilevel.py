class Technology:
    def __init__(self, name):
        self.name = name

    def show_technology(self):
        print(f"Technology Name: {self.name}")

class Laptop(Technology):
    def on(self):
        print(f"{self.name} Laptop is now ON.")

class GamingLaptop(Laptop):
    def play_game(self, game_name):
        print(f"Playing {game_name} on {self.name} Gaming Laptop.")

        print("----------------------------------------------------------------")
        print("Multilevel Inheritance")
        print("----------------------------------------------------------------")

tech = GamingLaptop("Alienware")
tech.show_technology() 
tech.on()
tech.play_game("Cyberpunk 2077")