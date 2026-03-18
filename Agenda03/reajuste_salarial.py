# Programa para calcular reajuste salarial
# Atividade da Agenda 03 – Introdução a Python

# Entrada de dados
nome = input("Digite o nome do colaborador: ")
salario = float(input("Digite o salário atual (R$): "))
percentual = float(input("Digite a porcentagem de aumento (%): "))

# Processamento
aumento = salario * (percentual / 100)
novo_salario = salario + aumento

# Saída de dados
print("\n--- Resultado ---")
print(f"Olá, {nome}!")
print(f"O valor do aumento foi: R$ {aumento:.2f}")
print(f"O novo salário será: R$ {novo_salario:.2f}")