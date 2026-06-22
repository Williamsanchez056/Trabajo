import random
from core.base_jugador import Jugador, Ficha
from core.enums import CategoriaFicha

class RuletaRusa(Jugador):
    def __init__(self, nombre: str, fichas: list[Ficha]):
        super().__init__(nombre, fichas)
        self.tambor: list[Ficha] = []
        self.guardia_cruzada = True

    def ataque_basico_m1(self):
        if self.verificar_aturdimiento(): return "Aturdido"
        if self.guardia_cruzada:
            return f"⚔️ {self.nombre} asesta un tajo rápido con el puñal (Fase de Guardia)."
        return f"{self.nombre} ataca torpemente (Tambor vacío/sin asegurar)."

    def cargar_fichas_suerte(self, cantidad: int):
        if self.verificar_aturdimiento(): return
        if cantidad < 1 or cantidad > 3:
            print("Solo puedes cargar entre 1 y 3 fichas.")
            return

        fichas_disponibles = [f for f in self.mano_fichas if not f.bloqueada and not f.en_deuda]
        if len(fichas_disponibles) < cantidad:
            print("No tienes suficientes fichas/vida disponibles.")
            return

        for i in range(cantidad):
            ficha = fichas_disponibles[i]
            ficha.bloqueada = True
            self.tambor.append(ficha)
        
        random.shuffle(self.tambor)
        self.guardia_cruzada = False
        print(f"[CARGA DE SUERTE] {self.nombre} cargó {cantidad} fichas. Vida actual: {self.salud_actual} hp.")

    def disparar_revolver(self):
        if self.verificar_aturdimiento(): return
        if not self.tambor:
            print(" El tambor está vacío. Volviendo a Guardia Cruzada.")
            self.guardia_cruzada = True
            return

        bala_ficha = self.tambor.pop(0)
        print(f"¡PUM! Disparando ficha: {bala_ficha.categoria.value}")

        if bala_ficha.categoria == CategoriaFicha.VELOCIDAD:
            print("[EFECTO]: Proyectil hiperveloz. Ralentización / Dash Libre.")
        elif bala_ficha.categoria == CategoriaFicha.DANIO:
            print("[EFECTO]: Bala pesada. Daño masivo a la postura rival.")
        else:
            print("[EFECTO]: Disparo estándar.")

        if not self.tambor:
            for f in self.mano_fichas:
                f.bloqueada = False
            self.guardia_cruzada = True
            print(f"Tambor vacío. {self.nombre} recupera su salud ({self.salud_actual} hp).")