from random import randint

num_min = int(input("Qual o número mínimo do intervalo? "))
num_max = int(input("Qual o número máximo do intervalo? "))
tentativas = int(input("Qual o máximo de tentativas? "))
print("="*40)
numero_sorteado = randint(num_min, num_max)

while True:
    chute = int(input(f"Digite um número entre {num_min} e {num_max}: "))
    if chute == numero_sorteado:
        print("="*40)
        print("Parabéns! Você acertou a resposta!")
        print("="*40)
        break
    else:
        tentativas -= 1
        if tentativas == 0:
            print("="*40)
            print(f"Você não acertou :(\nO número sorteado era {numero_sorteado}")
            print("="*40)
            break
        else:
            print(f"Número errado, tente novamente!\nVocê tem {tentativas} chances!")