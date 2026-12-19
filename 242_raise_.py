x=int(input("enter a positive number : ")) 
try:
     if x<0:
       raise ValueError("nagative number error")
     print("value of x = ",x) 
except ValueError as e:
    print(e)

print("program run succefully")

