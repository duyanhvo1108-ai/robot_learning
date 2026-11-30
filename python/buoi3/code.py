import math
l1 = 0.2
l2 = 0.15
x = 0.3
y=  0.1


r2 = x**2 + y**2
c2 = (r2-l1**2-l2**2)/(2*l1*l2)
t2a = math.acos(c2)
t2b = -t2a
A =  math.atan2(y,x)
y0 = l2*math.sin(t2a)
x0 = l2*math.cos(t2a) + l1
B = math.atan2(y0,x0)
t1a = A - B
A2 =  math.atan2(y,x)
y02 = l2*math.sin(t2b) 
x02 = l2*math.cos(t2b)+l1
B2 = math.atan2(y02,x02)
t1b = A2-B2

print("gia tri: " ,math.degrees(t1a), math.degrees(t2a))
print("gia tri: ", math.degrees(t1b), math.degrees(t2b))
