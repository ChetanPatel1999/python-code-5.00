#wap to print 1 to 10 sum using recursion.
i=1 
sum=0   
def fun(): 
    global i
    global sum
    sum=sum+i 
    i=i+1 
    if i <= 10:
      fun()
    return sum   


#main program
sum=fun()
print("1 to 10 sum = ",sum)