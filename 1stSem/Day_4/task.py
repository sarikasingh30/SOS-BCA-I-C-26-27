# x=23
# if x%2!=1:
#     print("even")
# else:
#     print("Odd")

# Conditional Statements (contd.)
### Problem 10: Divisibility Test
# **Problem Statement:** Check if a number is divisible by another number.

# - **Sample Input:** 20, 4
# - **Sample Output:** Divisible

# a=12
# b=4
# if a%b==0:
#     print(f"{a} is divisible by {b}")
# else:
#     print(f"{a} is not divisible by {b}")

# if-elif-else 

# x=0
# if x>0:
#     print("Positive")
# elif x<0:
#     print("Negative")
# else:
#     print("Zero")
# print("bye")

# Nested If

# print("Hello")
# username="admn"
# password=1234
# if username=="admin":
#     if password==1234:
#         print("Welcome User!.")
#     else:
#         print("Wrong Password")
# else:
#     print("Wrong Credentials")
    
# print("Bye")


age=int(input("Enter your age: "))
# print(age, type(age))
if age>=18:
    val=input("Do you have VoterID?(y/n):")
    if val.lower()=="y":
        print("You are Eligible!")
    else:
        print("Please Apply for VoterID")
else:
    print("You are not eligible")