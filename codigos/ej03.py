class Nodo:
    def __init__(self, dato, sig):
        self.dato = dato
        self.sig = sig

class Pila:
    def __init__(self):
        self.tope = None
    def apilar(self, x):
        self.tope = Nodo(x, self.tope)   # el nuevo nodo pasa a ser el tope
    def desapilar(self):
        x = self.tope.dato
        self.tope = self.tope.sig
        return x
    def esta_vacia(self):
        return self.tope is None
    def contenido(self):                 # tope a la derecha
        letras, p = "", self.tope
        while p is not None:
            letras = p.dato + letras
            p = p.sig
        return letras

pila = Pila()
palabra = "TITICACA"
for letra in palabra:
    pila.apilar(letra)
    print("apilar", letra, "-> pila:", pila.contenido())

invertida = ""
while not pila.esta_vacia():
    letra = pila.desapilar()
    invertida += letra
    print("desapilar", letra, "-> pila:", pila.contenido() or "(vacia)")
print("Resultado:", invertida)
