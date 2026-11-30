import math
import matplotlib.pyplot as plt


l1 = 0.2
l2 = 0.15

def fk(theta1,theta2):
	t1 = math.radians(theta1)
	t2 = math.radians(theta2)
	x = l1*math.cos(t1)+l2*math.cos(t1+t2)
	y = l1*math.sin(t1)+l2*math.sin(t1+t2)
	return x,y


xs = []
ys = []

for g in range(0,181,5):
	x,y = fk(g,45)
	xs.append(x)
	ys.append(y)

print("so diem: ",len(xs))

plt.plot(xs,ys,"b.-")
plt.title("quy dao dau cong tac (theta2  = 45)")
plt.xlabel("x(m)")
plt.ylabel("y(m)")
plt.axis("equal")
plt.grid(True)
plt.show()

