import re

text= '''aa aaa aaaa aaaa '''

result1=re.findall(r"a*",text)
print(result1)

result2=re.findall(r"a+",text)
print(result2)

result3=re.findall(r"a?",text)
print(result3)


