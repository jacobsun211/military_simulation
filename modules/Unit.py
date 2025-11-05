from modules.Soldier import Soldier

class Unit:
    def __init__(self,unit_name,commander,soldiers):
        self.unit_name = unit_name
        self.commander = commander
        self.soldiers = soldiers

    def __str__(self):
        return f'unit name:{self.unit_name}\n{Soldier.__str__(self.commander)}'