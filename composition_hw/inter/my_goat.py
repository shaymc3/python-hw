from goat import Goat
from beard import Beard
from legs import Legs
from tail import Tail

zanav = Tail(15)
zakan = Beard("blue")
legs = Legs([1,2,3,4])
taish = Goat(zakan,legs,zanav, 12,100)

zanav2 = Tail(5)
zakan2 = Beard("white")
legs2 = Legs([1,2,3,4])
taish2 = Goat(zakan2,legs2,zanav2, 11,250)

print(taish)
print(taish2)