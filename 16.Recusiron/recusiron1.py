#1
# def sum_of_digit(n):
#     n = n//10
#     if n<10:
#         return n
#     return (n%10) + sum_of_digit(n//10)
# print(sum_of_digit(583246))

#2
def reverse_number(n):
    if n ==0:
        return n 
    num = n%10
    print(num,end="")
    n = n//10
    reverse_number(n)
reverse_number(4327)
