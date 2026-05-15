
lista_numeros = [7, 8, 5, 13, 2]
total = sum(lista_numeros) #soma dos elementos
qtd_total = len(lista_numeros) #quantidade de elementos
print(total, qtd_total)


lista_produtos = ['Notebook', 'Mouse', 'Teclado', 'Monitor']

# exemplo 01 #

for i in range(4):
   print(lista_produtos[i])
    
    
# exemplo 02 #

for p in lista_produtos:
    print(p)

# exemplo 03 #

for i, p in enumerate(lista_produtos):
    print(i, p)