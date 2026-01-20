# ' CLASS AND OBJECT'

# # class phone:
# #   def __init__(self,brand,model,price):
# #       self.brand=brand
# #       self.model=model
# #       self.price=price
# #   def full(self):
# #      return f"{self.brand} {self.model} {self.price}₹" 
  
# # a=phone("red magic","11 pro max ",175000) 

# # print(a.brand)  
# # print(a.model)
# # print(a.price)
# # print(a.full())


# # class cars:
# #   def __init__(self,name,brand,model,price):
# #     self.name=name
# #     self.brand=brand
# #     self.model=model
# #     self.price=price

# #   def full(self):
# #     return f"{self.name} {self.brand} {self.model} {self.price}"

# # a=cars("DEV BHATT",'BMW','M5','1.6700000')
# # print(a.full())


# # class cars:
# #   def __init__(self):
# #     self.name = input('enter your name:')
# #     self.brand =input('enter brand:')
# #     self.model = input('enter model:')
# #     self.price = input('enter price:')

# #   # def full(self):
# #   #     return f"{self.name} {self.brand} {self.model} {self.price}"
# # obj = cars()
# # print(obj.name)
# # print(obj.brand)
# # print(obj.model)
# # print(obj.price)


# # class cars:
# #   def __init__(self):
# #     self.name = 'HONOR'
# #     self.brand ="dev"
# #     self.model =11
# #     self.price = 160000

# #   def full(self):
# #    return f"{self.name} {self.brand} {self.model} {self.price}"
# # obj = cars()
# # # print(obj.__dict__)
# # print(obj.full())


# # class movies:
# #   def __init__(self,l1_name,l2_budget,l3_boxoffice,l4_director,l5_actor):
# #     self.l1_name=l1_name
# #     self.l2_budget=l2_budget
# #     self.l3_boxoffice=l3_boxoffice
# #     self.l4_director=l4_director
# #     self.l5_actor=l5_actor

# #   l1=['rockstar','3 idiots','life','tare zameen par','the pursuit of happyness']
# #   l2=['60cr','77cr','58 million' ,'90cr','55 million']
# #   l3=['108cr','349cr','100 million','266cr','307 million']
# #   l4=['imtiaz ali','rajkumar hirani','daniel espinosa','amir khan','gabriele muccino']
# #   l5=['ranbir kapoor',"amir khan",'ryan reynolds','amir khan','will smith']
  
# # # def name(self):
# # #   return f"{self.l1_name}{self.l2_budget}{self.l3_boxoffice}{self.l4_director}{self.l5_actor}"
# # obj=movies()
# # print(obj.l1)

# ## create , when we gave movie name they gave  full details.
# ## Write a Python program to create a Movie class and Creates an object to 
#  # it. Call the method display() to display Movie details


# # class movies:
# #   def __init__(self):
# #     self.movies=['rockstar','3 idiots','life','tare zameen par','the pursuit of happyness',"life of pi"] 
# #     self.budget=['60cr','77cr','58 million' ,'90cr','55 million',"109million"]
# #     self.boxoffice_collection=['108cr','349cr','100 million','266cr','307 million','609millon']
# #     self.director=['imtiaz ali','rajkumar hirani','daniel espinosa','amir khan','gabriele muccino','ang lee']
# #     self.actor=['ranbir kapoor',"amir khan",'ryan reynolds','amir khan','will smith','irrfan khan']

# #   def details(self,movie_name):
# #      if movie_name in self.movies:
# #       i = self.movies.index (movie_name)
# #       return f"""
# # movie: {self.movies[i]}
# # budget: {self.budget[i]}
# # boxoffice_collection: {self.boxoffice_collection[i]}
# # director: {self.director[i]}
# # actor: {self.actor[i]}
# # """  
# #      else:
# #       return "movie not found!"
# # a=movies()
# # name=input("enter the movie name:")
# # print(a.details(name))


# # class Movie:
# #   def __init__(self, name, releasedate, leadactor, director):
# #     self.name = name
# #     self.releasedate = releasedate
# #     self.leadactor = leadactor
# #     self.director = director
# #   def printDetails(self):
# #        return f"{self.name} was released on {self.releasedate} that has main lead {self.leadactor} and was directed by {self.director}"
  
