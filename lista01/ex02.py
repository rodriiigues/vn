# Crie um programa que solicite dois números ao usuário. Calcule e exiba: a soma, a subtração, a multiplicação e a divisão.

v1 = int(input("Digite um número: "))
v2 = int(input("Digite o segundo número: "))

soma = v1 + v2
subtracao = v1 - v2
multiplicacao = v1 * v2
divisao = v1 / v2

print("A soma dos valores é: ", soma)
print(f"O resultado da subtracao é {subtracao}")
print(f"O resultado da multiplicação é {multiplicacao}")
print(f"O resultado da divisão é {divisao}")