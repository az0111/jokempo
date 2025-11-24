# 1. limpar a tela
from os import system
import random
system('cls')


# 2. Menu de apresentação do jogo mostrando as regras
print('''Bem vindo ao jogo |Jokempo|
      Regras: Deve ser escolhida a opção: (papel), (tesoura), (pedra)
              Com o papel ganhando da pedra
              E com a tesoura ganhando o papel
              e o papel ganha da pedra''')

# 3. Pede uma opção ao usuário {opção_usuário} e salva
while(True):

    print('Faça a sua escolha:')
    print('''
             1.Papel
             2.Tesoura
             3. Pedra   ''')
    op_user = int(input('--> '))
                
# 3.a Se for inválida retorna ao passo 3
    if (op_user<1 or op_user>3):
        print('Opção inválida, por favor digite uma opção válida')
    else:
        break
    
# 4. Gera uma opção para CPU e armazena {opção_cpu}
op_cpu = random.randint(1,3)
print(f'cpu:{op_cpu}')

# 5. Verifica as opções da CPU e usuário.
if (op_cpu == 1 and op_user == 2):
    print('Parabens o usuário venceu a partida')
if (op_cpu == 2 and op_user == 1):
    print('Não foi desta vez, a máquina venceu ')
if (op_cpu == 3 and op_user == 1):
    print('Parabens o usuário venceu a partida')
if (op_cpu == 1 and op_user == 3):
    print('Não foi desta vez, a máquina venceu ')
if (op_cpu == 3 and op_user == 2):
    print('Parabens o usuário venceu a partida')
if (op_cpu == 2 and op_user == 3):
    print('Não foi desta vez, a máquina venceu ')

# 5.a Se a opção do usuário for maior que a da CPU anuncia a vitório do usuário e encerrar.

# 5.b Se a opção do usuário for menor que a da CPU, anuncia a derrota do usuário do usuário e encerrar.

# 5.c Se for igual anuncia empate retorna a opção 3.

if (op_cpu == 1 and op_user == 1):
    print('O jogo resultou em empate')

if (op_cpu == 2 and op_user == 2):
    print('O jogo resultou em empate')

if (op_cpu == 3 and op_user == 3):
    print('O jogo resultou em empate')
