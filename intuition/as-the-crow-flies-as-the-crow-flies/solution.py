import math
def distance(a, b):
    t=0
    for c_a,c_b in zip (a,b):
        t+=(c_a-c_b)**2
    return math.sqrt(t)
