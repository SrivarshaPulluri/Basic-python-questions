#31.sum of all numbers divisible by 4
'''num=[14,24,36,72,81,97,96]
tot=0
for i in range(len(num)):
    if(num[i]%4 or num[i]%400):
        tot=tot+num[i]

print(tot)

#32.product of all numbers in a list
num=[3,2,5,1,4,6]
tot=1
for i in range(len(num)):
    tot=tot*num[i]

print(tot)

#33.count of numbers divisible by both 3 and 5
num=[3,5,10,15,20,25,30,27,35]
count=0
for i in range(len(num)):
    if num[i]%3==0 and num[i]%5==0:
        count=count+1

print(count)

#34.difference between the sum of even numbers and the sum of odd numbers in a list.
num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
even=0
odd=0
for i in range(len(num)):
    if i%2==0:
        even=even+num[i]
    else:
        odd=odd+num[i]

difference=even-odd
print(difference)

#35.Print all numbers between 1 and 100 that are divisible by 3 but not by 5.
for i in range(1,101):
    if i%3==0 and not i%5==0:
        print(i)

#36.Count how many numbers in a list are single-digit numbers.
num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
count=0
for i in range(len(num)):
    if num[i]<10:
        count=count+1

print(count)

#37.Find the sum of all positive numbers in a list
n=[1,-8,7,-9,4,5,-3]
tot=0
for i in range(len(n)):
    if n[i]>0:
        tot=tot+n[i]

print(tot)

#38.Find the sum of all negative numbers in a list
n=[1,-8,7,-9,4,5,-3]
tot=0
for i in range(len(n)):
    if n[i]<0:
        tot=tot+n[i]

print(tot)

#39.Print all elements at even indexes in a list.
num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
for i in range(len(num)):
    if i%2==0:
        print(num[i])

#40.find the avg of all the even numbers
num=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
tot=0
count=0
for i in range(len(num)):
    if num[i]%2==0:
        tot=tot+num[i]
        count=count+1

print("average is",tot//count)

#41.Check whether a given number is a perfect number.
n=int(input("enter a number"))
tot=0
for i in range(1,n):
    if n%i==0:
        tot=tot+i

if(n==tot):
    print("perfect number")
else:
    print("not a perfect number")

#42.Check whether a given number is a strong number.
n=145
new=n
tot=0
while n>0:
    rem=n%10
    fact=1
    for i in range(1,rem+1):
         fact=fact*i
    tot=tot+fact
    n=n//10

if new==tot:
     print("strong number")
else:
     print("not a strong number")

#43.Check whether a given number is a neon number.
n=int(input("enter a number"))
tot=0
squ=n*n
for i in range(len(str(squ))):
     rem=squ%10
     tot=tot+rem
     squ=squ//10

if n==tot:
     print("neon number")
else:
     print("not a neon number")

#44.Check whether a given number is a spy number.
n=1124
tot=0
prod=1
for i in range(len(str(n))):
     rem=n%10
     tot=tot+rem
     prod=prod*rem
     n=n//10

if tot==prod:
     print("spy number")
else:
     print("not a spy number")'''

#45.Find the product of the digits of a given number
n=132
prod=1
for i in range(len(str(n))):
    rem=n%10
    prod=prod*rem
    n=n//10

print(prod)