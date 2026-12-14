#include <iostream>
using namespace std;

struct Nodo {
    int dato;
    Nodo* sig;
};

int main() {
    int n = 7, k = 3;

    // Crear la lista circular 1..7
    Nodo* primero = new Nodo{1, NULL};
    Nodo* p = primero;
    for (int i = 2; i <= n; i++) {
        p->sig = new Nodo{i, NULL};
        p = p->sig;
    }
    p->sig = primero;               // el ultimo apunta al primero

    // p esta en el ultimo nodo (justo antes del 1)
    cout << "Orden de eliminacion: ";
    while (p->sig != p) {           // mientras haya mas de un nodo
        for (int i = 1; i < k; i++) p = p->sig;  // avanza k-1 pasos
        Nodo* borrar = p->sig;      // el k-esimo se elimina
        cout << borrar->dato << " ";
        p->sig = borrar->sig;
        delete borrar;
    }
    cout << endl << "Sobreviviente: " << p->dato << endl;
    return 0;
}
