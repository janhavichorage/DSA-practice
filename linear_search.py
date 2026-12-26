numbers = [12, 25, 35, 45, 55, 65]
search=int(input("Enter searching element:"))
found=False
for i in range(len(numbers)):
    if numbers[i]==search:
        print("element found at position",i)
        found =True
        break
    if numbers[i]==False:
        print("elemnt not found")
