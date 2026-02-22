
A continuación se presenta la red sencilla implementada para nuestro tranajo de investigación. Esta consiste en una topología en estrella 
compuesta por cuatro nodos: tres terminales finales (Alice, Bob y Charlie) y un nodo central que actúa como repetidor e infraestructura de 
interconexión. El objetivo principal de este diseño es facilitar el teletransporte cuántico entre cualquier pareja de nodos de la red, completando 
un ciclo total de seis rutas de comunicación bidireccional. En este modelo, el repetidor central gestiona el enrutamiento de la información sin 
alterar la naturaleza cuántica de los datos, permitiendo que un emisor transmita el estado de un qubit a un receptor distante mediante el uso de 
pares entrelazados y canales clásicos de apoyo.



Nota sobre la interpretación de resultados: Al ejecutar la simulación, observará que el "Resultado de la medición" final en los nodos receptores
varía aleatoriamente entre 0 y 1 en cada una de las 6 rutas.

Dado que el qubit original del emisor se prepara en un estado de superposición, la teoría cuántica dicta que el estado teletransportado mantiene 
esa naturaleza probabilística. El hecho de que Bob o Charlie obtengan valores aleatorios al medir confirma que el protocolo de teletransporte ha 
preservado la coherencia cuántica del estado original a través de la red, reconstruyéndolo fielmente antes de la medición final.



Por último, para la ejecución del código es necesario disponer de QuNetSim instalado. Por ello, se ofrece un enlace a su tutorial de descarga:

https://tqsd.github.io/QuNetSim/quick_start.html