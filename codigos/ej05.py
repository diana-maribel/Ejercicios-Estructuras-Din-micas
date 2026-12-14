from collections import deque

llegadas   = [0, 1, 2, 6, 7]
atenciones = [4, 3, 2, 5, 1]

cola = deque()
for i in range(5):
    cola.append(i)              # cada usuario entra a la cola

reloj = 0                       # minuto actual de la ventanilla
esperas = []
while cola:
    u = cola.popleft()          # atiende al primero (FIFO)
    inicio = max(reloj, llegadas[u])
    esperas.append(inicio - llegadas[u])
    reloj = inicio + atenciones[u]

print("Esperas:", esperas)
print("Promedio:", sum(esperas) / len(esperas), "minutos")
print("La ventanilla termina en el minuto", reloj)
