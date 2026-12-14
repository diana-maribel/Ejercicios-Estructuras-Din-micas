from collections import deque

cursos = ["Fundamentos de Programación", "Matemática Discreta",
          "Estructura de Datos", "Teoría de Grafos",
          "Análisis de Algoritmos", "Base de Datos"]

aristas = [("Fundamentos de Programación", "Estructura de Datos"),
           ("Matemática Discreta", "Estructura de Datos"),
           ("Matemática Discreta", "Teoría de Grafos"),
           ("Estructura de Datos", "Análisis de Algoritmos"),
           ("Estructura de Datos", "Base de Datos"),
           ("Teoría de Grafos", "Análisis de Algoritmos")]

def kahn(cursos, aristas):
    sucesores = {c: [] for c in cursos}
    grado = {c: 0 for c in cursos}          # grado de entrada
    for a, b in aristas:
        sucesores[a].append(b)
        grado[b] += 1
    cola = deque(c for c in cursos if grado[c] == 0)
    orden = []
    while cola:
        u = cola.popleft()
        orden.append(u)
        for v in sucesores[u]:              # descuenta a los sucesores
            grado[v] -= 1
            if grado[v] == 0:
                cola.append(v)
    if len(orden) < len(cursos):            # sobraron cursos: hay ciclo
        return None
    return orden

orden = kahn(cursos, aristas)
print("Orden válido:", ", ".join(orden))

aristas.append(("Análisis de Algoritmos", "Fundamentos de Programación"))
if kahn(cursos, aristas) is None:
    print("El plan contiene un ciclo")
