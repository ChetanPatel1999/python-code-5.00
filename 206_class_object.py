class mouse:
    def setMouse(self,name,color,price):
        self.name=name
        self.color=color
        self.price=price
    def getMouse(self):
        print("mouse info : ")
        print("name : ",self.name)   
        print("color : ",self.color)   
        print("price : ",self.price)  
        print("---------------------") 


m1= mouse()    
m1.setMouse("hp","red",300) 
m1.getMouse()   

m2=mouse()
m2.setMouse("frontech","black",700)
m2.getMouse()


m3= mouse()
m3.setMouse("lenova","white",200)
m3.getMouse()

m4=mouse()
m4.setMouse("dell" ,"brown", 100)
m4.getMouse()


    