# # BB = Movie("Batman Begins", '2005', "Christian Bale", "Christopher Nolan")
# # Inc = Movie("Inception", '2014', "Leonardo de caprio", "Christopher Nolan")
# # BoB = Movie("Ba***ds of Bollywood", '2025', "Lakshay Lalwani", "Aryan Khan")
# # l = [BB, Inc, BoB]

# # a = input("Enter the Name of the movie: ")
# # for i in l:
# #   if a.lower() == i.name.lower():
# #    print(i.printDetails())
  

# # class marksheet:
# #   def __init__(self):
# #     self.name=['Dev','sachin','mayank','shresth','parnav']
# #     self.highschool=['12thpass','12thpass','12thpass','12thpass','12thpass']
# #     self.coding=['yes','yes','yes','yes','yes']
# #     self.excel=['no','yes','yes','yes','yes']

# #   def details(self,name):
# #     if name in self.name:
# #        i=self.name.index(name)
# #        return f'''
# # name: {self.name[i]} 
# # highschool: {self.highschool[i]}
# # coding: {self.coding[i]}
# # excel: {self.excel[i]}
# # '''
# #     else:
# #       return "movie details not found!"
# # a=marksheet()
# # b=input("enter your name:")
# # print(a.details(b))

# ## fruits details:

# # class fruits:
# #   def __init__(self):
# #     self.name=['apple','mango','banana','orange']
# #     self.vitamens=['vitamen A',"vitamen H",'vitamen H','vitamen C']
# #     self.calries=['20 calreis','45 calries','60 calries','45 calries']

# #   def details(self,name):
# #     name=name.lower()     # convert upper to lower
# #     if name in self.name:
# #       i =self.name.index(name)
# #       return f"""
# # name: {self.name[i]}\nvitamens: {self.vitamens[i]}\ncalries: {self.calries[i]}"""
# #     else:
# #       return 'fruit details not found!'
# # a=fruits()
# # names=input('enter fruit name:')
# # print(a.details(names))


# 'INHERITANCE'

# # class car:
# #   def __init__(self,brand,model,price):
# #     self.brand=brand
# #     self.model=model
# #     self.price=price

# #   def fullname(self):
# #     return f'{self.brand} {self.model} {self.price}'  
  
# # class car_ev(car):
# #   def __init__(self,brand,model,price,batery):
# #      super().__init__(brand,model,price)
# #      self.batery=batery

# #   def fullname(self):
# #     return f'{self.brand} {self.model} {self.price} {self.batery}'    

# # a=car_ev('tata' ,'ev' ,"12.lakh","120kwh")      
# # print(a.fullname())

# ## car | petrol | diesal 

# # class car:
# #   def __init__(self,brand,model,price):
# #     self.brand=brand
# #     self.model=model
# #     self.price=price

# #   def fullname(self):
# #     return f'{self.brand} {self.model} {self.price}'  
  
# # class petrol(car):
# #   def __init__(self,brand,model,price,petrol):
# #      super().__init__(brand,model,price)
# #      self.pertol=petrol

# #   def fullname(self):
# #     return f'{self.brand} {self.model} {self.price} {self.pertol}'    

# # class diesal(car):
# #   def __init__(self, brand, model, price,diesal):
# #     super().__init__(brand, model, price)
# #     self.diesal=diesal

# #   def fullname(self):
# #     return super().fullname() + f'{self.diesal}'
  
# # a=petrol('tata' ,'5' ,"12.lakh","petrol yes") 
# # b=diesal('tata','t',"4lakh"," diesal yes")     
# # print("petrol:",a.fullname())  
# # print("diesal:",b.fullname())


# 'INHERITANCE'

# # preson | course | job role

# # class person:
# #   def __init__(self,name,age,gender):
# #     self.name=name
# #     self.age=age
# #     self.gender=gender

# #   def fullname(self):
# #     return f'{self.name} {self.age} {self.gender}'  
  
