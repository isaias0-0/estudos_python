# Exercício 3.4 - Cálculo de desconto

valor = float(input("Digite um valor: ")) # Armazeno o valor como float

escolha = str(input("Escolha uma opção (25% | 50% | 75%): ")) # Estabeleço uma escolha de %

# Realizo o cálculo do desconto conforme a escolha do usuário

if escolha == "25" or "25%": 
    valor_final = 25 / 100 * valor
    print(f"O valor {valor} com 25% de desconto é: {valor_final:.3f}")
elif escolha == "50" or "50%":
    valor_final = 50 / 100 * valor
    print(f"O valor {valor} com 50% de desconto é: {valor_final:.3f}")
else:
    valor_final = 75 / 100 * valor 
    print(f"O valor {valor} com 75% de desconto é: {valor_final:.3f}")