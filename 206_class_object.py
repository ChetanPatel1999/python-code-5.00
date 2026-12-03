class mouse:
    def setMouse(self,name,color,price,rating):   # setter method
        self.name=name
        self.color=color
        self.price=price
        self.rating=rating
    def getMouse(self):    #getter method
        print("mouse info : ")
        print("name : ",self.name)   
        print("color : ",self.color)   
        print("price : ",self.price)  
        print("rating : ",self.rating)
        print("---------------------") 


m1= mouse()    
m2= mouse()    
m3= mouse()    

m1.setMouse("hp","red",300,3.5) 
m2.setMouse("dell","black",500,5.5) 
m3.setMouse("lanova","white",800,7.5) 

m1.getMouse()
m2.getMouse()
m3.getMouse()
 







    
