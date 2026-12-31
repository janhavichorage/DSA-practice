def merge_sort(number):
    if len(number)<=1:
        return number
    mid=len(number)//2
    left_part=merge_sort(number[:mid])
    right_part=merge_sort(number[mid:])
    return merge(left_part,right_part)
def merge(left,right):
    i,j=0,0
    result=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    while i<len(left):
        result.append(left[i])
        i+=1
    while j<len(right):
        result.append(right[j])
        j+=1
    return result
number=[2,1,4,3,6,4,8,41]
result=merge_sort(number)
print("sorted list",result)    