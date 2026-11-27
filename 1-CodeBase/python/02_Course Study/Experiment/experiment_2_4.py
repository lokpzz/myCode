# num = str(input("Enter a num:"))
# print(num[::-1])

# num = int(input("Enter a num:"))
# for i in range(0,4):
#     print(num%10,end="")
#     num//=10
    
num = int(input("Enter a num:"))
arr = [0]*4
for i in range(0,4):
    arr[i]=num%10
    num//=10
    print(arr[i],end="")