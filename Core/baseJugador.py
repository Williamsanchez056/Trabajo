import time
from core.enums import CategoriaFicha

class Ficha:
    def __init__(self, id_ficha: int, categoria: CategoriaFicha, valor_pasivo: float):
        self.id = id_ficha
        self.categoria = categoria
        self.valor_pasivo = valor_pasivo
        self.bloqueada = False
        self.en_deuda = False

    def __repr__(self):
        estado = "🔒" if self.bloqueada else ("❌" if self.en_deuda else "✅")
        return f"[{self.categoria.name} #{self.id} {estado}]"

class Jugador:
    def __init__(self, nombre: str, fichas_iniciales: list[Ficha]):
        self.nombre = nombre
        self.mano_fichas = fichas_iniciales  # Las fichas representan la barra de vida
        self.postura_enemiga_rompible = 100
        self.aturdido = False
        self.tiempo_aturdimiento = 0.0

    @property
    def salud_maxima(self) -> int:
        return len(self.mano_fichas)

    @property
    def salud_actual(self) -> int:
        # La vida actual son las fichas no bloqueadas ni en deuda
        return sum(1 for f in self.mano_fichas if not f.bloqueada and not f.en_deuda)

    def verificar_aturdimiento(self) -> bool:
        if self.aturdido and time.time() > self.tiempo_aturdimiento:
            self.aturdido = False
            print(f"{self.nombre} ya no está aturdido.")
        return self.aturdido