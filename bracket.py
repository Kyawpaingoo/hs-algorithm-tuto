arr = list(input())
tmp = []

# def check_bracket(arr):
#     for i in arr:
#         if i == '(':
#             tmp.append(')')
#         elif i == '[':
#             tmp.append(']')
#         elif i == '{':
#             tmp.append('}')
#         elif i == ')' or i == '}' or i == ']':
#             if i == tmp[-1]:
#                 tmp.pop()
#             else:
#                 return False
   
#     if len(tmp) == 0:
#         arr.clear()
#         return True
#     else:
#         return False



def check_bracket(val1, val2):
    if val1 == '(' and val2 == ')':
        return True
    elif val1 == '[' and val2 == ']':
        return True
    elif val1 == '{' and val2 == '}':
        return True
    return False


# for i in range(len(arr) - 1):
#     if check_bracket(arr[i], arr[i + 1]):
#         tmp.append(arr[i])
#         tmp.append(arr[i + 1])

print(tmp)

for i in arr:
    if tmp and check_bracket(tmp[-1], i):
        tmp.pop()
    else:
        tmp.append(i)

if len(tmp) == 0:
    print("yes")
else: 
    print("no")
    
print(arr)


