# Implementacion de la cuadratura Gaussiana en python

El metodo de la cuadratura Gaussiana se basa en lo siguiente:

\begin{align}
\int_{a}^{b} {\rm{d}}x f(x) \approx \sum_{k=1}^{N} w_{k} f(x_{k}).
\end{align}

Donde:

  + $w_{k}$ son los pesos.
  + $x_{k}$ son los puntos de muestreo y las raices de los polinomios de Legendre de grado $N$.

Importando *legendre* de la biblioteca *scipy.special* se generan los pesos y los puntos de muestreo solamente indicando el grado del polinomio *N*.

Este metodo tiene el inconveniente de que, de base, solo se aplica para un intervalo de -1 a 1. Afortunadamente es posible escalar este intervalo a uno deseado simplemenete modificando los pesos y puntos de muestreo.
