import random
from core.base_jugador import Jugador, Ficha
from core.enums import CategoriaFicha, PaloPoker

class ElChester(Jugador):
    def __init__(self, nombre: str, fichas: list[Ficha]):
        super().__init__(nombre, fichas)
        self.clics_intercalados = 0
        self.ruleta_activa = False
        self.palo_actual = None
        self.fichas_respaldo_reales = []

    def ataque_cartas_m1(self):
        if self.verificar_aturdimiento(): return
        self.clics_intercalados += 1
        
        patron = "Lineal" if self.clics_intercalados % 2 != 0 else "Abanico"
        print(f"[M1 Naipes] Ráfaga en patrón: {patron}")
        
        if random.random() < 0.70:
            return "⬜ Carta Boca Arriba: Daño plano perforante."
        else:
            palo_efecto = random.choice(["♠️", "♦️", "♣️", "♥️"])
            return f"⬛ Carta Boca Abajo (Trampa): ¡Revela {palo_efecto}! Control de masas."

    def activar_ruleta_de_palos(self):
        print("[RULETA DE PALOS] Cargando habilidad de azar...")
        self.ruleta_activa = True
        self.palo_actual = random.choice(list(PaloPoker))
        
        self.fichas_respaldo_reales = list(self.mano_fichas)
        self.mano_fichas = [Ficha(i, CategoriaFicha.COMODIN, 0) for i in range(5)]
        
        print(f"¡TRANSFORMACIÓN! Estilo asignado: **{self.palo_actual.value}**")
        print(f"Obtienes 5 Fichas de Bufón como escudo mecánico.")

    def recibir_golpe_en_bufon(self):
        if self.ruleta_activa and self.mano_fichas:
            self.mano_fichas.pop()
            print(f"Escudo golpeado. Fichas de Bufón restantes: {len(self.mano_fichas)}")
            if not self.mano_fichas:
                print("Escudo destruido. Transformación cancelada.")
                self.mano_fichas = self.fichas_respaldo_reales
                self.ruleta_activa = False