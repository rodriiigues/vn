# Crie um programa que receba um valor em metros e exiba o valor convertido em: centímetros e milímetros

medida = float(input("Informe um tamanho em metros: "))

centimetros = medida * 100
milimetros = medida * 1000

print(f"Tamanho convertido em centímetros é {centimetros:.0f}")
print(f"Tamanho convertido em milímetros é {milimetros:.0f}")

