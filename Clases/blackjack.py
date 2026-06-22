import time
from core.base_jugador import Jugador, Ficha
from core.enums import CategoriaFicha

class Blackjack(Jugador):
    def __init__(self, nombre: str, fichas: list[Ficha]):
        super().__init__(nombre, fichas)
        self.contador = 0
        self.cooldown_ataque_pesado = 4.0
        self.ultimo_ataque_pesado_time = 0.0

    def obtener_cooldown_reducido(self) -> float:
        num_haste = sum(1 for f in self.mano_fichas if f.categoria == CategoriaFicha.HASTE and not f.bloqueada)
        reduccion = num_haste * 0.5
        return max(1.5, self.cooldown_ataque_pesado - reduccion)

    def ataque_debil_m1(self):
        if self.verificar_aturdimiento(): return
        self.contador -= 3
        print(f"🤺 [Golpe de Ajuste M1] (-3) -> Contador Actual: {self.contador}")
        self._evaluar_contador()

    def ataque_pesado_m2(self):
        if self.verificar_aturdimiento(): return
        
        tiempo_actual = time.time()
        cd_real = self.obtener_cooldown_reducido()
        if tiempo_actual - self.ultimo_ataque_pesado_time < cd_real:
            print(f"Cooldown activo. Espera {cd_real - (tiempo_actual - self.ultimo_ataque_pesado_time):.1f}s")
            return

        self.ultimo_ataque_pesado_time = tiempo_actual
        self.contador += 6
        print(f"🦿 [Golpe de Valor M2] (+6) -> Contador Actual: {self.contador}")
        self._evaluar_contador()

    def _evaluar_contador(self):
        if self.contador == 21:
            print("¡MANO PERFECTA (21)! El bastón brilla en DORADO. Próximo ataque rompe postura.")
        elif self.contador > 21:
            print("¡BUST! Te pasaste de 21.")
            self.aturdido = True
            self.tiempo_aturdimiento = time.time() + 3.0
            self.contador = 0
            print(f"{self.nombre} está STUNNEADO por 3 segundos de rodillas.")

    def liberar_21(self):
        if self.contador == 21:
            print("🔱 ¡EJECUTANDO ROMPE-POSTURA 100%! El contador vuelve a 0.")
            self.contador = 0