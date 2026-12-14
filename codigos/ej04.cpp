#include <iostream>
#include <string>
using namespace std;

struct Nodo {
    int dato;
    Nodo* sig;
};

void apilar(Nodo*& tope, int x) {
    Nodo* n = new Nodo;
    n->dato = x;
    n->sig = tope;
    tope = n;
}

int desapilar(Nodo*& tope) {
    Nodo* n = tope;
    int x = n->dato;
    tope = n->sig;
    delete n;
    return x;
}

// Evalua la expresion postfija (devuelve false si hay error)
bool evaluar(string expr, int& resultado) {
    Nodo* tope = NULL;
    int cantidad = 0;                       // elementos en la pila
    for (int i = 0; i < expr.size(); i++) {
        char c = expr[i];
        if (c >= '0' && c <= '9') {
            apilar(tope, c - '0');
            cantidad++;
        } else {
            if (cantidad < 2) return false; // faltan operandos
            int b = desapilar(tope);
            int a = desapilar(tope);
            cantidad--;
            if (c == '+') apilar(tope, a + b);
            else if (c == '-') apilar(tope, a - b);
            else apilar(tope, a * b);
        }
    }
    resultado = desapilar(tope);
    return true;
}

int main() {
    string pruebas[2] = {"53+2*", "5+"};
    for (int i = 0; i < 2; i++) {
        int r;
        if (evaluar(pruebas[i], r)) cout << pruebas[i] << " = " << r << endl;
        else cout << pruebas[i] << " -> Error: faltan operandos" << endl;
    }
    return 0;
}
