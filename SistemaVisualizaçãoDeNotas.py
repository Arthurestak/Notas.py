import os

notas = []
try:
    while True:
        nota = float(input('Digite a nota do aluno: '))
        notas.append(nota)
        reiniciar = input('Deseja adicionar outra nota? [S], [N] ').lower()
        if reiniciar.startswith('s'):
            os.system('cls')
            continue
        while True:
            os.system('cls')
            aprovados = [i for i in notas if i > 4]
            reprovados = [i for i in notas if i < 5]

            interface = input('Ver alunos [R]eprovados, [A]provados, [Q]uantidade de notas! ').lower()
            if interface.startswith('r'):
                os.system('cls')
                print(f'Alunos reprovados: {len(reprovados)}!')
                voltar = input('Deseja voltar? [S], [N] ').lower()
                if voltar.startswith('s'):
                    os.system('cls')
                    continue
                else: break
            elif interface.startswith('a'):
                os.system('cls')
                print(f'Alunos aprovados: {len(aprovados)}!')
                voltar = input('Deseja voltar? [S], [N] ').lower()
                if voltar.startswith('s'):
                    os.system('cls')
                    continue
                else: break
            elif interface.startswith('q'):
                os.system('cls')
                print(f'Quantidade de notas {len(notas)}')
                voltar = input('Deseja voltar? [S], [N] ').lower()
                if voltar.startswith('s'):
                    os.system('cls')
                    continue
                else: break
            else:
                os.system('cls')
                print('Você saiu do programa...')
                voltar = input('Deseja voltar? [S], [N] ').lower()
                if voltar.startswith('s'):
                    os.system('cls')
                    continue
                else: break  
        break         
except:
    print('Digite apenas o que se pede!')
print('Obrigado por usar o nosso programa!')