#create a class
class Vehicle:
    #constuctor
    def __init__(self,name,max_speed,mileage,fare):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
        self.fare = fare
#class-child
class Bus(Vehicle):
    pass
#obj-child
obj=Bus("Polo", 647,7497463,"ABC.123")
print("Bus name: ",obj.name)
print("Bus maximum speed: ",obj.max_speed)
print("Bus fare: ",obj.fare)