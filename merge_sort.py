x = [7,5,2,4,6,3,1,8]

# def merge(x, l, m, r):
#     tmp = []
#     i1, i2 = l, m
#     while i1 < m or i2 < r:
#         if (i2 >= r) or ((i1 < m) and (x[i1] < x[i2])):
#             tmp.append(x[i1])
#             i1 += 1
#         else:
#             tmp.append(x[i2])
#             i2 += 1
#     x[l:r] = tmp

# def merge_sort(x, l=0, r=None):
#     if r is None:
#         r = len(x)
#     if r - l > 1:
#         m = (l + r) // 2
#         merge_sort(x, l, m)
#         merge_sort(x, m, r)
#         merge(x, l, m, r)
        
# merge_sort(x)

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])
    
    return merge(left_half, right_half)
    
def merge(left_arr, right_arr):
    tmp = []
    l, r = 0, 0
    
    while l < len(left_arr) and r < len(right_arr):
        if left_arr[l] < right_arr[r]:
            tmp.append(left_arr[l])
            l += 1
        else:
            tmp.append(right_arr[r])
            r += 1
        
    tmp.extend(left_arr[l:])
    tmp.extend(right_arr[r:])
    return tmp
    
x = merge_sort(x)
print(x)