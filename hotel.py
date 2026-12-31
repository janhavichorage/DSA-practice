class Room:
    def __init__(self,room_no,room_type,days,price):
        self.room_no=room_no
        self.room_type=room_type
        self.days=days
        self.__price=price

    def display(self):
        print("room no:",self.room_no)
        print("room_type",self.room_type)
        print("days",self.days)
        print("price:",self.__price)
        print("total_bill",self.calculate_bill())
    def calculate_bill(self):

        total=self.days*self.__price
        return total
    def get_price(self):
        return self.__price
    def set_price(self,price):
        self.__price=price

    
room_no=int(input("Enter room no:"))
room_type=input("Enter room type:")
days=int(input("no of days stayed:"))
price=float(input("price per day:"))







        
r=Room(room_no,room_type,days,price)
r.display()
r.set_price(2345)
print("updated price:",r.get_price())
