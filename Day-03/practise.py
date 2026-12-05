print("Practise the solution")
num1 , num2 , num3 = 10 , 20 , 30
print("number1 value",num1)
print("number2 value",num2)
print("number3 value",num3)
print("All variable refferences are:",id(num1), id(num2) , id(num3))


print("Swapping")
a , b = 20 , 30
print("before swapping")
print(a , b ,id(a) , id(b))
a , b = b , a
print(a , b , id(a) , id(b))


a=5
b=10
c=15

a , b = b , c
c = a

print (a , b , c)

print("-----------------------------")

a = 10
b = 3

print("numa =10,numb = 3:",a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)
print(a//b)
print(a**b)

print("---------------------------")

a = 20
b = 10

print(a==b)
print(a!=b)
print(a>b)
print(a<b)
print(a>=b)
print(a<=b)

print("---------------------")
age = 25

print(age > 18 and age < 60)
print(age < 18 and age > 60)
print(not(age >  18))
