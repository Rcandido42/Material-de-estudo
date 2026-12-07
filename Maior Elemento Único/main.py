numeros = [7, 2, 7, 3, 3, 4, 8, 8]
quantidade = 0
ocorrencias = {}
maior = None

for n in numeros:
    ocorrencias[n] = ocorrencias.get(n, 0) + 1

for n, q in ocorrencias.items():
    if q == 1:
        if maior is None or n > maior:
            maior = n

print(f'O número maior que não se repete é: {maior}')