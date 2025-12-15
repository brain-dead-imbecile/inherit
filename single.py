class People:
    def __init__(self, name):
        self.name = name
class Man(People):
    def show_man(self):
        print(self.name, "is so handsome.")

print("----------------------------------------------------------------")
print("Single Inheritance")
print("----------------------------------------------------------------")
man = Man("MJ")
print("The man name is:", man.name)
man.show_man()
