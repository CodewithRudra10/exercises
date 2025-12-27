# def inc(n):
#     if(n==0):
#         return 1
#     else:
#         print(inc(n-1))
#         print(n, end =" ")
# print(inc(5))

# def back(n):
#     if(n==0):
#         return 0
#     print(n, end="")
#     back(n-1)
#     print(n, end="")
# print(back(4))

# def string(s):
#     if(s==0):
#         return 0
#     else:
#         return 1+ string(s[0,s-1])
# print(string("rudra"))


# def numbers(n):
#         if(n==0):
#          return 1
#         else:
#             print (numbers(n+1))
#             print(numbers, end=" ")
# print(numbers(5))


# # def reverse_string(s):
# #     # Base case: empty string or single char returns itself
#     if len(s) <= 1:
#         return s
#     # Recursive case: first char + reverse of the rest
#     return s[-1] + reverse_string(s[:-1])

# # Test with NexaAI
# result = reverse_string("NexaAI")
# print(f"Original: NexaAI")
# print(f"Reversed: {result}")  # Output: IAAxeN


# def print_name(n):
#     if(n==0):
#         return 1
#     else:
#         print("rudra")
#         print_name(n-1)
# print_name(4)


def numbers(n):
    if(n==0):
        return 1
    else:
        print(n)
        numbers(n-1)
        print(n, end=" ")
print(numbers(4))


# def factorial(n):
#     if(n==0):
#         return 1
#     else:
#         return n*(factorial(n-1))
# print(factorial(5))



# def print_subsets(s, current="", index=0):
#     # Base case: when we have processed all characters
#     if index == len(s):
#         print(f'"{current}"')   # or just print(current) if you don't want quotes
#         return
    
#     # Choice 1: Exclude the current character
#     print_subsets(s, current, index + 1)
    
#     # Choice 2: Include the current character
#     print_subsets(s, current + s[index], index + 1)

# # Driver code
# s = "abc"
# print("All subsets:")
# print_subsets(s)


# def gcd(a,b):
#     if b==0:
#         return a
#     else:
#         return(gcd( b, a%b ))
# print(gcd(12,9))


# def tower_of_hanoi(n, source, auxiliary, destination):
#     if n == 1:
#         print(f"Move disk 1 from {source} to {destination}")
#         return
    
#     # Step 1: Move n-1 disks from source to auxiliary
#     tower_of_hanoi(n-1, source, destination, auxiliary)
    
#     # Step 2: Move the largest disk to destination
#     print(f"Move disk {n} from {source} to {destination}")
    
#     # Step 3: Move n-1 disks from auxiliary to destination
#     tower_of_hanoi(n-1, auxiliary, source, destination)

# # Try it
# print("Solution for 3 disks:")
# tower_of_hanoi(3, 'A', 'B', 'C')


# def increasing(n):
#     if(n==0):
#         return 1
#     else:
#         print(increasing(n-1))
#         print(n)

# print(increasing(5))

# # Print 5 to 1 using recursion
# def print_decreasing(n):
#     if n == 0:
#         return
#     print(n)
#     print_decreasing(n-1)

# print("Decreasing:")
# print_decreasing(5)

# def countdown(n):
#     if(n==0):
#         return 1
#     else:
#         print(n)
#         countdown(n-1)
#         print("blast off")
# print(countdown(5))


# def numbers(n):
#     if(n==0):
#         return 1
#     else:
#         print(n)
#         print(n-1)
#         print(n, end=" ")
# print(numbers(5))


# def natural_numbers(n):
#     if(n==0):
#         return 1
#     else:
#         print(n)
#         print(n+n/len(n))

    
# print(natural_numbers(5))

# def print_subsets(s, current="", index=0):
#     # Base case: when we reach the end of string
#     if index == len(s):
#         print(f'"{current}"')   # or just print(current)
#         return
    
#     # Two choices at every character:
    
#     # 1. INCLUDE the current character
#     print_subsets(s, current + s[index], index + 1)
    
#     # 2. EXCLUDE the current character
#     print_subsets(s, current, index + 1)

# # Call it
# print_subsets("abc")
