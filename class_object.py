class person:
  def _init_(self,name,occ):
     print("Inside constructor")
     self.name = name
     self.occupation = occ


  def info(self):
        print(f"{self.name} is a {self.occupation}")

a = person("Harry","Developer")
b = person("Ram","HR")
a.info()
b.info()