#------------------------------------------------#
#           INTELIGENCIA ARTIFICIAL              #
#             PROBLEMA DAS JARRAS                #
#                                                #
#            IGOR OLIVEIRA DUARTE                #
#------------------------------------------------#
#Adicionando a biblioteca JSON para formatação de saída
import json

# Capacidades das Jarras
JAR3, JAR4 = 3, 4

# Estado Inicial
ESTADO_INICIAL = (0, 0)

# Estado Objetivo
ESTADO_OBJETIVO = (0, 2)

#-------------------------------------------------#
#Ação de Preenchimento 
def preencher_3l(x , y):
    if x < JAR3:
        return (JAR3, y)
    return None

def preencher_4l(x , y):
    if y < JAR4:
        return (x, JAR4)
    return None

#-------------------------------------------------#
#Ação de Esvaziamento
def esvaziar_3l(x , y):
    if x > 0:
        return (0, y)
    return None

def esvaziar_4l(x , y):
    if y > 0:
        return (x, 0)
    return None

#-------------------------------------------------#
#Ação de Transferência
def transf3p4(x, y):
    if x > 0 and y < JAR4:
        transf = min(x, JAR4 - y)
        return
    return None

def transf4p3(x, y):
    if y > 0 and x < JAR3:
        transf = min(y, JAR3 - x)
        return (x + transf, y - transf)
    return None

#-------------------------------------------------#
#Listando todas as ações a serem realizadas
acoes = [preencher_3l, preencher_4l, esvaziar_3l, esvaziar_4l, transf3p4, transf4p3]

def geraGrafo():
    visitados = set()
    grafo = {}
    fila = [ESTADO_INICIAL]

    # Enquanto houver estados a serem explorados
    while fila:
        estado = fila.pop(0)
        if estado in visitados:
            continue
        visitados.add(estado)

        vizinhos = []
        for acao in acoes:
            novo = acao(*estado)
            if novo and novo not in visitados:
                vizinhos.append(list(novo))
                fila.append(novo)

        grafo[f"{estado[0]}, {estado[1]}"] = vizinhos
    return grafo
grafo = geraGrafo()

#salvando o grafo em um arquivo JSON
with open("grafo_jarras.json", "w") as f:
    json.dump(grafo, f, separators=(',', ':'), indent=None)


#exibição do grafo em formato JSON
print(json.dumps(grafo, separators=(',', ':'), indent=None))




