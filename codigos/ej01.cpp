#include <iostream>
using namespace std;

struct Nodo {
    int dato;
    Nodo* sig;
};

// Agrega un nodo al final de la lista
Nodo* insertar_final(Nodo* cab, int x) {
    Nodo* n = new Nodo;
    n->dato = x;
    n->sig = NULL;
    if (cab == NULL) return n;       // lista vacia: el nuevo es la cabeza
    Nodo* p = cab;
    while (p->sig != NULL) p = p->sig;  // llega al ultimo nodo
    p->sig = n;
    return cab;
}

// Cuenta los nodos de la lista
int contar(Nodo* cab) {
    int total = 0;
    for (Nodo* p = cab; p != NULL; p = p->sig) total++;
    return total;
}

int main() {
    int temps[5] = {12, 9, 4, -2, -5};
    Nodo* cab = NULL;
    for (int i = 0; i < 5; i++) cab = insertar_final(cab, temps[i]);

    for (Nodo* p = cab; p != NULL; p = p->sig) cout << p->dato << " -> ";
    cout << "NULL" << endl;
    cout << "Total de nodos: " << contar(cab) << endl;
    return 0;
}
