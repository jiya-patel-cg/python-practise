#1

# def show(n):
#     if n == 0:
#         print("Stop")
#         return

#     print(n)
#     show(n - 1)
#     print(n)

# show(2)

#2

# def total(n):
#     if n == 0:
#         return 0  # basecase

#     return n + total(n - 1)

#3
#def count(n):
    # if n == 0:
    #     return

    # count(n + 1)

#4
# def answer(n):
#     if n == 0:
#         return 0

#     n + answer(n - 1)

# print(answer(3))


# Q5
# def countdown(n):
#     if n<=0:
#         print("Stop")
#         return
#     print(n)
#     countdown(n-1)
# countdown(5)

#Q6

# def countup(n):
#     if n==5:
#         print("Stop")
#         return
#     print(n)
#     countup(n+1)
# countup(1)

#Q7
# add=0
# def sum(n):
#     if n==0:
#         return 
#     global add
#     add += n
#     sum(n-1)
# sum(5)
# print(add)


# #Q8
# def factorial(n):
#     if n==0:
#         return 1
#     return n*factorial(n-1)
# print(factorial(5))

# #Q9

# def sum_of_digits(n):
#     if n==0:
#         return 0
#     return n%10 + sum_of_digits(n//10)
# print(sum_of_digits(583))

#Q10
# def power(x,y):
#     if y <= 0:
#         return 1
#     return x * power(x,y-1)
# print(power(3,1))

#11

def sum_of_digits(n):
    if n==0:
        return 0
    return  sum_of_digits(n//10)
print(sum_of_digits(583))

#12