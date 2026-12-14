#include <iostream>
using namespace std;

struct Arbol {
    int clave;
    Arbol* izq;
    Arbol* der;
};

Arbol* insertar(Arbol* r, int x) {
    if (r == NULL) return new Arbol{x, NULL, NULL};
    if (x < r->clave) r->izq = insertar(r->izq, x);
    else if (x > r->clave) r->der = insertar(r->der, x);
    return r;
}

// Nodos en el camino mas largo desde la raiz
int altura(Arbol* r) {
    if (r == NULL) return 0;
    int hi = altura(r->izq), hd = altura(r->der);
    return 1 + (hi > hd ? hi : hd);
}

int minimo(Arbol* r) {              // el menor esta siempre a la izquierda
    while (r->izq != NULL) r = r->izq;
    return r->clave;
}

int maximo(Arbol* r) {              // el mayor esta siempre a la derecha
    while (r->der != NULL) r = r->der;
    return r->clave;
}

void mostrar(int orden[], int tam) {
    Arbol* raiz = NULL;
    for (int i = 0; i < tam; i++) raiz = insertar(raiz, orden[i]);
    cout << "Altura: " << altura(raiz) << ", minimo: " << minimo(raiz)
         << ", maximo: " << maximo(raiz) << endl;
}

int main() {
    int a[7] = {50, 30, 70, 20, 40, 60, 80};
    int b[7] = {20, 30, 40, 50, 60, 70, 80};
    cout << "Orden 1 -> "; mostrar(a, 7);
    cout << "Orden 2 -> "; mostrar(b, 7);
    return 0;
}
