def list_generator(n):
    a=[]
    for i in range(1,n+1):
        a.append(i)
    return a
print(list(list_generator(10)))