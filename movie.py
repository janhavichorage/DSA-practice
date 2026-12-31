try:
    name=input("Enter your name:")

    if name=="":
        raise ValueError("name should not be emplty")

    no_ticket=int(input("Enetr no of tickets"))
    if no_ticket<=0:
        raise ValueError("ticket can not be zero")
    ticket_price=float(input("Enetr price"))

    if ticket_price<=0:
        raise ValueError("price acn not be zero")

    total_bill=no_ticket* ticket_price
    
    print("customer name",name)
    print("no of tickets",no_ticket)
    print("ticket price:",ticket_price)
    print("total bill:",total_bill)
except ValueError as e:
    print("invalid input",e)


    