numbers=[10,20,30,40,50,60]
search=int(input("enter element for searching:"))
low=0
high=len(numbers)-1
found=False
while low<=high:
    mid=(high+low)//2
    if numbers[mid]==search:
        print("element found at position",mid)
        found=True
        break
    elif numbers[mid]<search:
        low=mid+1
    else:
        high=mid-1
if found==False:
    print("element not found")