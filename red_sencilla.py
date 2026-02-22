from qunetsim.components import Host, Network
from qunetsim.objects import Qubit, Logger
import numpy as np

Logger.DISABLED = True  # Apagar logs para que no molesten

# Protocolo que corre el emisor (en este caso, Alice)
def protocolo_emisor(host_emisor, id_receptor):
    # Crear un qubit que vamos a teletransportar
    qubit_original = Qubit(host_emisor)

    # Lo pongo en superposición con una Hadamard
    qubit_original.H()
    print(f"{host_emisor.host_id}: Qubit preparado en estado |+>")

    # Crear y compartir un par EPR con el receptor
    print(f"{host_emisor.host_id}: Generando par EPR con {id_receptor}...")
    id_entrelazado, _ = host_emisor.send_epr(id_receptor, await_ack=True)
    qubit_entrelazado = host_emisor.get_epr(id_receptor, id_entrelazado)

    # Operaciones cuánticas para preparar el teletransporte
    qubit_original.cnot(qubit_entrelazado)  # el qubit original controla al entrelazado -> CNot
    qubit_original.H()  # Otra Hadamard antes de medir

    # Medir los qubits
    medicion_1 = qubit_original.measure()
    medicion_2 = qubit_entrelazado.measure()
    print(f"{host_emisor.host_id}: Medido. Resultados: m1={medicion_1}, m2={medicion_2}. Enviando bits clásicos...")

    # Enviar los bits clásicos con los resultados
    host_emisor.send_classical(id_receptor, f"{medicion_1}{medicion_2}", await_ack=True)


# Protocolo que corre el receptor (en este caso, Bob)
def protocolo_receptor(host_receptor, id_emisor):
    # Obtener el qubit entrelazado
    qubit_receptor = host_receptor.get_epr(id_emisor, wait=15)

    # Esperar y leer los bits clásicos
    mensajes = host_receptor.get_classical(id_emisor, wait=15)

    if len(mensajes) > 0:
        contenido = mensajes[0].content
        bit_1, bit_2 = int(contenido[0]), int(contenido[1])
        print(f"{host_receptor.host_id}: Recibí bits clásicos {bit_1}{bit_2}. Aplicando correcciones...")

        if bit_2 == 1:
            qubit_receptor.X()
        if bit_1 == 1:
            qubit_receptor.Z()

        # Finalmente medimos el qubit recibido
        resultado = qubit_receptor.measure()
        print(f"{host_receptor.host_id}: Medí el qubit teletransportado. Resultado: {resultado}")
    else:
        print(f"{host_receptor.host_id}: No llegaron los bits clásicos a tiempo.")


def main():
    red = Network.get_instance()
    nodos = ['A', 'B', 'C', 'Repetidor']

    # Topología estrella, todos conectados al repetidor
    red.generate_topology(nodos, 'star')
    red.start(nodos)

    # Crear los hosts
    hosts = {
        'A': red.get_host('A'),
        'B': red.get_host('B'),
        'C': red.get_host('C')
    }

    print("\n --- Simulación: Teletransporte Cuántico (pasando por el Repetidor) --- ")

    pares_transferencias = [('A', 'B'), ('A', 'C'), ('B', 'A'), ('B', 'C'), ('C', 'A'), ('C', 'B')]

    for id_emisor, id_receptor in pares_transferencias:
        print(f"\nIniciando teletransporte de {id_emisor} a {id_receptor}...")
        emisor = hosts[id_emisor]
        receptor = hosts[id_receptor]
        emisor.run_protocol(protocolo_emisor, (id_receptor,))
        receptor.run_protocol(protocolo_receptor, (id_emisor,), blocking=True)  # Bloqueante para hacer una a la vez

    red.stop(True)
    print(" --- Fin de la simulación --- \n")


if __name__ == '__main__':
    main()
