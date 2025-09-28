#!/usr/bin/env python3.13

import numpy as np
from scipy.special import legendre

def funcIntegrando(varInd):
    """Computa y retorna el valor de la funcion del integrando en base a la variable introducida.

    Examples:
        >>> funcIntegrando(1.0)
        np.float64(0.09070257317431829)
        >>> funcIntegrando(2.0)
        np.float64(67.0272099812317)

    Args:
        varInd (float): La variable independiente de la funcion introducida por el usuario.

    Returns:
        (float): La imagen de la funcion.
    """
    return varInd**6 - (varInd**2 * np.sin(2*varInd))


def gaussxw(N):
    """Calcula los pesos y puntos de muestreo para el metodo de cuadratura Gaussiana.
    
    Examples:
        >>> gaussxw(1)
        (array([0.]), array([2.]))
        >>> gaussxw(3)
        (array([-0.77459667,  0.        ,  0.77459667]), array([0.55555556, 0.88888889, 0.55555556]))

    Args:
        N (int): El grado de los polinomios de legendre para la cuadratura Gaussiana.

    Returns:
       (ndarray): Dos arreglos con los puntos de muestreo o raices de la funcion y los pesos para la cuadratura Gaussiana.
    """
    x, w = np.polynomial.legendre.leggauss(N)
    
    return x, w


def gaussxwab(a, b, x, w):
    """Escala el intervalo predefinido de la cuadratura Gaussiana al deseado. 
    
    Examples:
        >>> gaussxwab(-2.0, 3.0, (np.array([-0.77459667,  0.        ,  0.77459667])), (np.array([0.55555556, 0.88888889, 0.55555556])))
        (array([-1.43649168,  0.5       ,  2.43649168]), array([1.3888889 , 2.22222223, 1.3888889 ]))

    Args:
        a (float): El limite inferior del intervalo de integracion.
        b (float): El limite superior del intervalo de integracion.
        x (ndarray): Arreglo con los puntos de muestreo.
        w (ndarray): Arreglo con los pesos.
    
    Returns:
        (ndarray): Arreglo con los puntos de muestreo y pesos para el intervalo escalado.
    """
    
    return 0.5 * (b - a) * x + 0.5 * (b + a), 0.5 * (b - a) * w


# Valor de tolerencia y valor de N inicial.
toleranciaI = 1.0e-6
N = 1

valorI = 1.0

# En esta parte se calcula el valor de la integral con diferentes valores de N hasta el valor de tolerancia.
while True:
    # Pesos y puntos de muestreo.
    x_N, w_N = gaussxw(N)

    # Escalando los pesos y puntos de muestreo.
    X_N, W_N = gaussxwab(1.0, 3.0, x_N, w_N)

    # Evaluando los puntos de muestreo en la funcion del integrando.
    f_XN = funcIntegrando(X_N)

    valorIntGauss = np.sum(np.multiply(W_N, f_XN))

    if np.abs(valorI - valorIntGauss)/valorI < toleranciaI:
        break
    else:
        valorI = valorIntGauss
        N += 1

print("El valor de la integral, utilizando el metodo de cuadratura Gaussiana, es: {}.".format(valorIntGauss))
print("Con una tolerancia de 1.0x10^-6 y un N = {}.".format(N))
