#write a object inti file
import pickle
file = open(r"C:\Users\PC\Desktop\ayushi\mydata.txt","rb")
d=pickle.load(file)
print(d)
d=pickle.load(file)
print(d)
file.close()
