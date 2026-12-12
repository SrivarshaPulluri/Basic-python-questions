# 1.print numbers range 1-10
'''for i in range(1,11):
    print(i)
'''
#2.print even numbers range 1-50
'''for i in range(1,51):
    if i%2==0:
        print(i)
'''
#3.print odd numbers range 1-50
'''for i in range(1,51):
    if i%2!=0:
        print(i)
'''
#4.sum of numbers range 1-20
'''sum=0
for i in range(1,21):
    sum=sum+i

print("sum is",sum)
'''
#5.sum of even numbers range 1-100
'''sum=0
for i in range(1,101):
    if(i%2==0):
      sum=sum+i

print(sum)
'''
#6.sum of odd numbers range 1-100
'''sum=0
for i in range(1,101):
    if(i%2!=0):
      sum=sum+i

print(sum)
'''
#7.count of divisible by 5
'''
list=[1,3,5,7,9,10,21,15,25,6,30]
count=0
for i in range(len(list)):
    if(list[i]%5==0):
      count=count+1

print(count)
'''
#8.count of positive numbers
'''list=[-1,6,9,-4,7,-8,3,2,-10,11]
count=0
for i in range(len(list)):
    if list[i]>0:
        count=count+1

print(count)
'''
#9.count of negative numbers
'''list=[-1,6,9,-4,7,-8,3,2,-10,11]
count=0
for i in range(len(list)):
    if list[i]<0:
        count=count+1

print(count)
'''
#10.reverse using index
'''lis=[5,10,15,20,25,30]
for i in range(len(lis)-1,-1,-1):
    print(lis[i])
'''

#11.largest number in a list
'''list=[10,30,50,80,20,40,70]
max=0
for i in range(len(list)):
    if max<list[i]:
        max=list[i]

print(max)
'''
#12. smallest number in a list
'''list=[90,30,50,80,20,10,40,70]
min=max(list)
for i in range(len(list)):
    if list[i]<min:
      min=list[i]

print(min)
'''
#13.average of numbers in a list
'''list=[1,2,3,4,5]
sum=0
count=0
for i in range(len(list)):
   sum=sum+list[i]
   count=count+1

print("avg is",sum/count)
'''
#14.count of even and odd in a list
'''even=0
odd=0
list=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
for i in range(len(list)):
    if list[i]%2==0:
        even=even+1
    else:
        odd=odd+1

print("even count is",even)
print("odd count is",odd)
'''
#15.sum of numbers divible by 3 and 5
list=[5,10,15,20,30,25]
sum=0
for i in range(len(list)):
    if list[i]%3==0 and list[i]%5==0:
        sum=sum+list[i]

print(sum)