# # class student(person):
# #   def __init__(self,name,age,gender,course):
# #      super().__init__(name,age,gender)
# #      self.course=course

# #   def fullname(self):
# #     return f'name:{self.name}age:{self.age} gender:{self.gender} {self.course}'    

# # class employee(student):
# #   def __init__(self,name,age,gender,course,jobrole):
# #     super().__init__(name,age,gender,course)
# #     self.jobrole =jobrole

# #   def fullname(self):
# #      return f'name: {self.name}\nage: {self.age}\ngender: {self.gender}\njobrole: {self.course}\nsoftwaredeveloper: {self.jobrole}'  
# # #   def fullname(self):
# # #  return super().fullname() + f" {self.jobrole}"

# # a=employee('Dev bhatt',20,"Male","jsd","full stack developer")   
# # print(a.fullname())

# 'INHERITANCE'


# # class Phone:
# #   def __init__(self,name,brand,price):
# #     self.name=name
# #     self.brand=brand
# #     self.price=price

# #   def details(self):
# #      return f'Name:\t{self.name}\nModel:\t{self.brand}\nPrice:\t{self.price}\n'
  
# # class year(Phone):
# #   def __init__(self, name, brand, price,launch):
# #     super().__init__(name, brand, price)
# #     self.launch=launch

# #   def details(self):
# #     return super().details() + f"launch:\t{self.launch}\n"
  
# # class new(year):
# #   def __init__(self, name, brand, price, launch,latest):
# #     super().__init__(name, brand, price, launch)  
# #     self.latest=latest

# #   def details(self):
# #     return super().details() + f"latest:\t{self.latest}" 
  
# # a=new("VIVO","Y11",'7800₹',2018,"old")  
# # print(a.details())  

# ' INHERITANCE'  

# # class school:
# #   def __init__(self,Classes,Teacher):
# #     self.classes=Classes
# #     self.Teacher=Teacher

# #   def fullname(self):
# #     return f'Classes: {self.classes}Teacher: {self.Teacher}' 
  
# # class Student(school):
# #   def __init__(self, Classes, Teacher,Moniter_name):
# #     super().__init__(Classes, Teacher) 
# #     self.Moniter_name=Moniter_name 

# #   def fullname(self):
# #     return f'Classes: {self.classes}\nTeacher: {self.Teacher}\nMoniter_name: {self.Moniter_name}' 
 
# # a=Student("12th","Math","Dev bhatt")
# # print(a.fullname())

#  #  STUDENT 

# # class Student:
# #   def __init__(self):
# #     self.Name=["Dev bhatt","Sachin",'Shubham','Shresth']
# #     self.age=[20,19,19,21]

# # class Blood(Student):
# #   def __init__(self):
# #     super().__init__()
# #     self.Blood_group=['O+','AB+','O-','B+']

# #   def details(self,Name): 

# #     if name in self.Name:
# #       i=self.Name.index(Name)

# #       return f""" 
# #      Name:\t{self.Name[i]}
# #       Age:\t{self.age[i]}
# # Blood_group:\t{self.Blood_group[i]}
# # """
# #     else:
# #       return "Name not found!"
# # a=Blood()
# # name=input("Enter Name:")
# # print(a.details(name))   


# # JSD STUDENT DETAILS ! USING INHERITANCE  | MULTI LINE INHERITANCE


# # class JSD:
# #   def __init__(self):
# #     self.Student_name=['dev bhatt','Sachin','Shresth','Mayank','Pranav','Aryan','Harshit','Anurag','Tanya'] 
# #     self.Job_role=['JSD','JSD','JSD','JSD','JSD','JSD','JSD','JSD','JSD']
# #     self.Cr=['Not CR','2nd CR','Not CR','Not CR','1st CR','Not CR','Not CR','Not CR','Not CR']

# # class Age(JSD):
# #   def __init__(self):
# #       super().__init__()
# #       self.Age=[20,19,21,19,21,20,26,21,20]
# #       self.Blood_group=['O+','AB+','B+','O-','AB+','O+','A+','O-','AB-']

# #   def details(self,Name):
      
