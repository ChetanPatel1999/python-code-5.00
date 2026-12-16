#calculate square of given number
file = open(r"c:\users\pc\desktop\ayushi\sqaure.txt","a")
num=int(input("enter a num : "))
sqaure=num*num
print(f"square of {num} = {sqaure}")
file.write(f"square of {num} = {sqaure}\n")
file.close()