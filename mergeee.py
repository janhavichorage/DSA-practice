def merge_sort(num):
    if len(num)<=1:
        return num
    mid=len(num)//2
    left_part=merge_sort(num[:mid])
    right_part=merge_sort(num[mid:])
    return merge(left_part,right_part)

def merge(left,right):
    i,j=0,0
    result=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            
            result.append(i[left])
            i+=1
        else:
            result.append(j[right])

            result.extend(left[:i])
            result.extend(right[j:])
            return result


num=[6,3,8,5,9]
result=merge_sort(num)
print("sorted",result)

