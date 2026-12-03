# numbers = [10, 20, 30, 20]

# numbers.remove(20)

# print(numbers)
# 
# numbers = [10, 20, 30]

# numbers.append(40)

# print(numbers)

# numbers = [10, 20, 30, 40]
# last_value = numbers.pop()
# print(last_value)  
# print(numbers)   

# numbers = [20,30,40.5,50]
# numbers.pop(2)
# print(numbers)

# numbers = [10, 20, 30, 40]

# del numbers[1:4]

# print(numbers)

# numbers = [10, 20, 30,50,30,40]

# count = numbers.count(30)
# print(count)

# numbers = [10,20,50,30]
# numbers.sort()
# print(numbers)

# numbers = [10,20,50,30]
# index = numbers.index(50)
# print(index)

# numbers = [10,20,50,30]
# numbers.reverse()
# print(numbers)



# numbers = [10, 20,  [30,10], 40]
# newlist = numbers.copy()
# newlist[1] = 70
# newlist[2][0] = 50
# newlist[2] = 60
# print(numbers)
# print(newlist)

#1
# numbers = [10, 20, 30, 40,50]
# print(numbers[0])
# print(numbers[-1])

#2
# name = ["banana", "apple", "mango", "grapes","kiwi"]
# name[2] = "orange"
# print(name)

#3
# numbers = [10, 20, 30, 40,50]
# for number in numbers:
#     print(number)

#4
# numbers = [10, 20, [30, 40],50]
# numbers.append(60)
# print(numbers)
# numbers.insert(2, 25)
# print(numbers)
# numbers.extend([70, 80])
# print(numbers)

#5
# numbers = [10, 20, 30, 40,50]
# numbers.remove(30)
# print(numbers)
# numbers.pop(2)
# print(numbers)

#6
# numbers = [10, 20, 30, 40,50]
# print(20 in numbers)

#7
# numbers = [10, 20, 30, 40]
# print(len(numbers))  

#8
# numbers=[10,20,30,40,50,60,70,80,90,100]
# print(numbers[0:5])

#9
# numbers = [10, 20, 30, 40, 50, 60]
# print(numbers[0:6:2])

#10
# numbers = [10, 20, 30, 40, 50]
# print(numbers[::-1])

#11
# matrix = [
#     [1, 2, 3],  
#     [4, 5, 6],  
#     [7, 8, 9]  
# ]
# print(matrix[1][1])

#12
# matrix = [
#     [1, 2, 3],
#     [4, 5, 6],
#     [7, 8, 9]
# ]

# for i in range(len(matrix)):
#     for j in range(len(matrix[i])):
#         print(matrix[j][i], end=" ")
#     print() 

#13
# marks = [
#     [80, 75, 90],
#     [65, 85, 70],
#     [95, 90, 88]
# ]
# total = 0

# for mark in marks[0]:
#     total += mark

# print(total)

#14
# a=[
#     [10,20],
#     [30,40]
# ]
# b=[
#     [50,60],    
#     [70,80] 
# ]
# for i in range(len(a)):
#     for j in range(len(a[i])):
#         print(a[i][j] + b[i][j], end=" ")
#     print()