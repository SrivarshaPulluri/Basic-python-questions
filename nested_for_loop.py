#1.Find the largest number in a list using nested for loops.
num=[10,60,40,30,80,90,20,70]
max=num[0]
for i in range(len(num)):
    for j in range(len(num)-1):
        if num[j]>max:
            max=num[j]

print(max)

#2.Find the smallest number in a list using nested for loops.
num=[100,60,40,30,80,90,10,20,70]
min=num[0]
for i in range(len(num)):
    for j in range(len(num)-1):
        if num[j]<min:
            min=num[j]

print(min)

#3.Find the second-largest number in a list.
num=[10,60,40,30,80,90,20,70]
max=num[0]
second=num[0]
for i in range(len(num)):
    for j in range(len(num)):
        if num[j]>max:
            second=max
            max=num[j]
        if num[j] > second and num[j] < max:
            second = num[j]

print(second)

#4.Find the second-smallest number in a list.
num=[100,60,40,30,80,90,10,20,70]
min=num[0]
second=num[0]
for i in range(len(num)):
    for j in range(len(num)):
        if num[j]<min:
            second=min
            min=num[j]
        if num[j]< second and num[j]>min:
            second = num[j]

print(second)
#5.Find duplicate elements in a list.
num=[1,3,1,5,3,2,7,4,5]
for i in range(len(num)):
    count=0
    for j in range(len(num)):
        if num[i]==num[j]:
            count=count+1

    if count>1:
        if num.index(num[i]) == i:
           print(num[i])
       
#6.Count the frequency of each element in a list.
num=[1,3,1,5,3,2,7,4,5]
for i in range(len(num)):
    count=0
    for j in range(len(num)):
        if num[i]==num[j]:
            count=count+1
    if num.index(num[i]) == i:
         print(num[i],"->",count)