# #     Name = Name.lower()  # To match list case
# #     if Name in self.Student_name:
# #        i=self.Student_name.index(Name) 

# #        return f"""
# # Student_name:\t{self.Student_name[i]}
# #     Job_role:\t{self.Job_role[i]}
# # \t  Cr:\t{self.Cr[i]}
# # \t Age:\t{self.Age[i]}
# #  Blood_group:\t{self.Blood_group[i]}
# # """  
# #     else:
# #       return "Student not found!"
    
# # obj = Age()
# # a=input("Enter your Name:")
# # print(obj.details(a))


#MULTIPLE INHERITANCE

# class JSD:
#  def __init__(self):
#   self.Cr_1st=("Parnav")

# class Jsd:
#  def __init__(self):
#   self.Cr_2nd=("Sachin")  

# class students(JSD,Jsd):
#   def __init__(self):
#    JSD.__init__(self)
#    Jsd.__init__(self)
#    self.student= ("Dev",'Mayank','Shresth','harsit','ketan','aryan')

#   def __str__(self):
#    return f""" 
# 1ct_cr - {self.Cr_1st}
# 2nd_cr - {self.Cr_2nd}
# Student - {', '.join(self.student)}

# """
# a=students()
# print(a)







# '# MAGIC METHODS'
# '# Arithmetic Operators'

# # class Point:
# #   def __init__(self,X,Y):
# #     self.X=X
# #     self.Y=Y

# #   def __add__(self,other):
# #     return Point(self.X + other.X,self.Y + other.Y)
  
# #   def __sub__(self,other):
# #     return Point(self.X - other.X,self.Y - other.Y)
  
# #   def __mul__(self,other):
# #     return Point(self.X * other.X,self.Y * other.Y)
  
# #   def __truediv__(self,other):
# #     return Point(self.X / other.X,self.Y / other.Y)

# #   def __mod__(self,other):
# #     return Point(self.X % other.X,self.Y % other.Y)
  
# #   def __floordiv__(self,other):
# #     return Point(self.X // other.X,self.Y // other.Y)
  
# '# MAGIC METHODS '
# '# Comparision Operators'

# #   def __eq__(self,other):
# #     return Point(self.X == other.X,self.Y == other.Y)
  
# #   def __ne__(self,other):
# #     return Point(self.X !=other.X,self.Y != other.Y)
  
# #   def __lt__(self,other):
# #     return Point(self.X < other.X,self.Y < other.Y)
  
# #   def __le__(self,other):
# #     return Point(self.X <= other.X,self.Y <= other.Y)
  
# #   def __gt__(self,other):
# #     return Point(self.X > other.X,self.Y > other.Y)
  
# #   def __ge__(self,other):
# #     return Point(self.X >= other.X,self.Y >= other.Y)
 
# # # for repr use for value mixing and they give value otherwise output willbe address  
# #   def __repr__(self):
# #     return f'Point({self.X},{self.Y})'
  
# # P1=Point(10,20)
# # P2=Point(12,19)
# # P3=Point(100,110)

# # print("1. Add                   :",P1 + P2)
# # print("2. Multyply              :",P3 * P2)
# # print("3. Subtract              :",P3 / P1)
# # print("5. Modulus               :",P1 % P3)
# # print("6. Floor Division        :",P3 // P1)
# # print("7. Equal                 :",P1 == P2)
# # print("8. Not equal to          :",P1 != P2)
# # print("9. Less than             :",P1 < P2)
# # print("10.Less than or Equal    :",P1 <= P2)
# # print("11.Greator than          :",P1 > P2)
# # print("12. Greator than or Equal:",P1 >= P2)

# 'Overloaded Method Requirements'
# ' 1. by providing Default Arguments'

# # class Myclass:
# #   def sum(self,a=None,b=None,c=None):
# #     if a!=None and b!= None and c!=None:
# #       print('The sum of three numbers:',a+b+c)
# #     elif a!=None and b!=None:
# #       print('The sum of two numbers:',a+b)
# #     else:
# #       print("please provide 2 or 3 args!") 

