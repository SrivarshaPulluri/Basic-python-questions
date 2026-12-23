#square
'''n=5
for i in range(n):
    for j in range(n):
        print("*",end=" ")

    print()

#hallow square
n=5
for i in range(n):
    for j in range(n):
        if i==0 or j==0 or i==n-1 or j==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")

    print()

#right angle triangle
n=5
for i in range(n):
    for j in range(i):
        print("*",end=" ")

    print()

#equalateral triangle
n=5
for r in range(n):
    for s in range(n-1-r):
        print(" ",end=" ")
    
    for c in range(r*2+1):
        print("*",end=" ")

    print()

#inverse equalateral triangle
n=5
for r in range(n):
    for s in range(r):
        print(" ",end=" ")

    for c in range((n*2)-1-(r+r)):
        print("*",end=" ")

    print()

#diamond
n=5
for r in range(n):
    for s in range(n-1-r):
        print(" ",end=" ")
    
    for c in range(r*2+1):
        print("*",end=" ")

    print()

for r in range(n):
    for s in range(r+1):
        print(" ",end=" ") 
    
    for c in range((n*2)-3-(r+r)):
        print("*",end=" ")

    print()
'''
#hallow equilateral triangle
n=5
for i in range(n):
    for s in range(n-1-i):
        print(" ",end=" ")

    for j in range(2*i+1):
        if i==n-1 or j==0 or j==2*i:
            print("*",end=" ")
        else:
            print(" ",end=" ")

    print()