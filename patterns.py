###################SQUARE TRIANGLE
#  n=5
# for i in range(n):
#     for j in range(n):
#         print("*",end="")
#     print()
############ RIGHT ANGLE
# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end="")
#     print()
##################INVERTED RIGHT ANGLE
# n=5
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*", end="")
#     print()
#####################DIAMOND PATTERN
#n = 5

# Upper part
# for i in range(n):
#     for j in range(n-i-1):
#         print(" ", end="")
#     for j in range(2*i+1):
#         print("*", end="")
#     print()

# Lower part
# for i in range(n-2, -1, -1):
#     for j in range(n-i-1):
#         print(" ", end="")
#     for j in range(2*i+1):
#         print("*", end="")
#     print()
##############ARMSTRONG NUMBER
# num=int(input("enter a number:"))
# original=num
# sum = 0

# while num > 0:
#     digit = num % 10
#     sum = sum + digit ** 3
#     num = num // 10

# if sum == original:
#     print("Armstrong Number")
# else:
#     print("Not an Armstrong Number")
###################HOLLOW SQUARE PATTERN
#n=5
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*", end=" ")
#         else:
#             print(" ",end=" ")
#     print()
##########PASCALS PATTERNS
n=5
for i in range(n):
    num=1
    for j in range(n-i):
        print(" ",end="")
    for j in range(i+1):
        print(num,end=" ")
    

        
