import math
import matplotlib.pyplot as plt
import numpy as np

l1 = 0.2
l2 = 0.15
def ve_canh_tay(t1_do,t2_do):
	t1=math.radians(t1_do)
	t2 = math.radians(t2_do)
	xk = l1*math.cos(t1)
	yk = l1*math.sin(t1)
	xe = xk +l2*math.cos(t2+t1)
	ye = yk +l2*math.sin(t2+t1)
	plt.plot([0,xk,xe],[0,yk,ye],"-o",color="gray",alpha = 0.5)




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

def ve_tron(xc,yc,R):
	phi = np.linspace(0,2*np.pi,50)
	x = xc + R*np.cos(phi)
	y = yc + R*np.sin(phi)
	return x,y
x,y = ve_tron(0.2,0.1,0.06)

goc1= []
goc2 = []
for i in range(len(x)):
	kq = ik(x[i],y[i])
	if kq is None:
		print("Diem ",i,"nam ngoai tam")
	else:
		t1a,t1b,t2a,t2b = kq
		goc1.append(math.degrees(t1a))
		goc2.append(math.degrees(t2a))

for i in  range(0,len(goc1),5):
	ve_canh_tay(goc1[i],goc2[i])


print("so goc: ",len(goc1))
print("5 goc theta1 dau: ", goc1[:5])
print("5 goc theta2 dau: ",goc2[:5])


plt.plot(x,y,"--o")
print("So diem: ",len(x))
plt.xlabel("x(m)")
plt.ylabel("y(m)")
plt.axis("equal")
plt.grid(True)
plt.legend()

plt.show()

