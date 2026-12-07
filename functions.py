#user define functions

# #defining a functions
# def hello():
#     print("how are you")


# # calling  a function 
#  hello()


#return

# def hey():
#     return "how are you"     #return the value to the calling block

# a = (hey())               #calling block captured the value
# print(a)

# parameters and arguments

# def additions(a,b): #you accept the paramerets
#     print(a+b)

# additions(10,20)  # and you provide the aurguments to the parameters

# additions(50,50)


# def additions(a,b): #you accept the paramerets
#     return(a+b)

# additions(10,20)  # and you provide the aurguments to the parameters

# additions(50,50)

# def palindroume(a):


#    rev = 0
#    copy = a
#    while a != 0:
#     rev = rev * 10 + a%10
#     a//10
# if copy == rev:
#     print("palindroume")
# else:
#     print("not palindroume")      

# for i in range(1,1000):
#     palindroume(i)


#parameters and arguments
#defaults  parameters

# def hello(a,b,c,d,e=30):
#     print(a+b)

# hello(50,50,20,26)

# #default arguments

# def information (name,age,number)
#     print("helloyour info is")
#     print(name)
#     print(age)
#     print(number)

# information(number = 9907554321,name ="Harsh",age =25)
# information()    


#print numbers from 1 -30
#you cannot use FOR and WHILE LOOP


# def numbers(n):
#     print(n)
#     numbers(n+1)

# numbers(1)  


# def numbers(n):
#     if n == 30:
#         return
#     print(n)
#     numbers(n+1)

# numbers(1)  


# def numbers(n):
#     if n == 999:
#         return
#     print(n)
#     numbers(n+1)

# numbers(1)  

# def numbers(n):
#     if n ==31:
#         return
#     print(n)
#     numbers(n+1)

# numbers(1)


# def hello1():
#     hello2()
#     print("hello1")

# def hello2():
#     hello3()
#     print("hello2")

# def hello3():
#     hello4()
#     print("hello3")

# def hello4():
#     print("hello4")


# hello1()

# def numbers(n):
#     if n == 31:
#         return
#     numbers(n+1)
#     print(n)

# numbers(1)    