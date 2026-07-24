 # 5,-10,15,-20,25
n=int(input("enter value:"))
a = 0
for i in range(n):
    a = (a + 5) * (-1) ** i
    print(a)

    a=a*(-1)**i    
    