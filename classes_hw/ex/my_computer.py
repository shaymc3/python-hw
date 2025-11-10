from ex.comuter import Computer
from ex.disk import Disk

disc_a = Disk(1000,500,102)
disc_b = Disk(1520,100,200)

my_new_comp = Computer("s","Black",250,[disc_a,disc_b])


print(my_new_comp.discs[1].free_space())
# disc_b.used_capacity = 9055
#my_new_comp.discs[1].used_capacity = 500
print(my_new_comp.discs[1].free_space())