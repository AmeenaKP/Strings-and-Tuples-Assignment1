# Strings
# 1 String concatenation

string1 = "Hello"     
string2 = "Anu"
greeting = string1+" "+string2
print(greeting)

string3 = ", welcome to Python programming"
print(greeting+string3)

#2 string slicing and indexing

text = "Hello Anu, welcome to Python programming"  
print(text[0])
print(text[-1])
print(text[0:5])
print(text[-11:])
print(text[::-1])

a = text.index("Python")
print(a)
   
print(text[22:28])

#3 string methods

strM = "Python beginner tutorial"
print(strM.upper())
print(strM.lower())
print(strM.capitalize())
print(strM.count("t"))
print(strM.replace("Python","Machine Learning"))

#Tuples

tup1 = (10,20,30)
tup2 = (40,50,60)

t_combine = tup1 + tup2
print(t_combine)
t_repeat = t_combine*3
print(t_repeat)
print(t_combine[2])
print(t_combine[0:3])
print(t_combine[-3:])