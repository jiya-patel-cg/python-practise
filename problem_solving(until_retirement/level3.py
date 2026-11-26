#21
# n=int(input("Enter a number: "))
# count=0
# while n>0:
#     n=n//10
#     count+=1
# print(count)

##22
# n=int(input("Enter a number: "))
# sum=0
# while n>0:
#     digit=n%10
#     sum+=digit
#     n=n//10
# print(sum)

# ##23
# n=int(input("Enter a number: "))
# mul=1
# while n>0:
#     digit=n%10
#     mul*=digit
#     n=n//10
# print(mul)

##24
# n=int(input("Enter a number: "))
# reverse=0
# while n>0:
#     digit=n%10
#     reverse=reverse*10+digit
#     n=n//10
# print(reverse)

##25
# str=input("Enter a string: ")
# i=0
# j=len(str)-1
# flag=True
# while i<j:
#     if str[i]==str[j]:
#         i+=1
#         j-=1
#     else:
#         flag=False
#         break
# if flag:
#     print("Palindrome")
# else:
#     print("Not a Palindrome")


##26

# count=0
# for i in range(1,11):
#     for j in range(1,11):
    
#         if i%j==0:
#             count=count+1
# # print(count)
#             if count==2:
#                 print(f"{j} is a Prime number")
#                 break
#             else:  
#                 print(f"{j} is not a Prime number")
#                 # break