#1
# for i in range(1,4):
#     for j in range(1,4):
#         print(i,j)

# #2
# num = int(input("Enter a number: "))
# for i in range(1,11):
#     print( f"{num} x {i} = {num*i}")

#3
# for row in range(3):
#     for column in range(4):
#         print("*", end="")
#     print()

#4
# for row in range(2):
#     for column in range(3):
#        print(row,column)

#5
# num = int(input("Enter a number: "))
# for row in range(1, num + 1):
#     for column in range(1, num + 1):
#         print(column, end="")
#     print()

#6
# num = int(input("Enter a number: "))
# for row in range(num):
#     for column in range(1, num + 1):
#         print(column, end="")
#     print()

#7
# num = int(input("Enter a number: "))
# for i in range(1,num + 1):
#     for j in range(1, i + 1):
#         print(j, end="")
#     print()

#8
num = int(input("Enter a number: "))
for i in range(1,num + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()
