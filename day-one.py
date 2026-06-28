
n, w = map(int, input().split())
a = list(map(int, input().split()))

best_mass = -1
best_index = -1

for i in range(n):
    mass = a[i]
    
    if mass > w:
        continue
    
    if mass >= best_mass:
        best_mass = mass
        best_index = i+1
        
    if best_index == -1:
        print(-1)  
     
print(best_index,best_mass)
    
    
        
        



