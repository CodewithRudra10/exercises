# import time
# current_hour=int(time.strftime('%H'))

# print(f"Current Time:{time.strftime('%H:%M:%S')}")
# print(f"Hour:{current_hour}")

# if current_hour<12:
#     print("good evening")
# elif current_hour<12:
#     print("good morning")
# elif current_hour ==12:
#     print("good afternoon")
# else:
#     print("good night")



# quiz game



question1=(
    "who was the first prime minister of india",
    
)
question2=(
    "who invented python",
)
question3=(
    "who is known as father of computer",
)
question4=(
    "who is known as the father of physics",
)

answer1=("jawaharlal nehru")
answer2=("guido van roussum")
answer3=("charles babbage")
answer4=("issac newton")

score=0

print(question1)
n=input("enter the answer:")
if n==answer1:
    print("correct answer")
    score+=1
else:
    print("wrong answer")


print(question2)
a=input("enter the answer:")
if a==answer2:
    print("correct answer")
    score+=1
else:
    print("wrong answer")


print(question3)
b=input("enter the answer:")
if b==answer3:
    print("correct answer")
    score+=1
else:
    print("wrong answer")

print(question4)
c=input("enter the answer:")
if c==answer4:
    print("correct answer")
    score+=1
else:
    print("wrong answer")


if score>4:
    print("perfect score")
elif score<4:
    print("good try")
elif score>=2:
    print("try again next time")

    