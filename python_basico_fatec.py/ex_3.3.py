
# Exercício 3.3 - Operações matemáticas

A = 22.65 #float(input("Digite o valor de A: "))
B = -39.1 #float(input("Digite o valor de B: "))
C = 18.115 #float(input("Digite o valor de C: "))

# Realizamos o calculos das entradas como floot;
# Exibimos o resultado com 3 casas decimais;

R1 = A + B + C
print(f"O valor de R1 é: {R1:.3f}")

R2 = A * B * C
print(f"O valor de R2 é: {R2:.3f}")

R3 = 2 * (A + B) - C
print(f"O valor de R3 é: {R3:.3f}")

R4 = (A + B + C) / 3
print(f"O valor de R4 é: {R4:.3f}")

R5 = ((2*B) + (3*C)) / (5*A)
print(f"O valor de R5 é: {R5:.3f}")

R6 = (A * A) + (B * B) 
print(f"O valor de R6 é: {R6:.3f}")