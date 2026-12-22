#1.Find the largest number in a list using nested for loops.
'''num=[10,60,40,30,80,90,20,70]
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

#7.Print all pairs of elements in a list.
num=[10,20,30,40]
for i in range(len(num)):
    for j in range(len(num)):
        if num[i]!=num[j]:
           print(num[i],num[j])

#8.Find all pairs whose sum is equal to a given number
num = [2, 4, 6, 8, 10]
target = 12
for i in range(len(num)):
    for j in range(len(num)):
        if num[i]+num[j]==target:
            if num[i]<num[j]:
                print(num[i],num[j])

#9.Find all pairs whose product is equal to a given number
num = [2, 3, 4, 5, 6, 8]
target = 24
for i in range(len(num)):
    for j in range(len(num)):
        if num[i]*num[j]==target:
            if num[i]<num[j]:
              print(num[i],num[j])

#10.Check whether all elements in a list are unique
num = [2,4,3, 4, 5, 6, 8]
unique=True
for i in range(len(num)):
    for j in range(len(num)):
        if num[i]==num[j] and i!=j:
            unique=False

if unique:
  print("unique")
else:
    print("not unique")
        
#11.Find common elements between two lists.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
for i in range(len(list1)):
    for j in range(len(list1)):
      if list1[i]==list2[j]:
        print(list1[i])

#12.Find elements that are present in the first list but not in the second list.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
for i in range(len(list1)):
    found=False

    for j in range(len(list1)):
        if list1[i]==list2[j]:
            found=True

    if not found:
        print(list1[i])   

#13.Find elements that are present in the second list but not in the first list.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
for j in range(len(list2)):
    found=False

    for i in range(len(list1)):
        if list2[j]==list1[i]:
            found=True

    if not found:
        print(list2[j])   

#14.find duplicate elements between two different lists 
list1=[10,30,40,60,90]
list2=[20,30,60,80,70] 
for i in range(len(list1)):
    for j in range(len(list2)):
        if list1[i]==list2[j]:
            print(list1[i])

#15.Merge two lists without duplicate elements.
list1 = [10, 30, 40, 60, 90]
list2 = [20, 30, 60, 80, 70]

list3 = list1 + list2
new = []

for i in range(len(list3)):
    found = False

    for j in range(len(new)):
        if list3[i] == new[j]:
            found = True

    if not found:
        new.append(list3[i])

print(new)

#16.Compare two lists and check whether they contain the same elements.
list1=[10,30,40,60,90]
list2=[10,30,60,40,90] 
for i in range(len(list1)):
    for j in range(len(list2)):
        continue
    
if list1[i]==list2[j]:
    print("similar")
else:
    print("not similar")

#17.Find the common elements among three lists.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
list3 = [40,90,80,100]
for i in range(len(list1)):
    for j in range(len(list2)):
        for k in range(len(list3)):
            if list1[i]==list2[j] and list1[i]==list3[k]:
                print(list1[i])

#18.Find all combinations of two elements from a list whose sum is even.
list=[1,2,3,4,5,6,7,8,9,10]
for i in range(len(list)):
    for j in range(len(list)):
        if (list[i]+list[j])%2==0 and  list.index(list[i])==i:
            print(list[i],list[j])

#19.Find all pairs of numbers where the first number is divisible by the second number.
num = [2, 3, 4, 6, 8, 10]
for i in range(len(num)):
    for j in range(len(num)-1):
        if i>j and num[i]%num[j]==0:
            print(num[i],num[j])

#20.Find the maximum difference between any two elements in a list.
list=[30,10,40,70,90,20,50]
max=0
min=list[0]
for i in range(len(list)):
    for j in range(len(list)-1):
        if list[i]>max:
            max=list[i]

        if list[i]<min:
            min=list[i]
print("difference =",max-min)

#21.Sort a list in ascending order using nested for loops without using sort() or sorted().
list=[30,10,40,70,90,20,50]  
for i in range(len(list)):
    for j in range(len(list)):
        if list[i]<list[j]:
            temp=list[i]
            list[i]=list[j]
            list[j]=temp

print(list)    

#22.Sort a list in decending order using nested for loops without using sort() or sorted().
list=[30,10,40,70,90,20,50]  
for i in range(len(list)):
    for j in range(len(list)):
        if list[i]>list[j]:
            temp=list[i]
            list[i]=list[j]
            list[j]=temp

print(list)  

#23.Find all triplets in a list whose sum equals a given number.
num=[1,2,3,4,5,6,7,8,9,10]
target=12
for i in range(len(num)):
    for j in range(i+1,len(num)):
        for k in range(j+1,len(num)):
            if num[i]+num[j]+num[k]==target:
                print(num[i],num[j],num[k])

#24.Find all triplets in a list whose product equals a given number.
num=[1,2,3,4,5,6,7,8,9,10]
target=24
for i in range(len(num)):
    for j in range(i+1,len(num)):
        for k in range(j+1,len(num)):
            if num[i]*num[j]*num[k]==target:
                print(num[i],num[j],num[k])'''

#25.Find the element that occurs the maximum number of times in a list.
num=[10,30,50,10,20,80,10]
for i in range(len(num)):
    count=0
    for j in range(len(num)):
      if num[i]==num[j]:
        count=count+1
    if num.index(num[i])==i :
       print(num[i],"->",count)
