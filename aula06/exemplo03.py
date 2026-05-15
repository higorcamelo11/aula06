lista_produtos = ['Notebook', 'Mouse', 'Teclado', 'Monitor']


lista_produtos[0] = 'PC' # adiciona na posição
lista_produtos.append('Webcam') # adiciona no fim
lista_produtos.insert(2, 'Headset') # adiciona no indice
lista_produtos.pop() # remove o ultimo
lista_produtos.remove('Monitor') # remove o informado
lista_produtos.clear() # apaga toda a lista


del lista_produtos[0] # PRERIGO #

print(lista_produtos)