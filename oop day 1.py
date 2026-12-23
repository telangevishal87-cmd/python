# class circle:
        
#     def area(self):
#         return 3.14 * self.radius *self.radius
     
#     def diameter(self):
#         return 2* self.radius 
    
#     def circumference(self):
#         return 2* 3.14* self.radius
    
# c1 = circle(5)
# c2 = circle(6)
# c3 = circle(9)
# print("area",c1.area())
# print("dimeter",c2.diameter())
# print("circumference",c3.circumference())

#--------------------------------------------------
class employee:
    
    def __init__(self,emp_id,name,salary):
        self.emp_id=emp_id
        
        self.name= name
        self.salary= salary
        
s1=employee(1,"Rahul",50000)
s2=employee(2,"manoj",42000)
print(s1.emp_id,s1.name,s1.salary)
print(s2.emp_id,s2.name,s2.salary)

#------------------------------------------
# class calculator:
    
#     def add(self,a,b):
        
#         print("addition",a+b)
        
        
# s.calculator()
# s.add(10,20)
        
#--------------------------------------------------
# class ractangle:
#     def __init__(self,width,length):
        
#          self.width=width
#          self.length=length
         
#     def area(self):
#         print("area",self.length * self.width)
        
#         s1=ractangle(12,23)
        
# ~ s1=ractangle()
# ~ print("area", )

# -----------------------------------------------------------
#inher

# class employess:
#     def display_salary(self):
#          print("salary,40000")
                 

        
# class manager(employee) :
#     def display_bonus(self):  
#         print("bonus,4000")

# m=manager()

# m.display_salary()
# m.display_bonus()
#-----------------------------------------------------------


class manager:
    def display_salary(self):
         print("salary,40000")
                 

        
class employee(manager) :
    def display_bonus(self):  
        print("bonus,4000")

m=employee()

m.display_salary()
m.display_bonus()




    
        
        
        
        
         
         
         


    
        


        