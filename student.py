import total_bill

class Room:
    def __init__ (self,number,room_type,days,price):
        self.number=number
        self.room_type=room_type
        self.days=days
        self.price=price
    
   
    
    

    def display(self):
        print("rooom number",self.number)
        print("room_type",self.room_type)
        print("days:",self.days)
        print("price per day:",self.price)
        print("total_bill",total_bill.total_bill(self.days,self.price))
        


      
number=int(input("Enter room number:"))
room_type=input("Enter room_type:")
days=int(input("enter total no of days stayed"))
price=float(input("enter price :"))

    

r=Room(number,room_type,days,price)
r.display()

