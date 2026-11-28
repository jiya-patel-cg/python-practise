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

# def fun(n):
#     if n == 1:
#         print(1)
#         return

#     fun(n - 1)
#     print(n)

# fun(4)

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
# print(power(3,3))

#11
# def count_digit(n):
#     if n<10:
#         return 1
#     return 1 + count_digit(n//10)
# print(count_digit(435))

12
def reverse_text(text):
    if len(text)<=0:
        return text
    return text[-1]+reverse_text(text[ : -1])
print(reverse_text("cat"))
# #13

def fibonacci(n):
    if n == 0:
        return 0
    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(5))

# count = 0
# def fun(n,count):
   
#     if n == count:
        
#         return
#     count+=1
#     print(count)
   
#     fun(n,count)
   

# fun(4,count)


# #14
# def max_digit(n):
#     if n ==0:
#         return 0
#     last_digit = n%10
#     match_digit =max_digit( n//10)
#     if last_digit>match_digit:
#        return last_digit
#     else:
#         return match_digit
# print(max_digit(0))

#15
# def mystery(n):
#     if n <= 1:
#         return n

#     return mystery(n - 1) + mystery(n - 2)
# print (mystery(4))
# print (mystery(0))
# print (mystery(1))
# print (mystery(2))

#16
# def factorial(n):
#     if n == 0:
#         return 1

#     return n * factorial(n - 1)
# print(factorial(0))

#17
# def stop_at_zero(n):
#     if n == 0:
#         return

#     stop_at_zero(n)

#18
#RecursionError
# 18
#RecursionError error will occur . when we call function too many time it will go deeper and deeper inside a function without
#  finishing that outer function and it will take more and more frames inside the functions.
