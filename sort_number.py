import random

numero_correto = random.randint(1,11)
valores_digitados = []
while True: 
    valor = int(input("Qual o valor que a máquina digitou? \n"))
    if valor == numero_correto:
        print("Você acertou ")
        print("Fim de jogo...")
        exit()
    else:
        print("Você errou!")
        print("Tente novamente!")
        valores_digitados.append(valor)
        print(f"Valores digitados: {valores_digitados}")

        