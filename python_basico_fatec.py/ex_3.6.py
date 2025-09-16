
# Exercício 3.6 - Comissão de vendedores

# Consiste em inputar o nome e o total vendido por 3 vendedores e calcular a comissão de 6% sobre o total vendido


print
vendedor0 = input("Insirá o nome do vendedor: ")
totalVendido0 = float(input(f"Insirá o total vendido por {vendedor0}: "))

print("-----------------------------------------------------------")

vendedor1 = input("Insirá o nome do vendedor: ")
totalVendido1 = float(input(f"Insirá o total vendido por {vendedor1}: "))

print("-----------------------------------------------------------")

vendedor2 = input("Insirá o nome do vendedor: ")
totalVendido2 = float(input(f"Insirá o total vendido por {vendedor2}: "))

print("-----------------------------------------------------------\n")

porcVendedor0 = 6 / 100 * totalVendido0
print(f"vendedor {vendedor0} vendeu R$ {totalVendido0} e faz jus a uma comissão de R$ {porcVendedor0}\n")

porcVendedor1 = 6 / 100 * totalVendido1
print(f"vendedor {vendedor1} vendeu R$ {totalVendido1} e faz jus a uma comissão de R$ {porcVendedor1}\n")

porcVendedor2 = 6 / 100 * totalVendido2
print(f"vendedor {vendedor2} vendeu R$ {totalVendido2} e faz jus a uma comissão de R$ {porcVendedor2}\n") 