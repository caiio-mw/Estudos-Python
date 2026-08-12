#1. Entrada de dados do usuário

first_name = input("Digite seu primeiro nome:")
last_name = input("Digite seu sobrenome:")
position = input("Digite seu cargo:")
salary = float(input("Digite seu salário:"))
age = int(input("Digite sua idade:"))
dept = input("Digite o departamento em que trabalha:")

#2. Processamento de dados
full_name = first_name + ' ' + last_name
dept_code = dept[0:4]
year_code = "2026"
employee_code = f"{dept_code}-{year_code}-001"

#3. Saída de dados
print("\n--- FICHA DO USUARIO ---")
print(f"nome completo: {full_name}")
print(f"Código: {employee_code}")
print(f"Cargo: {position}| idade: {age}")
print(f"Salário: {salary}")
