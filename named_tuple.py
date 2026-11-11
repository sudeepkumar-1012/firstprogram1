from collections import namedtuple
point = namedtuple("point",["x","y"])
p = point(10,20)
print(p.x , p.y)
print(p)