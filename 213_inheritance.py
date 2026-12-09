class A:   #parent class
    def m1(self):
        print("class A m1 is called")
    def m2(self):
        print("class A m2 is called")    

class B(A):    # child class
    def m3(self):
        print("class B m3 is called")
    def m4(self):
        print("class B m4 is called")    

o2=B()
o2.m1()
o2.m2()
o2.m3()
o2.m4()