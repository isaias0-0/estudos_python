
# Exercício 3.5 - Conversão de segundos em horas, minutos e segundos

segundos = int(input("Digite o tempo em segundos: "))

horas = segundos // 3600 
resto = segundos % 3600
minutos = resto // 60 
segundos_final = resto % 60 

print(f"{horas} hora(s), {minutos} minuto(s), {segundos_final} segundo(s).")