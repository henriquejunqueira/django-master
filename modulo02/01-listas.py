numeros = [1, 2, 3, 4, 5]

# numeros_dobrados = []

# # percorre a lista numeros
# for numero in numeros:
#     # adiciona os dados da lista numeros dentro da lista numeros_dobrados
#     numeros_dobrados.append(numero * 2)

# print(numeros_dobrados)

# List Comprehention [ expressao for item in lista]
# Reduzindo o mesmo código utilizando List Comprehention [ expressao for item in lista]
# numeros_dobrados = [numero * 2 for numero in numeros]

# numeros_dobrados = [dobro(numero) for numero in numeros]

# print(numeros_dobrados)

nomes = ['Ana', 'Felipe', 'João', 'Arlindo', 'Carlos']

# nome.upper() deixa todos os nomes da lista em maiúsculo
# nomes_maiusculos = [nome.upper() for nome in nomes]

# List Comprehention [ expressao for item in lista condicao] com condição
# nome.upper() deixa todos os nomes da lista em maiúsculo exibindo apenas os que começam com 'A'
nomes_maiusculos = [nome.upper() for nome in nomes if nome[0] == 'A']

print(nomes_maiusculos)