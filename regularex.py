import re
text='''
my name is janhavi
my phone number is 7890654321
my email is janu@gmail.com

'''

result=re.findall(r"\D+",text) # /d is for digit + one more values
print("my phone number is:",result)




