import math
l1 = 0.2
l2 = 0.15
x = 0.3
y=  0.1

def fk1(t1a,t2a):
	xa = l1*math.cos(t1a)+l2*math.cos(t1a+t2a)
	ya = l1*math.sin(t1a)+l2*math.sin(t1a+t2a)
	return xa,ya
def fk2(t1b,t2b):
	xb = l1*math.cos(t1b)+l2*math.cos(t1b+t2b)
	yb = l1*math.sin(t1b)+l2*math.sin(t1b+t2b)
	return xb,yb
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
t1a,t1b,t2a,t2b = ik(x,y)
xa,ya= fk1 (t1a,t2a)
xb,yb = fk2 (t1b,t2b)
print("gia tri:",xa,ya)
print("gia tri: " ,math.degrees(t1a), math.degrees(t2a))
print("gia tri: ",xb,yb)
print("gia tri: ", math.degrees(t1b), math.degrees(t2b))





