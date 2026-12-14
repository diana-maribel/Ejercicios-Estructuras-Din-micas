from collections import deque

grafo = {"Puno": ["Juliaca", "Ilave"],
         "Juliaca": ["Puno", "Lampa", "Azángaro", "Ayaviri"],
         "Ilave": ["Puno", "Juli"],
         "Lampa": ["Juliaca"], "Juli": ["Ilave"],
         "Azángaro": ["Juliaca"], "Ayaviri": ["Juliaca"]}

def ruta(g, origen, destino):
    padre = {origen: None}          # de que vertice se llego a cada uno
    cola = deque([origen])
    while cola:
        u = cola.popleft()
        for v in g[u]:
            if v not in padre:
                padre[v] = u
                cola.append(v)
    camino = []                     # se reconstruye desde el destino
    v = destino
    while v is not None:
        camino.insert(0, v)
        v = padre[v]
    return camino

c = ruta(grafo, "Juli", "Ayaviri")
print(" -> ".join(c), "(" + str(len(c) - 1) + " tramos)")
