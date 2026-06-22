import random
from core.base_jugador import Jugador, Ficha

class Pool(Jugador):
    def __init__(self, nombre: str, fichas: list[Ficha]):
        super().__init__(nombre, fichas)
        self.bolas_activas = {}
        self.generar_bolas_iniciales()

    def generar_bolas_iniciales(self):
        numeros = random.sample(range(1, 11), 3)
        self.bolas_activas = {num: "Mano" for num in numeros}
        print(f"Bolas en la mano trasera: {list(self.bolas_activas.keys())}")

    def disparar_bola_m2(self):
        if self.verificar_aturdimiento(): return
        bolas_en_mano = [n for n, estado in self.bolas_activas.items() if estado == "Mano"]
        
        if not bolas_en_mano:
            print("No te quedan bolas en la mano.")
            return
        
        bola_a_lanzar = bolas_en_mano[0]
        self.bolas_activas[bola_a_lanzar] = "Mapa"
        print(f"[M2] Lanzaste la bola #{bola_a_lanzar} al mapa.")

    def apuesta_de_posicion_teleport(self):
        if self.verificar_aturdimiento(): return
        bolas_en_mapa = [n for n, estado in self.bolas_activas.items() if estado == "Mapa"]
        
        if not bolas_en_mapa:
            print("No hay bolas en el mapa.")
            return

        bola_destino = max(bolas_en_mapa)
        ficha_derecha = self.mano_fichas[-1]
        ficha_derecha.bloqueada = True
        
        print(f"[TELEPORT] Teletransportado a la bola #{bola_destino}.")
        print(f"Ficha derecha {ficha_derecha.id} teñida de GRIS. Vida actual: {self.salud_actual}")
        
        ficha_derecha.bloqueada = False # Recuperación simulada

    def recibir_parry_enemigo(self, numero_bola: int):
        if numero_bola in self.bolas_activas:
            print(f"¡PARRY! La bola #{numero_bola} se fragmentó.")
            del self.bolas_activas[numero_bola]
            
            ficha_disponible = next((f for f in self.mano_fichas if not f.en_deuda and not f.bloqueada), None)
            if ficha_disponible:
                ficha_disponible.en_deuda = True
                print(f"[CANDADO DE DEUDA] Ficha #{ficha_disponible.id} bloqueada por recompra.")
                
                nuevos_numeros = [n for n in range(1, 11) if n not in self.bolas_activas]
                nueva_bola = random.choice(nuevos_numeros)
                self.bolas_activas[nueva_bola] = "Mano"
                print(f"🎱 Nueva bola #{nueva_bola} lista bajo deuda.")