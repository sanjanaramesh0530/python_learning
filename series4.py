from builtins import print

#24,99,224,399....
n=int(input("enter value:"))
a=24
for i in range(1,n):
    a=a+25*(2*i+1)
    print(a)