from core.enums import CategoriaFicha
from core.base_jugador import Ficha
from clases.ruleta_rusa import RuletaRusa
from clases.blackjack import Blackjack
from clases.pool import Pool
from clases.el_chester import ElChester

def generar_fichas_demo():
    return [
        Ficha(1, CategoriaFicha.DANIO, 10),
        Ficha(2, CategoriaFicha.VELOCIDAD, 5),
        Ficha(3, CategoriaFicha.HASTE, 1.2),
        Ficha(4, CategoriaFicha.DANIO, 10),
    ]

if __name__ == "__main__":
    print("=== EJECUTANDO SISTEMA MODULAR DE APUESTAS ===")
    

    print("\n--- TEST: RULETA RUSA ---")
    p1 = RuletaRusa("Slayer Azar", generar_fichas_demo())
    p1.cargar_fichas_suerte(2)
    p1.disparar_revolver()


    print("\n--- TEST: BLACKJACK ---")
    p2 = Blackjack("Dealer 21", generar_fichas_demo())
    p2.ataque_pesado_m2()
    p2.ataque_debil_m1()

    print("\n--- TEST: POOL ---")
    p3 = Pool("Gambito Billar", generar_fichas_demo())
    p3.disparar_bola_m2()
    p3.apuesta_de_posicion_teleport()

    print("\n--- TEST: EL CHESTER ---")
    p4 = ElChester("Dealer Caos", generar_fichas_demo())
    print(p4.ataque_cartas_m1())
    p4.activar_ruleta_de_palos()
    p4.recibir_golpe_en_bufon()