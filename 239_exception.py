# we can use multiple except block
print("this is division program")
l1=[12,34,56,78,90]
print(l1)
try:
   a=int(input("enter a : ")) #
   b=int(input("enter b : ")) # 0
   c=a/b
   print("division = ",c)
   i=int(input("enter a index number : "))# 10
   print("list element = ",l1[i])
except ZeroDivisionError :
   print("zero division error")   
except ValueError:
   print("wrong input") 
except IndexError:
   print("index error")        
except :
   print("some thing wrong")
         

print("division program run succefully")

print("this is addition program")
a=int(input("enter a : "))
b=int(input("enter b : "))
c=a+b
print("addition = ",c)
print("program run succefully")