# Clase Evento para representar un evento en el calendario
class Evento:
    def __init__(self, titulo, fecha, descripcion=""):
        self.titulo = titulo
        self.fecha = fecha  # formato: 'YYYY-MM-DD'
        self.descripcion = descripcion

    def __str__(self):
        return f"{self.fecha}: {self.titulo} - {self.descripcion}"

# Clase Calendario para gestionar los eventos
class Calendario:
    def __init__(self):
        self.eventos = []

    def agregar_evento(self, evento):
        self.eventos.append(evento)
        print(f"Evento '{evento.titulo}' agregado para {evento.fecha}.")

    def mostrar_eventos(self):
        if not self.eventos:
            print("No hay eventos en el calendario.")
            return
        print("Eventos en el calendario:")
        for evento in sorted(self.eventos, key=lambda e: e.fecha):
            print(evento)

    def buscar_eventos_por_fecha(self, fecha):
        encontrados = [e for e in self.eventos if e.fecha == fecha]
        if encontrados:
            print(f"Eventos para {fecha}:")
            for evento in encontrados:
                print(evento)
        else:
            print(f"No hay eventos para la fecha {fecha}.")

class Validando:
    def fecha(self, dia, mes, year):
        return self.__dia_valido(dia, mes, year) and self.__mes_valido(mes) and self.__year_valido(year)

    def __dia_valido(self, dia, mes, year):
        if dia < 1:
            return False
        dias_por_mes = [31, 29 if self.__bisiesto(year) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if mes < 1 or mes > 12:
            return False
        return dia <= dias_por_mes[mes - 1]

    def __mes_valido(self, mes):
        return 1 <= mes <= 12

    def __year_valido(self, year):
        return year > 0

    def __bisiesto(self, year):
        return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

# Ejemplo de uso
if __name__ == "__main__":
    calendario = Calendario()
    calendario.mostrar_eventos()
    calendario.buscar_eventos_por_fecha("2025-09-20")

    validador = Validando()
    print(validador.fecha(29, 2, 2024))  # True (bisiesto)
    print(validador.fecha(29, 2, 2023))  # False (no bisiesto)
    print(validador.fecha(31, 4, 2025))  # False (abril tiene 30 días)
    print(validador.fecha(15, 8, 2025))  # True