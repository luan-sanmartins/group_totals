# -*- coding: utf-8 -*-
"""
Created on Thu Aug 28 18:04:18 2025

@author: Luan
"""

def GroupTotals(strArr): 

    varOcg = {}
    varFiltersCg = []
    
    # Se strArr for string ou lista
    if isinstance(strArr, str):
        # Remover os espaços (caracteres em branco)
        s = strArr.strip()
        # Remove colchetes e aspas
        s = s.replace("[", "").replace("]", "").replace('"', "").replace("'", "")
        # Montar uma lista com os pares de string
        pairs = [x.strip() for x in s.split(",") if x.strip()]
    else:
        # Caso a entrada já seja uma lista, usa diretamente
        pairs = strArr
    
    # Acumulador nas chaves
    # Percorre cada par da lista
    for pair in pairs:
        # Divide em chave e valor pelo ":"
        key, value = pair.split(":")
        # Converte o valor para inteiro
        value = int(value)
        # Soma o valor no acumulador do dicionário se a chave não existir ainda, começa em 0
        varOcg[key] = varOcg.get(key, 0) + value
    
    # Excluir chaves com total 0
    varOcg = dict((k, v) for k, v in varOcg.items() if v != 0)
    
    # Ordenar chaves
    varFiltersCg = sorted(varOcg.keys())
    
    # Montar a string final no formato "chave:valor,chave:valor"
    strArr = ",".join(["{}:{}".format(k, varOcg[k]) for k in varFiltersCg])

    return strArr # B:3,Y:1

# Entrada
raw_input = '["X:-1", "Y:1", "X:-4", "B:3", "X:5"]'

# Saída
result = GroupTotals(raw_input)

# Imprimir saída
print(result)