#recursion example
i=1    # global varibale 
def fun():
    global i
    print("hello students")
    i=i+1 #6
    if i <= 5:
       fun()


#main program
fun()