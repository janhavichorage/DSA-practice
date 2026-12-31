number=[10,20,30,40,50,60]
search=int(input("Enter element to Search:"))
low=0
high=len(number)-1
found=False
while low<=high:
    mid=(low+high)//2
    if number[mid]==search:
        print("Element found at position:",mid)
        found=True
        break
    elif number[mid]<search:
        low=mid+1
    else:
        high=mid-1
if found==False:
    print("Element not found")