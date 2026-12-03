#1
# numbers=[12,7,19,4,25]
# print(numbers[0])
# print(numbers[-1])

#2
# colors = ["red", "blue", "green", "yellow"]
# print(colors[2])

#3
# food= ["bread","rice","pasta","soup","salad"]
# print(food[-2])

#4
# num = [60,75,80,90]
# num[1] = 85
# print(num)

#5
# num = [3,6,9,12,15,18]
# print(num[0:3])

#6
# letter = ["a","b","c","d","e"]
# print(letter[2:])

#7
# num = [2,4,6,8,10,12,14]
# print(num[0: : 2])

#8
# letters = ["p","y","t","h","o"]
# print(letters[: : -1])

#9
# num = [5,10,15]
# num.append(20)
# print(num)

#10
# num = [1,2,3]
# num.extend([4,5])
# print(num)

#11
# num = [4,2,4,7,4,9]
# print(num.count(4))

#12
# num = [8,3,10,1,6]
# num.sort()
# print(num)

#13
# matrix = [
#     [11,12,13],
#     [21,22,23],
# ]
# print(matrix[1][0])

#14
list14=[[1, 2, 3],
        [4, 5, 6]]

for i in range(len(list14)):
    sum = 0
    for j in range(len(list14[i])):
        print(list14[i][j])
        sum += list14[i][j]
    print("Sum of row", i, ":", sum)
#15
# a=[
#     [1,2],
#     [3,4],
# ]
# b=[
#     [5,6],
#     [7,8],
# ]
# for i in range(len(a)):
#     for j in range(len(a[i])):
#        print(a[i][j] + b[i][j], end=" ") 
#     print()