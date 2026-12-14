class Arbol:
    def __init__(self, clave):
        self.clave = clave
        self.izq = None
        self.der = None

def insertar(r, x):
    if r is None:
        return Arbol(x)
    if x < r.clave:
        r.izq = insertar(r.izq, x)
    elif x > r.clave:
        r.der = insertar(r.der, x)
    return r

def inorden(r):      # izquierda - raiz - derecha
    return inorden(r.izq) + [r.clave] + inorden(r.der) if r else []

def preorden(r):     # raiz - izquierda - derecha
    return [r.clave] + preorden(r.izq) + preorden(r.der) if r else []

def postorden(r):    # izquierda - derecha - raiz
    return postorden(r.izq) + postorden(r.der) + [r.clave] if r else []

raiz = None
for x in [50, 30, 70, 20, 40, 60, 80]:
    raiz = insertar(raiz, x)

print("Inorden:  ", *inorden(raiz))
print("Preorden: ", *preorden(raiz))
print("Postorden:", *postorden(raiz))
