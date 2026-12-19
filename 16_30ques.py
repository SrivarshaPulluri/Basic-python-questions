#16.second largest number in a list
num = [10, 25, 8, 45, 30, 15]
max=max(num)
second=0
for i in range(len(num)):
    if num[i]>second and num[i]<max:
        second=num[i]

print(second)

#17.count of numbers greater than 10 in a list
list=[6,10,18,4,13,7,19,1]
count=0
for i in range(len(list)):
    if list[i]>10:
        count=count+1

print(count)

<<<<<<< HEAD
#18.difference between largest and smalest number in a list
=======
#18.difference between largest and smmalest number in a list
>>>>>>> c6e4962837adee4f291f07119eede93bd9de1574
list=[20,40,60,80,10,30,50]
max=0
for i in range(len(list)):
    if list[i]>max:
        max=list[i]

print("max is",max)
min=max
for i in range(len(list)):
    if list[i]<min:
        min=list[i]

print("min is",min)
print('difference is',max-min)

#19.count no. of zeroes in list
list=[10,0,19,0,20,0,5,9,0]
count=0
for i in range(len(list)):
    if(list[i]==0):
        count=count+1

print(count)

#20.sum of squares of list
list=[2,4,6,10,15]
sum=0
for i in range(len(list)):
    sum=sum+list[i]**2

print(sum)

#21.prime or not
list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
for i in list:
    count=0
    for j in range(1,i+1):
      if(i%j==0):
        count=count+1
      
    if count==2:
      print(i,"is prime")
    else:
      print(i,"is not prime")

#22.factorial
num=5
fac=1
for i in range(1,num+1):
   fac=fac*i

print(fac)

#23.count the digits of a number
num=12345
count=0
for i in range(len(str(num))):
    num=int(num//10)
    count=count+1

print(count)

<<<<<<< HEAD
#24.sum of digits of a number
=======
#24.sum of digits of anumber
>>>>>>> c6e4962837adee4f291f07119eede93bd9de1574
num=2345
sum=0
for i in range(len(str(num))):
  rem=num%10
  sum=sum+rem
  num=num//10

print(sum)
 
#25.reverse using arithematic operator
num=456
r=0
for i in range(len(str(num))):
    rev=num%10
    r=r*10+rev
    num=num//10

print(r)

 #26.palindrome
str="mam"
rev=''
for i in range(len(str)-1,-1,-1):
    rev=rev+str[i]
    
if str==rev:
    print("palindrome")
else:
    print("not a palindrome")
   
#27.armstrong number
<<<<<<< HEAD

=======
>>>>>>> c6e4962837adee4f291f07119eede93bd9de1574
num=153
n=num
sum=0
for i in range(len(str(num))):
    last=num%10
    sum=sum+last**3
    num=num//10
if(sum==n):
    print(n,"is armstrong number")
else:
    print(n,"is not a armstrong number")
    
#28.mutiplication table
num=5
for i in range(1,11):
  print(num,"*",i,"=",num*i)
<<<<<<< HEAD

=======
  
>>>>>>> c6e4962837adee4f291f07119eede93bd9de1574
#29.GCD
n1=12
n2=18
gcd=0
for i in range(1,min(n1,n2)+1):
    if(n1%i==0 and n2%i==0):
       gcd=i

print(gcd)

#30.sum of all numbers in a list that are divisible by 2 or 7 but not by both
list=[13,27,28,21,87,52]
sum=0
for i in range(len(list)):
    if (list[i]%2==0 or list[i]%7==0) and not (list[i]%2==0 and list[i]%7==0):
       sum=sum+list[i]
       
print(sum)
<<<<<<< HEAD

=======
    
>>>>>>> c6e4962837adee4f291f07119eede93bd9de1574
