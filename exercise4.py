# def numbers(n):
#     if(n==0):
#         return 1
#     else:
#         print(n)
#         print(numbers(n-1))
#         print(n)
# print(numbers(4))


# def restoreIpAddresses(s):
#     result = []
    
#     def backtrack(start, path, parts):
#         # Base case: valid IP
#         if parts == 4 and start == len(s):
#             result.append('.'.join(path))
#             return
        
#         # Base case: invalid
#         if parts == 4 or start == len(s):
#             return
        
#         # Try 1, 2, or 3 digit segments
#         for length in range(1, 4):
#             if start + length > len(s):
#                 break
                
#             segment = s[start : start + length]
            
#             # Check validity
#             if (len(segment) > 1 and segment[0] == '0') or int(segment) > 255:
#                 continue  # invalid: leading zero or too big
                
#             # Choose
#             path.append(segment)
#             # Explore
#             backtrack(start + length, path, parts + 1)
#             # Unchoose (backtrack)
#             path.pop()
    
#     backtrack(0, [], 0)
#     return result
# print(restoreIpAddresses('0000'))


# def ip_address(s):
#     return[]

# def backtrack(start,path,parts):
#     if start==0 or parts>255:
#         return "valid address"
#     if parts==4:
#         return[]
    


# import random

# fortunes=[
# "I'm going to crush recursion problems",
# "sleep in peace wake in joy",
# "always celebrate small wins",
# "founders vibe : NexaAi",
# "smaller steps bigger wins",
# ]
# print("my study fortune")
# print(random.choice(fortunes))


# print("hey champ what's up")
# message=str(input("enter your message:"))
# if (message=="Today Is My Exam"):
#     print("best of luck for your exams")
# elif message=="i am tired now":
#     print("Ok, Take 10 Min Break")
# elif message=="I have done" or "I Finished":
#     print("hey good job ; Buddy")

# else:
#     print("study well for your upcoming exams")




# receipt generator



# while True:
#     prices={
#         "biscuit": 20,
#         "oil": 175,
#         "salt": 35,
#         "milk": 40,


#     }

#     try:
#         user_input=input("enter the items:")
#         if user_input==quit:
#             print("you didn't enter anything")
#             break
#         if  not user_input:
#             print("item is unavailable:")
#             total=0
#             print("/nYour bill")
            
#     except:
#         print("something went wrong")


while True:
    # Store items and prices
    prices = {
        "biscuit": 20,
        "oil": 175,
        "salt": 35,
        "toothpaste": 75
    }
    
    print("\n📋 Available items:")
    for item, price in prices.items():
        print(f"   {item.capitalize():10} → ₹{price}")
    
    print("\nEnter items separated by comma (e.g., biscuit, oil)")
    print("Type 'quit' to exit")
    
    try:
        user_input = input("\n🛒 Your items: ").strip().lower()
        
        if user_input == "quit":
            print("\nThank you for shopping with us! Come again soon! 😊🛍️")
            break
        
        if not user_input:  # Empty input
            print("⚠️  Oops! You didn't enter anything. Try again!")
            continue
        
        # Split into list
        selected_items = [item.strip() for item in user_input.split(",")]
        
        total = 0
        print("\n🧾 Your Bill:")
        print("-" * 25)
        
        all_valid = True
        for item in selected_items:
            if item in prices:
                print(f"{item.capitalize():12} → ₹{prices[item]}")
                total += prices[item]
            else:
                print(f"❌ {item.capitalize()} → Not available!")
                all_valid = False
        
        print("-" * 25)
        if all_valid and selected_items:
            print(f"💰 Total Amount:    ₹{total}")
            print("✅ Thanks for shopping with us!")
        elif not all_valid:
            print("😅 Some items were not found. Please check spelling and try again!")
            
    except Exception as e:
        # This catches any unexpected error (super safe net!)
        print(f"\n⚠️  Something went wrong: {e}")
        print("Don't worry, let's try again!\n")        