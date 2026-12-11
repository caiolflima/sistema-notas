import csv

def validar_nota(nota):
    while nota < 0 or nota > 10:
        nota = float(input(f'Nota inválida, escreva no intervalo (0-10): '))
    return nota

def validar_matricula(i, matricula):
    try:
        with open('turma.csv', newline='') as f:
            leitor = csv.reader(f)
            for linha in leitor:
                if linha==[]:
                    pass
                elif int(linha[1]) == matricula:
                    while int(linha[1]) == matricula:
                        matricula = int(input('Matricula invalida, ja existente em outro aluno: '))
                else:
                    pass
    except FileNotFoundError:
        pass
    return matricula
    
def avaliar_media(media):
    if media >= 7:
        return 'Aprovacao'
    elif 7 > media >= 3:
        return 'Recuperacao'
    elif media < 3:
        return 'Reprovacao'

def gravar_dados(linha):
    with open('turma.csv', 'a') as f:
        escritor = csv.writer(f)
        escritor.writerow(linha)

alunos = int(input('Quantos alunos deseja registrar na turma? '))
i = 0

while i != alunos:
    i += 1
    notas = []
    nota = 0
    soma_notas = 0
    nome = str(input('Escreva o nome do aluno: '))
    matricula = int(input('Escreva a matricula do aluno: '))
    matricula = validar_matricula(i, matricula)
    for c in range(0,4):
        nota = float(input(f'Escreva a {(c + 1)} nota (0-10): '))
        validar_nota(nota)
        notas.append(nota)
        soma_notas += notas[c]
    media = soma_notas/4
    linha = [nome, matricula, media, notas[0], notas[1], notas[2], notas[3], avaliar_media(media)]
    gravar_dados(linha)
