medias = []
for a in range(3):
    print(f'\nAluno {a+1}')
    
    notas = []
    for n in range(4):
        nota = float(input(f'Notas do aluno{n+1}: '))
        notas.append(nota)
    
    media = sum(notas) / len(notas)
    medias.append(media)
    
for a, media in enumerate(medias):
    print(f'\nAluno{a+1}')
    print(f'\nMédia: {media}')
    
    if media >= 7:
        print(f'\nAluno{a+1} Aprovado')
    else:
        print(f'\nAluno{a+1} Reprovado')