# # T=Myclass()  
# # # T1=int(input("Enter number:"))
# # # T2=int(input("Enter number:"))
# # # T.sum(T1,T2)
# # # TA=Myclass()
# # # T2=int(input("Enter number:"))
# # # T4=int(input("Enter number:"))
# # # T5=int(input("Enter number:"))
# # # T.sum(T2,T4,T5)
# # # TB=Myclass()
# # # T6=int(input("Enter number:"))
# # # T.sum(T6)

# # T.sum(10,20)
# # T.sum(20,30,40)
# # T.sum(10)

# 'Overloaded Method Requirements '
# '2. By Providing Variable Length Arguments' 

# # for {*} we can access total no. without give him an information (simple we don't give to a argument )

# # class Myclass:
# #   def sum(self,*B):
# #     total=0
# #     for A in B:
# #       total=total+A
# #     print('The sum:',total)  

# # # T=Myclass()
# # # T=Myclass()  
# # # T1=int(input("Enter number:"))
# # # T2=int(input("Enter number:"))
# # # T.sum(T1,T2)
# # # TA=Myclass()
# # # T2=int(input("Enter number:"))
# # # T4=int(input("Enter number:"))
# # # T5=int(input("Enter number:"))
# # # T.sum(T2,T4,T5)
# # # TB=Myclass()
# # # T6=int(input("Enter number:"))
# # # T.sum(T6)
# # # T.sum()

# # t=Myclass()
# # t.sum(2,2)
# # t.sum(20,30,40)
# # t.sum(20)
# # t.sum()


# ' ENCAPSULATION '
# # GET and SET

# # class Student:
# #   def __init__(self,Name,Age,gender):
# #     self.Name=Name
# #     self.__age=Age
# #     self._gender=gender

# #   def get_age(self):         ## using this we can accses of age
# #     return self.__age
   
# #   def  set_age(self,Age):    ## using this we we set limitation on age 
# #     if Age > 0:
# #       self.__age=Age
# #     else:
# #       print("Invalid Age!")  

# #   def get_info(self):
# #     return f'Name: {self.Name}\nage : {self.__Age}\ngender: {self._gender}'   

# # a=Student("Dev Bhatt" ,4,'Male')
# # print(a.Name)
# # print(a.get_age())
# # print(a._gender)

# # b=int(input("Enter your current Age:"))
# # a.set_Age(b)
# # # print(a.set_Age(18))
# # print(a.get_info())


# ## PRACTICE

# # class mobile:
# #   def __init__(self,Brand,Price):
# #     self.brand=Brand
# #     self.__price=Price

# #   def get_Price(self):
# #     return self.__price

# #   def set_Price(self,Price): 
# #     if Price > 0:
# #       self.__price=Price
# #     else:
# #       return ('Invalid Amount!')
    
# #   def fulldetails(self):
# #     return f"Brand: {self.brand}\nPrice: {self.__price}"
  
# # a=mobile('ASUS ROG','11 pro max')
# # #print(a.__price)
# # print(a.fulldetails())
  
# #  COUNT 
# # class mobile:
# #   count = 0
# #   def __init__(self,Brand,Price):
# #     self.brand=Brand
# #     self.price=Price
# #     mobile.count+= 1
# #   def details(self):
# #    return f"{self.brand} {self.price}"
  
# # mobile1=mobile('Brand : VIVO','    \tPrice : 120000')
# # mobile2=mobile('Brand : OPPO','    \tPrice : 20000')
# # mobile3=mobile('Brand : ONE PLUS','\tPrice : 35000')
# # print(mobile1.details())
# # print(mobile2.details())
# # print(mobile3.details())
# # print('the no. of mobile is:',mobile.count)


# #  REGISTRATION FORM 

# # class Form:
# #   def __init__(self):
# #     self.name=input('Enter your Name:')
# #     self.gmail=input('Enter your Gmail:')
# #     self.age=int(input('Enter your age:'))

# #   def set_age(self,age): 
# #     if age > 18:
# #       self.age=age
# #     else:
# #       return (' Your are Minor!') 

