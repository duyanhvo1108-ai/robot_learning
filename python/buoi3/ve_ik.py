import math
import matplotlib.pyplot as plt
import numpy as np

l1 = 0.2
l2 = 0.15

def ik(x,y):
        r2 = x**2 + y**2
        c2 = (r2-l1**2-l2**2)/(2*l1*l2)
        if c2 <-1 or c2>1:
                print("ngoai tam")
                return None
        else:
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
                return t1a,t1b,t2a,t2b

def ve_tu_the(t1,t2,mau,ten):
	xk = l1*math.cos(t1)
	yk = l1*math.sin(t1)
	xe = xk + l2*math.cos(t1+t2)
	ye = yk + l2*math.sin(t1+t2)
	plt.plot([0,xk,xe], [0,yk,ye],"--s",color = mau, label = ten)

t1a, t1b, t2a, t2b = ik(0.3,0.1)
ve_tu_the(t1a,t2a,"red","nghiem1")
ve_tu_the(t1b,t2b,"green","nghiem2")
plt.plot(0.3,0.1,"r*",markersize=15,label ="dich p")
plt.title("tu the")
plt.xlabel("x(m)")
plt.ylabel("y(m)")
plt.grid(True)
plt.axis("equal")
plt.legend()
plt.show()
