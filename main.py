
import os

perguntas = [
    {
        "Pergunta": "Quanto é 2 + 2? ",
        "Opções": ["1", "2", "3", "4"],
        "Resposta": "4",
    },
    {
        "Pergunta": "Quanto é 5*5? ",
        "Opções": ["25", "55", "10", "51"],
        "Resposta": "25",
    },
    {
        "Pergunta": "Quanto é 10/2? ",
        "Opções": ["4", "5", "2", "1"],
        "Resposta": "5",
    }
]

# print(perguntas[0]["Pergunta"])

pontuacao = 0

def pergunta(indice):
    global pontuacao

    while True:
        print(perguntas[indice]["Pergunta"])

        print("As opções são:")
        for opcao in perguntas[indice]["Opções"]:
            print(f"{opcao}")
        
        resposta_usuario = input("Escolha uma opção: ")

        if resposta_usuario not in perguntas[indice]["Opções"]:
            print("Opção inválida, tente novamente.")
            continue

        if resposta_usuario == perguntas[indice]["Resposta"]:
            pontuacao += 1
            os.system("cls")
            print("Parabéns, você acertou!!")
            print("A próxima pergunta é:")
            break
        else:
            print("Infelizmente você errou.")
            tentar_novamente = input("Deseja tentar novamente ou pular a questão? ").lower()
            if tentar_novamente == "tentar novamente":
                continue
            else:
                print("Vamos para a próxima pergunta!")
                break

i = 0

while i < len(perguntas):
    pergunta(i)
    i += 1

print(f"Você acertou {pontuacao} de {len(perguntas)} perguntas.")