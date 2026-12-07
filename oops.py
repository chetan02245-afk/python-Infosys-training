class students:
  def __init__(self,name):
    self.name=name
  def show(self):
    print("Hi",self.name)
s1=students("Ashok")
s1.show()



class car:
  def __init__(self,brand,color):
    self.brand=brand
    self.color=color
  def describe(self):
    print(self.color,self.brand)
car1=car("Toyota","red")
car2=car("BMW","black")
car1.describe()
car2.describe()