#1.even_or_odd
def even_or_odd(n):
    if n%2==0:
        return f"{n} is even"
    else:
        return f"{n} is odd"
    
result=even_or_odd(10)
print(result)

#2.Write a function to check whether a number is positive, negative or zero.
def positiveOrnegative(n):
    if n>0:
        return f"{n} is a positive number"
    elif n<0:
        return f"{n} is a negative number"
    else:
        return f"{n} is a zero"
    
print(positiveOrnegative(10))

#3.Write a function to find the largest of two numbers.
def largest(a,b):
    if a>b:
        return f"{a} is greater"
    else:
        return f"{b} is greater"
    
print(largest(50,10))

#4.Write a function to find the largest of three numbers.
def biggest(a,b,c):
    if a>b and a>c:
       return f"{a} is greater"
    elif b>c:
        return f"{b} is greater"
    else:
        return f"{c} is greater"
    
print(biggest(20,90,10))

#5.Write a function to check whether a person is eligible to vote
def vote(age):
    if age>=18:
        return "you can vote"
    else:
        return "you can't vote"
    
print(vote(17))

#6.Write a function to check whether a given year is a leap year
def leap_year(year):
    if year%4==0 or year%400==0:
        return f"{year} is a leap year"
    else:
        return f"{year} is not a leap year"
    
print(leap_year(2005))

#7.Write a function to check whether a character is a vowel or consonant.
def vowelOrconsonant(c):
    if c=="a" or c=="e" or c=="i" or c=="o" or c=="u":
        return f"{c} is a vowel"
    else:
        return f"{c} is not a vowel"
    
print(vowelOrconsonant("a"))

#8.Write a function to check whether a given number is divisible by both 5 and 11.
def divisible(num):
    if num%5==0 and num%11==0:
        return f"{num} is divisible"
    else:
        return f"{num} is not divisible"
    
print(divisible(50))

#9.Write a function to find the sum of digits of a number
def sumofdigits(n):
    sum=0
    for i in range(n):
        rem=n%10
        sum=sum+rem
        n=n//10
    return sum

print(sumofdigits(123))

#10.Write a function to reverse a given number.
def reverse(n):
    rev=0
    while n>0:
        rem=n%10
        rev=rev*10+rem
        n=n//10
    
    return rev

print(reverse(123))

#11.Write a function to count the number of digits in a number.
def noOfdigits(n):
    c=0
    while n>0:
       n=n//10
       c=c+1
    return c

print(noOfdigits(1234))

#12.Write a function to check whether a number is a palindrome.
def palindrome(n):
    original=n
    rev=0
    while n>0:
        rem=n%10
        rev=rev*10+rem
        n=n//10

    if rev==original:
        return "palindrome"
    else:
        return "not a palindrome"
    
print(palindrome(122))
    
#13.Write a function to check whether a number is prime.
def prime(n):
    count=0
    for i in range(1,n+1):
        if n%i==0:
            count=count+1

    if count>2:
        return "not a prime number"
    else:
        return "prime number"
    
print(prime(12))
 
#14.Write a function to print all prime numbers between 1 and N.
def prime_num(n):
    for i in range(2,n+1):
        count=0

        for j in range(1,i+1):
            if i%j==0:
                count=count+1

        if count==2:
            print(i,end=" ")

prime_num(20)

#15.Write a function to find the factorial of a number.
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact

print(factorial(5))

#16.Write a function to generate the Fibonacci series up to N terms.
def fibonacci(n):
    a=0
    b=1
    for i in range(n):
        print(a,end=" ")
        c=a+b
        a=b
        b=c

print(fibonacci(5))
#17.Write a function to check whether a number is an Armstrong number
def armstrong(n):
    new=n
    tot=0
    while n>0:
        rem=n%10
        tot=tot+rem**3
        n=n//10
    
    if new==tot:
        return "armstrong"
    else:
        return "not an armstrong"
    
print(armstrong(153))


#18.write a function to find the strong number
def Strong(n):
    new = n
    tot = 0

    while n > 0:
        rem = n % 10
        fact = 1

        for i in range(1, rem+1):
            fact = fact * i

        tot = tot + fact
        n = n // 10

    if tot == new:
        return "strong number"
    else:
        return "not a strong number"

print(Strong(145))

#19.Write a function to check whether a number is a Perfect number.
def perfect(n):
    tot=0
    for i in range(1,n):
        if n%i==0:
            tot=tot+i
    if n==tot:
        return "perfect number"
    else:
        return "not a perfect number"

print(perfect(6))


#20.write a function to find the neon number
def neon(n):
    squ=n*n
    tot=0
    for i in range(len(str(squ))):
        rem=squ%10
        tot=tot+rem
        squ=squ//10
    
    if tot==n:
        return "neon number"
    else:
        return "not a neon number"
    
print(neon(9))

#21.Write a function to check whether a number is a Spy number.
def spy(n):
    tot=0
    prod=1
    for i in range(len(str(n))):
        rem=n%10
        tot=tot+rem
        prod=prod*rem
        n=n//10
    if tot==prod:
        return "spy number"
    else:
        return " not a spy number"
    
print(spy(1234))

#22.Write a function to find the GCD of two numbers.
def gcd(a,b):
    gcd=0
    if a<b:
        res=a
    else:
        res=b
    for i in range(1,res+1):
        if a%i==0 and b%i==0:
            gcd=i
    return gcd

print(gcd(12,16))