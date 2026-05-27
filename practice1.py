'''implementation of 
Constructor (init)  -> __init__
Instance vs class variables
Inheritance  -> inheriting the propertis of parent class into child
Encapsulation  -> private, public class
Polymorphism  -> same method under different classes
Magic methods  -> + , __init__ , __str__
'''
class DigitalProduct:
    category = "Electronics"

    def __init__(self, name, price): #uses constructor 
        
        self.name = name           
        self.__price = price     # using private    

    def get_price(self):  # defing a method to access private property
        return self.__price

    def __str__(self):   #using __str__magic method
        return f"{self.name} ({self.category})"

    def description(self):    # applying polymorphism 
        return "This is a generic digital product."

class Smartphone(DigitalProduct):
    def __init__(self, name, price, battery_life):
        
        super().__init__(name, price)
        self.battery_life = battery_life

 
    def description(self):         
        return f"A high-end smartphone with {self.battery_life}h battery."

phone1 = Smartphone("iPhone 15", 999, 20)
phone2 = Smartphone("Galaxy S24", 899, 22)

print(phone1)              
print(phone1.description())     
print(f"battery life of {phone2.name} increased to {phone2.battery_life.__add__(20)} ")  #using magic method __add__


'''implementation of  custom decorators'''

def changecaseup(up):
  def upp(x):
    return up(x).upper()
  return upp
def changecaselo(lo):
  def loo(x):
    return lo(x).lower()
  return loo

@changecaseup
@changecaselo
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John"))

# @changecaselo
# def lowfunc(name,age):
#    return (f"I {name} is {age} years")
# print(lowfunc("John","10"))


# generators iterators 
for i in range(10):
   print (i)
print(type(range))

numbers = [10, 20, 30]

for num in numbers:
    print(num)
numbers = [10, 20, 30]
iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))

# context manager 
with open("example.txt", "w") as file:
    file.write("Hello, world!")
file = open("example.txt")

file.__enter__()

try:
    print(file.read())

except Exception as e:
    file.__exit__(type(e), e, e.__traceback__)

else:
    file.__exit__(None, None, None)
