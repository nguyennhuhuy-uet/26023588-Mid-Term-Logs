x0,y0= map(float,input().split())
R= float(input())
x1,y1= map(float,input().split())
import math
kc= math.sqrt((x1-x0)**2+(y1-y0)**2)
a=f"{x1}:.2f"
b=f"{y1}:.2f
#if R>kc: print("A(x1,y1) nam ngoai duong tron")
#elif R==kc: print("A([x1],[y1]) nam tren duong tron")
#else: print("A([x1],[y1]) nam ngoai duong tron")
print(a,b)