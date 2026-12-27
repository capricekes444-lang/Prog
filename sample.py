'''
#Add two numbers
import keyword
print(keyword.kwlist)

# Integer inputs
a=int(input("Enter the value of a "))

b=int(input("Enter the value of b "))

c=a+b

print("c value is = ",c)

#float inputs
# Integer inputs
a=float(input("Enter the value of a "))

b=float(input("Enter the value of b "))

c=a+b

print("c value is = ",c)


#string
name=input("Enter your name")
city=input("Enter your city ")
print("My name is ",name,"My City is ",city)

P=float(input("Enter the value of P"))
N=float(input("Enter the number of years"))
R=float(input("Enter the rate of intrest"))
SI= (P*N*R) / 100
print("Simple intrest is =",SI)


mark1=int(input("Enter mark 1"))
mark2=int(input("Enter mark 2"))
mark3=int(input("Enter mark 3"))
mark4=int(input("Enter mark 4"))
mark5=int(input("Enter mark 5"))

FM=(mark1+mark2+mark3+mark4+mark5) 
print("The final total =",FM)

AVG= FM / 5
print("The average =",AVG)


# Interchanging (swapping) of two numbers
a=int(input("Enter a number for a"))
b=int(input("Enter a number for b"))
print("a is =", a, "b is =", b)
a, b=b, a
print("a is =", a, "b is =", b)

#Operators
#Arithmetic operators
a=int(input("Enter a number for a"))
b=int(input("Enter a number for b"))

print(f"{a} + {b} = {a+b}")
print(f"{a} - {b} = {a-b}")
print(f"{a} / {b} = {a/b}")
print(f"{a} * {b} = {a*b}")
print(f"{a} // {b} = {a//b}")
print(f"{a} % {b} = {a%b}")
print(f"{a} ** {b} = {a**b}")

#Symbols
b=int(input("Enter a value for b"))
a=int(input("Enter a value for a"))
c=int(input("Enter a value for c"))

Root=((b**2) - 4*a*c) / 2*a

print("Root is =", Root)

#Relational operator
a=int(input("Enter a number for a"))
b=int(input("Enter a number for b"))

print(f"{a} > {b} = {a>b}")
print(f"{a} < {b} = {a<b}")
print(f"{a} >= {b} = {a>=b}")
print(f"{a} <= {b} = {a<=b}")
print(f"{a} == {b} = {a==b}")
print(f"{a} != {b} = {a!=b}")

a==10 (checking)
a=10 (saying)

'''
a=int(input("Enter a number for a"))
b=int(input("Enter a number for b"))
c=int(input("Enter a number for c"))

R1=(a>b) and (a>c)
R2=(a>b) or (a>c)

print("R1 is =",R1, "R2 is =", R2)