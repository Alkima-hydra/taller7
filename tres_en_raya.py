JUGADOR_X = 'X'
JUGADOR_O = '+'


class TresEnRaya:
    def __init__(self):
        self.tablero = [[None] * 3 for _ in range(3)]
        self.jugador_actual = JUGADOR_X
        self.ganador = None
        self.total_movimientos = 0

    def colocar_pieza(self, x, y):
        if x < 0 or x > 2:
            raise ValueError("Posición fuera del eje X")
        if y < 0 or y > 2:
            raise ValueError("Posición fuera del eje Y")
        if self.tablero[x][y] is not None:
            raise ValueError("El lugar ya está ocupado")

        self.tablero[x][y] = self.jugador_actual
        self.total_movimientos += 1
        self.ganador = self._verificar_ganador()

        if not self.ganador:
            self.jugador_actual = JUGADOR_O if self.jugador_actual == JUGADOR_X else JUGADOR_X

    def _verificar_ganador(self):
        b = self.tablero

        # Horizontales
        for i in range(3):
            if b[i][0] and b[i][0] == b[i][1] == b[i][2]:
                return b[i][0]

        # Verticales
        for j in range(3):
            if b[0][j] and b[0][j] == b[1][j] == b[2][j]:
                return b[0][j]

        # Diagonal principal
        if b[0][0] and b[0][0] == b[1][1] == b[2][2]:
            return b[0][0]

        # Diagonal secundaria
        if b[0][2] and b[0][2] == b[1][1] == b[2][0]:
            return b[0][2]

        return None

    def es_empate(self):
        return self.total_movimientos == 9 and not self.ganador

    def reiniciar(self):
        self.__init__()


def imprimir_tablero(tablero):
    print("\n  0   1   2")
    for i, fila in enumerate(tablero):
        celdas = [celda if celda else "·" for celda in fila]
        print(f"{i} {' | '.join(celdas)}")
        if i < 2:
            print("  ---------")
    print()


def jugar():
    juego = TresEnRaya()
    print("=== TRES EN RAYA ===")
    print("Ingresa fila y columna (0-2). Ejemplo: 0 1\n")

    while True:
        imprimir_tablero(juego.tablero)
        print(f"Turno del jugador: {juego.jugador_actual}")

        try:
            entrada = input("Fila y columna: ").strip().split()
            x, y = int(entrada[0]), int(entrada[1])
            juego.colocar_pieza(x, y)
        except (ValueError, IndexError) as e:
            print(f"Movimiento invalido: {e}\n")
            continue

        if juego.ganador:
            imprimir_tablero(juego.tablero)
            print(f"Gano el jugador {juego.ganador}!")
            break

        if juego.es_empate():
            imprimir_tablero(juego.tablero)
            print("Empate!")
            break


if __name__ == "__main__":
    jugar()
