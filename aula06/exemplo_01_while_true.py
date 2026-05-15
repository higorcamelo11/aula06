while True:
    numero = int(input('Informe o número: '))
    
    dobro = numero * 2
    triplo = numero * 3
    quad = numero ** 2
    
    print(f'Dobro: {dobro}')
    print(f'Triplo: {triplo}')
    print(f'Quadrado: {quad}')
    
    # condição de parada #
    resposta = input('\nQuer continuar? [S/N]: ').strip().upper()[0]
    if resposta == 'N':
        break
#  melatonina = remedio de  osno de fini