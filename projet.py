
def somme(T):
    S=0
    for t in T:
        S+=t
    return S

Data = [1, 3, 5]

if Data:	
   print("La Somme est: ",sum(Data))
   print("Le min est: ",min(Data))
   print("Le max est: ",max(Data))
else:
   print("Liste Vide")

Som=sum(Data)
print("La Somme est: ",Som)


