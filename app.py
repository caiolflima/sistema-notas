nota = []
soma_nota = 0
nome = str(input('Escreva o nome do aluno: '))
matricula = int(input('Escreva a matricula do aluno: '))
for c in range(0,4):
    nota.append(float(input(f'Escreva a {(c + 1)} nota: ')))
    soma_nota += nota[c]
media = soma_nota/4
print(nome, matricula, media, nota[0], nota[1], nota[2], nota[3])