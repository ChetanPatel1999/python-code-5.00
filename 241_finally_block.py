print("this is division program")
try:
   a=int(input("enter a : ")) # hello
   b=int(input("enter b : ")) # 0
   c=a/b
except ZeroDivisionError as e :
   print(e)
else:
   print("else block is execute")
   print("division = ",c) 
finally:
   print("finaly block always run")

print("program run succefully1")
print("program run succefully2")
print("program run succefully3")
   