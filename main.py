from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, Asesoria
from reservas import Reserva
from logger import registrar_log

def ejecutar():
    clientes = []
    servicios = [
        ReservaSala("Sala VIP"),
        AlquilerEquipo("Proyector"),
        Asesoria("Consultoría")
    ]

    # Simulación de operaciones
    for i in range(10):
        try:
            if i % 2 == 0:
                cliente = Cliente("Juan", "12345", "correo@test.com")
            else:
                cliente = Cliente("", "abc", "malcorreo")  # inválido

            clientes.append(cliente)

            servicio = servicios[i % 3]

            if i == 5:
                servicio = None  # error intencional

            reserva = Reserva(cliente, servicio, i - 3)

            reserva.confirmar()
            costo = reserva.procesar()

            print(f"Reserva exitosa: {costo}")

        except Exception as e:
            registrar_log(str(e))
            print(f"Error controlado: {e}")

if __name__ == "__main__":
    ejecutar()