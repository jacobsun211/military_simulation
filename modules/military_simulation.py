


class Weapon:
    total_weapons = 0
    def __init__(self,name,ammo):
        self.name = name
        self. ammo = ammo
        Weapon.total_weapons += 1

class Soldier:
    def __init__(self,name,rank,weapon):
        self.name = name
        self.rank = rank
        self.weapon = weapon

    def __str__(self):
        return f'name: {self.name} rank: {self.rank} weapon: {self.weapon.name}'



class Unit:
    def __init__(self,unit_name,commander,soldiers):
        self.unit_name = unit_name
        self.commander = commander
        self.soldiers = soldiers

    def __str__(self):
        return f'unit name:{self.unit_name}\n{Soldier.__str__(self.commander)}'



class StrikeOption(Weapon):
    def __init__(self,name,ammo):
        super.__init__(name,ammo)
        



w = Weapon("M16","8.6mm")
s = Soldier("dave","private",w)
s2 = Soldier("dave","private",w)
s3 = Soldier("moishi","private",w)

# print(s)
u = Unit("tank",s3,[s,s2])

print(u)



