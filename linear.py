numbers=[10,20,30,40,50,60]
search=int(input("Enter number for searching"))
found=False

for i in range(len(numbers)):
    if numbers[i]==search:
        print("elememt found at position",i)
        found=True
        break
if found==False:
    print("elemnet not found")

    