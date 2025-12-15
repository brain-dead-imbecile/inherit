class Grand_Father:
    def __init__(self, gf_name):
        self.gf_name = gf_name

class Father:
    def __init__(self, f_name):
        self.f_name = f_name

class Son(Grand_Father, Father):
    def __init__(self, gf_name, f_name):
        Grand_Father.__init__(self, gf_name)
        Father.__init__(self, f_name)
        
        print("----------------------------------------------------------------")
        print("Multiple Inheritance")
        print("----------------------------------------------------------------")
    
    def show_son(self):
        print(f"The son's grandfather name is: {self.gf_name} and father name is: {self.f_name}")
    
son = Son("John", "Michael")
son.show_son()

