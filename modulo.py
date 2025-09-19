# [PYIA-A07] Crie uma função chamada lancar_dados que utilizará o módulo random 
# para simular o lançamento de dois dados. 
# Cada dado deve gerar um número aleatório entre 1 e 6. 
# A função deve somar os resultados desses dois lançamentos e retornar o valor total.   

import random

def lancar_dados():
    dado1 = random.randint(1, 6)
    dado2 = random.randint(1, 6)
    total = dado1 + dado2
    return dado1, dado2, total

d1, d2, soma = lancar_dados()
print(f"Dado 1: {d1}, Dado 2: {d2}, a Soma dos números aleatório é : {soma}")
