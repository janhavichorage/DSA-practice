num=[10,20,30,40,50,60]
search=int(input("Enter element to serach:"))
found=False
for i in range(len(num)):
    if num[i]==search:
        print("Element found at position:",i)
        found=True
        break
if found==False:
    print("Element not found")