import threading
class patient:
    def __init__(self,p_id,p_name,disease):
        self.p_id=p_id
        self.p_name=p_name
        self.disease=disease

    def display(self):
        print("patient id is",self.p_id)
        print("patient name is:",self.p_name)
        print("patient disease is :",self.disease)

    def registration(self):
        print("registration stared")
    def consultaion(self):
        print("consultaion started")
try:

    p_id=int(input("enter id:"))

    if p_id<=0:
        raise ValueError("invalid id")



    P_name=input(("Enter name:"))
    if P_name=="":
        raise ValueError("name cannot be empty")
    disease=input(("enter desease"))
    if disease=="":
        raise ValueError("patient name cannot be empty")

    P=patient(p_id,P_name,disease)

    t1=threading.Thread(target=P.registration)
    t2=threading.Thread(target=P.consultaion)

    t1.start()
    t2.start()

    t1.join()
    t2.join()
    
    P.display()  

except ValueError as e:
    print("invalid input",e)


