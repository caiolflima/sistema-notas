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
    with open('turma.csv', 'a', newline='') as f:
        escritor = csv.writer(f)
        escritor.writerow(linha)

def avaliar_turma():
    cont_aluno = 0
    soma_media = media_turma = 0
    maior_media = 0
    nome_m_media = ''
    cont_apro = cont_repro = cont_recu = 0

    with open('turma.csv', newline='') as f:
        leitor = csv.reader(f)
        for linha in leitor:
            if linha==[]:
                pass
            else:
                cont_aluno += 1
                soma_media += float(linha[2])
                if float(linha[2]) > maior_media:
                    maior_media = float(linha[2])
                    nome_m_media = linha[0]
                if linha[7]=='Aprovacao':
                    cont_apro += 1
                elif linha[7]=='Recuperacao':
                    cont_recu += 1
                elif linha[7]=='Reprovacao':
                    cont_repro += 1
    media_turma = soma_media/cont_aluno
    return (f'Média da turma: {media_turma:.2f}\nAprovados: {cont_apro}\nRecuperação: {cont_recu}\nReprovação: {cont_repro}\nAluno de Maior Média: {nome_m_media}')

alunos = int(input('Quantos alunos deseja registrar na turma? '))
i = 0

while i != alunos:
    i += 1
    notas = []
    nota = 0
    soma_notas = 0
    print('=-'*11)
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
print('-='*11)
print(avaliar_turma())