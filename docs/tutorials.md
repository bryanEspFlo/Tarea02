# Tutorial

El *main* del programa *cuadrature.py* ejecuta un bucle *while* en el que se calcula el valor de la integral deseada hasta que los resultados converjan con un valor de tolerancia de $1.0 \cdot 10^{-6}$.

Con este proposito, se calculan los pesos y puntos de muestreo, se escalan y luego se calcula la integral implementando el metodo de la cuadratura Gaussiana. Por ultimo, se verifica si el valor de convergencia esta por debajo de la tolerancia, si es asi, se detiene el calculo y se imprime el resultado de la integral.

Codigo del *main*:
```python3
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
```

De esta forma, se obtiene el siguiente resultado:

	El valor de la integral, utilizando el metodo de cuadratura Gaussiana, es: 317.34424688999616.
	Con una tolerancia de 1.0x10^-6 y un N = 6.
