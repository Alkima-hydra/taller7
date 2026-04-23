# ============================================================
# PRUEBAS - Limpias, optimizadas y bien estructuradas
# ============================================================

import pytest
from tres_en_raya import TresEnRaya, JUGADOR_X, JUGADOR_O


@pytest.fixture
def juego():
    return TresEnRaya()


def hacer_jugadas(juego, jugadas_ganador, jugadas_perdedor):
    """Intercala movimientos: ganador y perdedor por turnos."""
    for i, mov in enumerate(jugadas_ganador):
        juego.colocar_pieza(*mov)
        if i < len(jugadas_perdedor):
            juego.colocar_pieza(*jugadas_perdedor[i])


# -----------------------------------------------------------
# REQUERIMIENTO 1: Validación de posición en el tablero
# -----------------------------------------------------------

class TestColocarPiezas:

    @pytest.mark.parametrize("x, descripcion", [
        (-1, "X negativo"),
        (3,  "X mayor que 2"),
        (99, "X muy grande"),
    ])
    def test_lanza_excepcion_si_x_fuera_de_limite(self, juego, x, descripcion):
        with pytest.raises(ValueError, match="Posición fuera del eje X"):
            juego.colocar_pieza(x, 0)

    @pytest.mark.parametrize("y, descripcion", [
        (-1, "Y negativo"),
        (3,  "Y mayor que 2"),
        (99, "Y muy grande"),
    ])
    def test_lanza_excepcion_si_y_fuera_de_limite(self, juego, y, descripcion):
        with pytest.raises(ValueError, match="Posición fuera del eje Y"):
            juego.colocar_pieza(0, y)

    def test_lanza_excepcion_al_ocupar_casilla_tomada(self, juego):
        juego.colocar_pieza(0, 0)
        juego.colocar_pieza(1, 1)

        with pytest.raises(ValueError, match="El lugar ya está ocupado"):
            juego.colocar_pieza(0, 0)


# -----------------------------------------------------------
# REQUERIMIENTO 2: Gestión de turnos
# -----------------------------------------------------------

class TestTurnos:

    def test_primer_turno_es_del_jugador_x(self, juego):
        assert juego.jugador_actual == JUGADOR_X

    def test_tras_jugada_de_x_turno_pasa_a_o(self, juego):
        juego.colocar_pieza(0, 0)
        assert juego.jugador_actual == JUGADOR_O

    def test_tras_jugada_de_o_turno_regresa_a_x(self, juego):
        juego.colocar_pieza(0, 0)
        juego.colocar_pieza(1, 1)
        assert juego.jugador_actual == JUGADOR_X


# -----------------------------------------------------------
# REQUERIMIENTO 3: Condición de victoria
# -----------------------------------------------------------

class TestGanador:

    def test_no_hay_ganador_en_tablero_vacio(self, juego):
        assert juego.ganador is None

    @pytest.mark.parametrize("fila, jugadas_x, jugadas_bloqueo", [
        (0, [(0,0),(0,1),(0,2)], [(1,0),(1,1)]),
        (1, [(1,0),(1,1),(1,2)], [(0,0),(0,1)]),
        (2, [(2,0),(2,1),(2,2)], [(0,0),(0,1)]),
    ])
    def test_x_gana_por_fila_horizontal(self, juego, fila, jugadas_x, jugadas_bloqueo):
        hacer_jugadas(juego, jugadas_x, jugadas_bloqueo)
        assert juego.ganador == JUGADOR_X

    @pytest.mark.parametrize("columna, jugadas_x, jugadas_bloqueo", [
        (0, [(0,0),(1,0),(2,0)], [(0,1),(1,1)]),
        (1, [(0,1),(1,1),(2,1)], [(0,0),(1,0)]),
        (2, [(0,2),(1,2),(2,2)], [(0,0),(1,0)]),
    ])
    def test_x_gana_por_columna_vertical(self, juego, columna, jugadas_x, jugadas_bloqueo):
        hacer_jugadas(juego, jugadas_x, jugadas_bloqueo)
        assert juego.ganador == JUGADOR_X

    def test_x_gana_por_diagonal_principal(self, juego):
        hacer_jugadas(juego, [(0,0),(1,1),(2,2)], [(0,1),(0,2)])
        assert juego.ganador == JUGADOR_X

    def test_x_gana_por_diagonal_secundaria(self, juego):
        hacer_jugadas(juego, [(0,2),(1,1),(2,0)], [(0,0),(0,1)])
        assert juego.ganador == JUGADOR_X

    def test_jugador_o_tambien_puede_ganar(self, juego):
        juego.colocar_pieza(0, 0)  # X
        juego.colocar_pieza(1, 0)  # +
        juego.colocar_pieza(0, 1)  # X
        juego.colocar_pieza(1, 1)  # +
        juego.colocar_pieza(2, 0)  # X (no ganó)
        juego.colocar_pieza(1, 2)  # + gana horizontal

        assert juego.ganador == JUGADOR_O
