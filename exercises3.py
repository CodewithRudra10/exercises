# n=1
# def numbers(n):
#     if(n==0):
#         return 1
#     else:
#         print(n)
#         print(n+1)
        
# print(numbers(5))

# def natural_numbers(n):
#     if(n==0):
#         return 1
#     else:
#         print(n)
#         print(n+n/len(n))
# print(natural_numbers(5))


# def exponent(n):
#     if(n==0):
#         return 1
#     else:
#         print(n**2)
#         print(n)
# print(exponent(2))


# def subsets(s,current="", index=0):
#     if(index==len(s)):
#         print(current)
#     else:
#         subsets(s, current + s[index], index+1)
#         subsets(s,current,index+1)
# print(subsets("abcd"))



# class Solution:
#     def letterCombinations(self, digits: str):
#         if not digits:
#             return []
        
#         # Phone keypad mapping
#         mapping = {
#             '2': 'abc',
#             '3': 'def',
#             '4': 'ghi',
#             '5': 'jkl',
#             '6': 'mno',
#             '7': 'pqrs',
#             '8': 'tuv',
#             '9': 'wxyz'
#         }
        
#         result = []
        
#         def backtrack(index, path):
#             # Base case: if we've built a combination of full length
#             if index == len(digits):
#                 result.append(''.join(path))
#                 return
            
#             current_digit = digits[index]
#             letters = mapping[current_digit]
            
#             for letter in letters:
#                 # Choose
#                 path.append(letter)
#                 # Explore next digit
#                 backtrack(index + 1, path)
#                 # Unchoose (backtrack)
#                 path.pop()
        
#         backtrack(0, [])
#         return result 


def generate_parentheses(n):
    result=[]
    def backtrack(current_string, open_count, close_count):
        if len(current_string)==2 * n:
            result.append(current_string)
            return
        if open_count<n:
            backtrack(current_string + "(", open_count +1 , close_count)

            if close_count< open_count:
                backtrack(current_string + ")", open_count, close_count +1)

                backtrack("", 0 ,0)
                return result
                
print(generate_parentheses(1))
print(generate_parentheses(2))
print(generate_parentheses(3))



def myParentheses(n):  # Fixed name
    result = []
    
    def backtrack(current_string, open_count, close_count):
        # Base case: finished building
        if len(current_string) == 2 * n:
            result.append(current_string)
            return
        
        # Add '(' if we can (haven't used all n opens yet)
        if open_count < n:
            backtrack(current_string + "(", open_count + 1, close_count)
        
        # Add ')' only if it's valid (more opens than closes so far)
        if close_count < open_count:
            backtrack(current_string + ")", open_count, close_count + 1)
    
    # Start the backtracking!
    backtrack("", 0, 0)
    
    return result  # Return the full list

# Test it
print(myParentheses(1))  # → ['()']
print(myParentheses(2))  # → ['(())', '()()']
print(myParentheses(3))  # → 5 valid combinations