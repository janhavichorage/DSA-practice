import re
text= '''
student:Janhavi:7620194516
studenta:Pratik:7810648763
'''
result=re.findall(r"/d+",text)
print(result)