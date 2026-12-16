import os
import random
from regras import regras
from cartas import todas_as_cartas

def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")

print("=" * 32)
print("VÉRITAS".center(32))
print("O jogo de conhecimento católico".center(32))
print("=" * 32)
print(" ")
jogador = input("Digite seu nome: ")

print(f"Seja bem-vindo(a): {jogador}")

while True:
    resposta = input(f"{jogador}, você deseja ver as regras do jogo? ").lower()
    if resposta in ["sim", "s", "si", "ss"]:
        print(regras)
        break
    elif resposta in ["não", "n", "ñ", "nn", "no"]:
        break
    else:
        print(f"Erro,{jogador} por gentileza, digite sim ou não.")

input("Aperte Enter para continuar.")

limpar_tela()

print("Vamos iniciar o jogo. ")

carta_selecionada = random.choice(todas_as_cartas)
print("A categoria é:", carta_selecionada['categoria'])
numero_pista = int(input("Escolha uma pista de 1 a 12: "))
posicao = numero_pista - 1
print(carta_selecionada['pistas'][posicao])