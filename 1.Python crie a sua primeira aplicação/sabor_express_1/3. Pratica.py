
numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
nome = ["João", "Maria", "Pedro", "Ana", "Lucas", "Carla", "Rafael", "Sofia", "Gustavo", "Isabela"]
ano_nasc_ano_atual = [1990, 2026]

for nmero in numeros:
    print(nmero, end=", ")


soma_impares = 0
lista_impares = []
for numero in numeros:
    if numero % 2 != 0: # Verifica se o resto da divisão por 2 é diferente de zero
        soma_impares += numero # Adiciona o número ímpar à soma
        lista_impares.append(numero) # Adiciona o número ímpar à lista de números ímpares
print(f"A soma dos números ímpares é: {soma_impares}")
print(f"Os números ímpares são: {lista_impares}")


for num_desc in reversed(numeros):
    print(num_desc, end=", ")


























