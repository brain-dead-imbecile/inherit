class Player:
    def __init__(self, name):
        self.name = name

class BasketballPlayer(Player):
    def shoot(self):
        print(self.name, "is shooting a basketball.")

class NBA:
    def __init__(self, team_name):
        self.team_name = team_name

class Team(BasketballPlayer, NBA):
    def __init__(self, name, team_name):
        BasketballPlayer.__init__(self, name)
        NBA.__init__(self, team_name)

    def show_team(self):
        print(self.name, "plays for the", self.team_name, "team.")

        print("----------------------------------------------------------------")
        print("Hybrid Inheritance")
        print("----------------------------------------------------------------")

team = Team("LeBron James", "Lakers")
team.shoot()                
team.show_team()
