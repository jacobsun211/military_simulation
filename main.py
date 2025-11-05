from modules.Unit import Unit
from modules.Weapon import Weapon
from modules.Soldier import Soldier


w = Weapon("M16","8.6mm")
s = Soldier("dave","private",w)
s2 = Soldier("dave","private",w)
s3 = Soldier("moishi","private",w)

print(s)
u = Unit("tank",s3,[s,s2])

print(u)