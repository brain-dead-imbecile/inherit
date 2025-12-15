class King:
    def __init__(self, name):
        self.name = name

    def rule(self):
        print(f"King {self.name} is ruling the kingdom.")

class Emperor(King):
    def conquer(self, land):
        print(f"Emperor {self.name} has conquered {land}.")

class SupremeEmperor(Emperor):
    def declare(self):
        print(f"Supreme Emperor {self.name} declares peace across all lands.")

        print("----------------------------------------------------------------")
        print("Hierarchical Inheritance")
        print("----------------------------------------------------------------")

emp = Emperor("Alexander")
emp.rule()
emp.conquer("Persia")

sup_emp = SupremeEmperor("Genghis Khan")
sup_emp.rule()
sup_emp.declare()