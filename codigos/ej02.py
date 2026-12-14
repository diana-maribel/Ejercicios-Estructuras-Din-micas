class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.sig = None

def eliminar(cab, x):
    if cab is None:              # (a) lista vacia
        return None
    if cab.dato == x:            # (b) x esta en la cabeza
        return cab.sig
    p = cab
    while p.sig is not None and p.sig.dato != x:
        p = p.sig
    if p.sig is not None:        # se encontro x: se salta ese nodo
        p.sig = p.sig.sig
    return cab                   # (c) si no estaba, queda igual

def crear(valores):
    cab = None
    for v in reversed(valores):
        n = Nodo(v)
        n.sig = cab
        cab = n
    return cab

def mostrar(cab):
    texto = ""
    while cab is not None:
        texto += str(cab.dato) + " -> "
        cab = cab.sig
    print(texto + "None")

lista = crear([10, 20, 30])
lista = eliminar(lista, 20); mostrar(lista)   # 10 -> 30
lista = eliminar(lista, 99); mostrar(lista)   # sin cambios
lista = eliminar(lista, 10); mostrar(lista)   # elimina la cabeza
mostrar(eliminar(None, 5))                    # lista vacia
