import re

text="I Like  Python and Java"


result=re.findall(r'[A-Z]',text)
print(result)


result1=re.findall(r'[a-z]',text)
print(result1)

result3=re.findall(r'[A-Za-z]',text)
print(result3)

result2=re.findall(r'python|Java',text)
print(result2)







