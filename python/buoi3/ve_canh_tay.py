import math
import matplotlib.pyplot as plt

l1 = 0.2
l2 = 0.15

def fk(theta1,theta2):
	t1 = math.radians(theta1)
	t2 = math.radians(theta2)
	x = l1*math.cos(t1)+l2*math.cos(t1+t2)
	y= l1*math.sin(t1)+l2*math.sin(t1+t2)
	return x,y

def khuy(theta1,theta2):
	t1 = math.radians(theta1)
	xk = l1*math.cos(t1)
	yk = l1*math.sin(t1)
	return xk, yk

tu_the = [(30,45),(90,0),(0,90)]

for theta1, theta2 in tu_the:
	xk,yk = khuy(theta1,theta2)
	x,y = fk(theta1,theta2)
	plt.plot([0,xk,x],[0,yk,y],"-o")

plt.title("canh tay robot 3 tu the")
plt.xlabel("x(m)")
plt.ylabel("y(m)")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.show()

