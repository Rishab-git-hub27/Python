''' 50% discount on every 3rd item'''
t=0
price=0
N=int(input("enter the total  no. of items: "))
for i in range(1,N+1):
    price=float(input("enter the price of item; "))
    if i%3==0:
      price=(price*0.5)
    t=price+t
print (t)
      
         
