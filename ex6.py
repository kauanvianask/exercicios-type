# EX6
# Crie uma função que recebe um valor
# e imprime "É número!" se for int, float ou complex.
valor = eval(input("Digite um número: "))

if type(valor) == int:
    print("É int! E é número!")
elif type(valor) == float:
    print("É float! E é número!")
elif type(valor) == complex:
    print("É complex! E é número!")
else:
    print("Não é um número!")
