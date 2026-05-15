# 10 vendedores
# quantidade de vendas
# valo de cada venda
# total vendido
# media das vendas
# meta de 1000
# meta de 700
# ou nenhuma meta

media_vendas = []
total_vendas = []

for i in range(3):
    print(f'\nVendedor {i+1}')
    
    qtd = int(input('\nInforme quantas vendas: '))
    vendas = []
    
    for n in range(qtd):
        valor = float(input(f'\nInforme a venda {n+1}: '))
        vendas.append(valor)
        
    # print(vendas)
    total = sum(vendas)
    media = total / len(vendas)
    
    total_vendas.append(total)
    media_vendas.append(media)
    
META = 1000
META_MINIMA = 700

print('\n------RESULTADOS------')
for i, media in enumerate(media_vendas):
    print(f'\nVendedor {i+1}')
    print(f'Total vendido: R$ {total_vendas[i]}')
    print(f'Media das vendas: R$ {media:.2F}')
    
    if media >= META:
        print(f'\nMeta de R$ {META} atingida')
    elif media >= META_MINIMA:
        print(f'\nMeta mínima de R$ {META_MINIMA} atingida')
    else:
        print('\nNenhuma meta atingida.')