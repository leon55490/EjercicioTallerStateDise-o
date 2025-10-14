from enum import Enum

from celuinteligente.estado_reloj import EstadoReloj
from celuinteligente.estado_normal import EstadoNormal
from celuinteligente.estado_ejercicio import EstadoEjercicio
from celuinteligente.estado_reposo import EstadoReposo


class Modo(Enum):
    """
    Formas de uso de un reloj inteligente.
    """
    NORMAL = 1
    EJERCICIO = 2
    REPOSO = 3


class Reloj:
    def __init__(self, material: str):
        self.material = material
        self._modo_actual = None
        self.color_fondo = "blanco"
        self._medidas = {}
        
        # Inicializar en modo normal
        self.cambiar_modo(Modo.NORMAL)

    def mostrar_mensaje(self, mensaje: str, tipo_mensaje: str):
        """
        Muestra un mensaje enviado por el celular.
        Dependiendo del modo puede mostrar (o no) algunos tipos de mensajes.
        Delega el comportamiento al estado actual.
        """
        self._modo_actual.mostrar_mensaje(self, mensaje, tipo_mensaje)

    def cambiar_modo(self, nuevo_modo: Modo):
        """
        Cambia el modo del reloj, lo que cambia su estado interno.
        
        Args:
            nuevo_modo: El nuevo modo a establecer
        """
        if nuevo_modo == Modo.NORMAL:
            self._modo_actual = EstadoNormal()
        elif nuevo_modo == Modo.EJERCICIO:
            self._modo_actual = EstadoEjercicio()
        elif nuevo_modo == Modo.REPOSO:
            self._modo_actual = EstadoReposo()
        
        # Actualizar el color de fondo según el estado
        self.color_fondo = self._modo_actual.mostrar_fondo()

    def obtener_medida(self, nombre_medida: str) -> float:
        """
        Obtener el valor de alguna medida para mostrarlo en el celular.
        Delega el comportamiento al estado actual.
        """
        return self._modo_actual.obtener_medida(self, nombre_medida)

    def adicionar_medida(self, nombre_medida: str, valor: float):
        """
        Adiciona una medida al reloj.
        Delega el comportamiento al estado actual.
        """
        self._modo_actual.adicionar_medida(self, nombre_medida, valor)
    
    def get_medidas(self):
        """
        Método protegido para acceder a las medidas desde los estados.
        """
        return self._medidas
    
    def mostrar_fondo(self) -> str:
        """
        Retorna el color de fondo actual del reloj.
        """
        return self.color_fondo
        