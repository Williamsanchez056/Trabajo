from enum import Enum

class CategoriaFicha(Enum):
    VELOCIDAD = "Velocidad/Agilidad"
    DANIO = "Daño/Poder"
    HASTE = "Haste (Prisa)"
    AGILITY = "Agility (Movimiento)"
    COMODIN = "Bufón"

class PaloPoker(Enum):
    PICAS = "Picas"
    DIAMANTES = "Diamantes"
    TREBOLES = "Tréboles"
    CORAZONES = "Corazones"