# #   def details(self):
# #       return f"\n----- Registration Details -----\nName: {self.name}\nGmail: {self.gmail}\nAge: {self.age}"

# # while True:
# #     print("\n New Registration Form\n") 

# #     a=Form()
    
# #     print(" \tRegistration Form \t")

# # # Call setter to validate age
# #     result = a.set_age(a.age)
# #     if result:   # if returned message exists
# #       print(result)
# #     else:
# #       print('Your registration was successful:')
# #       print(a.details())

# #     # Ask user if they want another registration
# #     choice = input("\nDo you want to register another user? (yes/no): ").lower()

# #     if choice != "yes":
# #         print("\n Thank you! Registration System Closed.")
# #         break 




# # print('''
      
# # ******         *******      *         *
# # *      *       *             *       *
# # *       *      *******        *     *
# # *      *       *               *   *
# # ******         *******          * *

# # ''')

# # # drinking criteria


# # print("|------------Drinking Eligibility Criteria------------|")

# # age = int(input("Enter your age: "))

# # if age>=21:
# #   print("You can drink beer.")
# #   a=input("Enter your name:")
# #   b=input("Enter your capacity:")
# #   print("|------------ Your Drinking Details ------------|")
# #   print('Your name is -',a)
# #   print('Your capacity is -',b)  
# # else:
# #   print("Stay happy kid in drinking appy fizz.")


# # ABESTRACTION

# # class dev:
# #   def __init__(self,balance):
# #     self.balance=balance
# #     self.amount = 0

  
# #   def withdraw(self,amount):
# #     self.amount=amount

# #     if (self.amount) >=  (self.balance):
# #       print("Insufficient balance. !")
# #     else:
# #       print("Amount that you withdraw: " ,amount)

# #   def subtract(self):

# #     if self.amount <= self.balance:
# #      self.balance= self.balance - self.amount
# #      print("Remaining balance :",self.balance)
    
# # obj= dev(100000)
# # obj.withdraw(int(input("Enter amount that you want to withdraw :")))
# # obj.subtract()

# import turtle

# screen = turtle.Screen()
# screen.bgcolor("white")

# t = turtle.Turtle()
# t.speed(0)
# t.hideturtle()
# t.penup()

# # Enable RGB colors
# turtle.colormode(255)

# def draw_3d_text(text, x, y, depth):
#     # Draw depth layers (back part)
#     for i in range(depth):
#         t.goto(x + i, y - i)
#         shade = 255 - i * 5
#         if shade < 100:
#             shade = 100
#         t.color(shade, 0, 0)
#         t.write(text, font=("Arial", 50, "bold"))

#     # Draw front face
#     t.goto(x,y)
#     t.color("black")
#     align: str = "left"
#     t.write(text, font=("Arial", 50, "bold"))

# # Draw 3D MAYANK
# draw_3d_text("DEV BHATT", -200, 0, 20)

# turtle.done()


# class dev:  # CLASS

#   @staticmethod    # mathod that don't use the self parameter(work at class level)
#   def hii():
#     print('I am Devil!')











   
#   def __init__(self):       # Default construsters
#    pass

#   def __init__(self,name):  # Parameterzied construsters
#     self.name=name

# d=dev("Devbhatt")  # OBJECT
# del d              # del keyword use for delete

# d1=dev("Dev  bhatt")
# print(d1.name)
# dev.hii()
















# # JUST FOR FUN 
# from turtle import*
# from colorsys import*
# setposition(50,-50)
# speed(0)
# bgcolor('white')
# pensize(2)
# n=100
# h=0
# for i in range (120):
#   for i in range (4):
#    color(hsv_to_rgb(h,1,1))
#    h+=0.003
#    circle(40+1*5,90)
#    forward(250)
#    left(90)
#   rt(90)
#   hideturtle()
# done()   





# class Dev:
#   def __init__(self):
#     self.car="BMW"
#     self.model='M5'

# A=Dev()
# print()

# def func(i,*n):
#    print("i = ",i) 
#    print(n) 

# func(0)
# func(40,30)
# func(2,3,4,5,7) 
  

import

































































































































