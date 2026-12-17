#write a object into file
import pickle
x={"hindi":60,"english":90}
file = open(r"C:\Users\PC\Desktop\ayushi\mydata.txt","ab")
pickle.dump(x,file)  # write object into file
file.close()
