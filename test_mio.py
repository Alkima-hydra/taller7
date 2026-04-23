import pytest
from tres_en_raya import TresEnRaya, JUGADOR_X, JUGADOR_O


class TestColocarPiezasJunior:

    def test_cuando_pieza_fuera_eje_x_lanza_excepcion(self):
        juego = TresEnRaya()
        error = None

        try:
            juego.colocar_pieza(5, 0)
        except ValueError as e:
            error = e

        assert error is not None
        assert str(error) == "Posición fuera del eje X"

    def test_cuando_x_es_negativo_lanza_excepcion(self):
        juego = TresEnRaya()
        error = None

        try:
            juego.colocar_pieza(-1, 0)
        except ValueError as e:
            error = e

        assert error is not None

    def test_cuando_pieza_fuera_eje_y_lanza_excepcion(self):
        juego = TresEnRaya()
        error = None

        try:
            juego.colocar_pieza(0, 5)
        except ValueError as e:
            error = e

        assert error is not None
        assert str(error) == "Posición fuera del eje Y"

    def test_cuando_y_es_negativo_lanza_excepcion(self):
        juego = TresEnRaya()
        error = None

        try:
            juego.colocar_pieza(0, -1)
        except ValueError as e:
            error = e

        assert error is not None

    def test_cuando_lugar_ocupado_lanza_excepcion(self):
        juego = TresEnRaya()
        error = None

        juego.colocar_pieza(0, 0)  # X pone pieza
        juego.colocar_pieza(1, 1)  # + pone pieza

        try:
            juego.colocar_pieza(0, 0)  # intenta poner donde ya hay
        except ValueError as e:
            error = e

        assert error is not None
        assert str(error) == "El lugar ya está ocupado"



class TestTurnosJunior:

    def test_primer_turno_siempre_es_de_X(self):
        juego = TresEnRaya()
        assert juego.jugador_actual == 'X'

    def test_si_X_jugo_entonces_le_toca_a_mas(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 0)  # juega X

        assert juego.jugador_actual == '+'

    def test_si_mas_jugo_entonces_le_toca_a_X(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 0)  # juega X
        juego.colocar_pieza(1, 0)  # juega +

        assert juego.jugador_actual == 'X'


class TestGanadorJunior:

    def test_sin_condicion_victoria_no_hay_ganador(self):
        juego = TresEnRaya()
        assert juego.ganador is None

    def test_jugador_gana_con_fila_horizontal_fila_0(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 0)  # X
        juego.colocar_pieza(1, 0)  # +
        juego.colocar_pieza(0, 1)  # X
        juego.colocar_pieza(1, 1)  # +
        juego.colocar_pieza(0, 2)  # X gana

        assert juego.ganador == 'X'

    def test_jugador_gana_con_fila_horizontal_fila_1(self):
        juego = TresEnRaya()

        juego.colocar_pieza(1, 0)  # X
        juego.colocar_pieza(0, 0)  # +
        juego.colocar_pieza(1, 1)  # X
        juego.colocar_pieza(0, 1)  # +
        juego.colocar_pieza(1, 2)  # X gana

        assert juego.ganador == 'X'

    def test_jugador_gana_con_columna_vertical_col_0(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 0)  # X
        juego.colocar_pieza(0, 1)  # +
        juego.colocar_pieza(1, 0)  # X
        juego.colocar_pieza(1, 1)  # +
        juego.colocar_pieza(2, 0)  # X gana

        assert juego.ganador == 'X'

    def test_jugador_gana_con_columna_vertical_col_2(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 2)  # X
        juego.colocar_pieza(0, 0)  # +
        juego.colocar_pieza(1, 2)  # X
        juego.colocar_pieza(1, 0)  # +
        juego.colocar_pieza(2, 2)  # X gana

        assert juego.ganador == 'X'

    def test_jugador_gana_con_diagonal_principal(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 0)  # X
        juego.colocar_pieza(0, 1)  # +
        juego.colocar_pieza(1, 1)  # X
        juego.colocar_pieza(0, 2)  # +
        juego.colocar_pieza(2, 2)  # X gana diagonal

        assert juego.ganador == 'X'

    def test_jugador_gana_con_diagonal_secundaria(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 2)  # X
        juego.colocar_pieza(0, 0)  # +
        juego.colocar_pieza(1, 1)  # X
        juego.colocar_pieza(1, 0)  # +
        juego.colocar_pieza(2, 0)  # X gana diagonal

        assert juego.ganador == 'X'

    def test_jugador_mas_tambien_puede_ganar(self):
        juego = TresEnRaya()

        juego.colocar_pieza(0, 0)  # X
        juego.colocar_pieza(1, 0)  # +
        juego.colocar_pieza(0, 1)  # X
        juego.colocar_pieza(1, 1)  # +
        juego.colocar_pieza(2, 0)  # X
        juego.colocar_pieza(1, 2)  # + gana

        assert juego.ganador == '+'
