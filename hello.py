print("Hello, World!")

# total = 0
# def add_to_total(x):
#     global total
#     total += x
#     return total

# print(add_to_total(5))
# print(add_to_total(5))


# import random
# roll = random.randint(1, 6)

# print(roll + roll) # always even
# print(random.randint(1, 6) + random.randint(1, 6))


# marks = [72, 58, 64]
# backup = marks
# marks.append(39)
# print(backup)



# def factorial(n):
#     result = 1
#     for i in range(1, n + 1):
#         result *= i # update a variable
#     return result
# print(factorial(5))



def factorial(n):
    result = 1
    if n > 1:
        print("Calculating factorial of", n)    
    else :result = n * factorial(n - 1) 
    return result
print(factorial(5))