def quick_sort(number):
    if len(number)<=1:
        return number
    pivot=number[-1]
    left=[]
    right=[]
    for i in number[:-1]:
        if i<pivot:
            left.append(i)
        else:
            right.append(i)
    return quick_sort(left)+[pivot]+quick_sort(right)

number=[5,3,42,1,4,7,85,41]
result=quick_sort(number)
print("sorted list is",result)