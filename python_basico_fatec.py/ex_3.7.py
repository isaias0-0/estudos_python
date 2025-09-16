# Exercício 3.7 - Cálculo de ROI (Retorno sobre Investimento)

investimentos = float(input("Digite o valor investido: "))
custos = float(input("Digite o valor dos custos: "))
receita = float(input("Digite o valor da receita: "))

# Forma de cálculo do ROI
roi = (receita - (custos + investimentos)) / (custos + investimentos) * 100

print(f"O ROI é de: {roi:.1f}%") # Saida formatada com 1 casa decimal