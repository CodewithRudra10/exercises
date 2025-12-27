# def func1(n=int(input("enter the number"))):
#     if(n==0):
#         return "false"
#     if(n>0):
#         return "true"
# print(func1())

# num1=int(input("enter the number"))
# num2=int(input("enter the number"))

# def func2(num1,num2):
#     if(num1==num2):
#         return "true"
#     else:
#         return "false"
    
# print(func2(num1,num2))

# lenofyear=356
# n=78

# def func3(n=int(input("enter the age"))):
#     if(n%lenofyear):
#         return "age is lenofyear : " \
    
# print(func3(n))



# t=60
# def func4(n=int(input("enter the minutes"))):
#     return n*t
# print(func4(t))


# def funcname(name=str(input("enter the name:"))):\
#     return "Hello"+  name
# print(funcname())

# a=int(input("enter the number"))
# if(a%2==0):
#     print("even number")
# else:
#     print("odd number")
    
# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n * factorial(n-1)   
# print(factorial(6))



# def reverse_string(s):
#     if not s:
#         return s
#     return reverse_string(s[1:])+ s[0]
# print(reverse_string("rudra"))


# def reverse_string(s):
#     if not s:
#         return s
#     return reverse_string(s[1:]) + s[0]

# print(reverse_string("recursion"))  

# def sum(s):
#     s=int(input("enter the number"))
#     if(s==0):
#         return 1
#     else:
#       return s.sum[s]
    
# print(sum())


# def print_down(n):
#     if(n<=0):
#         return "nothing"
#     else:
#         return n-1
# print(print_down(6))



# def sum_of_digits(n):
#     if(n==0):
#         return 0
#     else:
#         return n%10 + sum_of_digits(n//10)
    
# print(sum_of_digits(100))


# def print1toN(n):
#     if n == 0:
#         return
    
#     print1toN(n-1)        # first go all the way down
#     print(n, end=" ")     # then print while coming back up

# # Test
# print1toN(6)
# # Output: 1 2 3 4 5

# def back_to_n(n):
#     if n==0:
#         return 0
#     else:
#         print(n,end="")
#         back_to_n(n-1)
#         print(n,end="")
# back_to_n(5)def power(base, exp):
  
# def power(base, exp):
#     if exp == 0:
#         return 1                     # any number ^ 0 = 1
#     return base * power(base, exp-1)
# print(power(2,5))

def number(n):
    if n==0:
        return 1
    return 1 + number(n//10)
print(number(1000))



