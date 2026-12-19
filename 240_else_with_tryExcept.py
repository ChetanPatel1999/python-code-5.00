print("this is division program")
try:
   a=int(input("enter a : ")) # 12
   b=int(input("enter b : ")) # 0
   c=a/b
except ZeroDivisionError as e :
   print(e)
else:
   print("division = ",c)   
print("program run succefully")
   