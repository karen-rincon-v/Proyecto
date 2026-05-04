from excepciones import ReservaException, ServicioNoDisponibleException

class Reserva:
    def __init__(self, cliente, servicio, duracion):
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "PENDIENTE"

    def confirmar(self):
        if self.duracion <= 0:
            raise ReservaException("Duración inválida")
        self.estado = "CONFIRMADA"

    def cancelar(self):
        self.estado = "CANCELADA"

    def procesar(self):
        try:
            if not self.servicio:
                raise ServicioNoDisponibleException("Servicio no disponible")

            costo = self.servicio.calcular_costo(self.duracion)

        except Exception as e:
            raise ReservaException("Error procesando reserva") from e
        else:
            return costo
        finally:
            print("Proceso de reserva ejecutado")