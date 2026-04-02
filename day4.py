
# Equal zero or not
a = int(input())
if a == 0:
    print("Zero")
else:
    print("Non Zero")    


#+ve Number or -ve Number

a = int(input())
if a > 0:
    print("+ve Number")
else:
    print("-ve Number")    


#Even or Odd 

a = int(input())
if  a%2==0:
    print("EVEN")
elif a%2!=0:
    print("ODD")    



#Eligible for vote

vote = int(input())
if vote >= 18:
    print("Eligible for vote")
else:
    print("Not Eligible")



#Divisible by 3

d = int(input())
if d%3 == 0: 
    print("Divisible by 3")
else:
    print("Not Divisible")    


# divisible by 3 & 5

a = int(input())
if a%3 == 0 and a%5 == 0:
    print("Number Divisible Both 3 & 5")
else:
    print("Not Divisible 3 & 5")    


#what is bigger value

num1 = int(input())
num2 = int(input())
if num1 > num2:
    print("Num1 is Bigger")
else:
    print("num2 is Bigger")    