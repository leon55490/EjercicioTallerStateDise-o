from enum import Enum
from abc import ABC, abstractmethod

from celuinteligente.excepciones import RelojException


class Modo(Enum):
    """
    Formas de uso de un reloj inteligente.
    """
    NORMAL = 1
    EJERCICIO = 2
    REPOSO = 3


class ModoReloj(ABC):
    @abstractmethod
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        pass

    @abstractmethod
    def obtener_medida(self, reloj, nombre_medida: str):
        pass

    @abstractmethod
    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        pass

    @abstractmethod
    def mostrar_fondo(self, reloj) -> str:
        pass


class ModoNormal(ModoReloj):
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        print(mensaje)

    def obtener_medida(self, reloj, nombre_medida: str):
        return reloj.medidas.get(nombre_medida)

    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        reloj.medidas[nombre_medida] = valor

    def mostrar_fondo(self, reloj) -> str:
           return "blanco"


class ModoEjercicio(ModoReloj):
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        if tipo_mensaje == "llamada":
            print(mensaje)

    def obtener_medida(self, reloj, nombre_medida: str):
        return reloj.medidas.get(nombre_medida)

    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        reloj.medidas[nombre_medida] = valor

    def mostrar_fondo(self, reloj) -> str:
           return "azul"


class ModoReposo(ModoReloj):
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        if tipo_mensaje == "alarma":
            print(mensaje)

    def obtener_medida(self, reloj, nombre_medida: str):
        raise RelojException("No se pueden obtener medidas en modo de reposo")

    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        reloj.medidas[nombre_medida] = valor

    def mostrar_fondo(self, reloj) -> str:
        return "blanco"


class Reloj:
    def __init__(self, material: str):
        self.material = material
        self.modo = Modo.NORMAL
        self._modo_impl: ModoReloj = ModoNormal()
        self.color_fondo = self._modo_impl.mostrar_fondo(self)
        self.medidas = {}

    def _set_mode_impl(self, modo_enum: Modo):
        if modo_enum == Modo.NORMAL:
            self._modo_impl = ModoNormal()
        elif modo_enum == Modo.EJERCICIO:
            self._modo_impl = ModoEjercicio()
        elif modo_enum == Modo.REPOSO:
            self._modo_impl = ModoReposo()
        else:
            self._modo_impl = ModoNormal()
        self.color_fondo = self._modo_impl.mostrar_fondo(self)

    def mostrar_mensaje(self, mensaje: str, tipo_mensaje: str):
        self._modo_impl.mostrar_mensaje(self, mensaje, tipo_mensaje)

    def cambiar_modo(self, nuevo_modo: Modo):
        self.modo = nuevo_modo
        self._set_mode_impl(nuevo_modo)

    def obtener_medida(self, nombre_medida: str) -> float:
        return self._modo_impl.obtener_medida(self, nombre_medida)

    def adicionar_medida(self, nombre_medida: str, valor: float):
        self._modo_impl.adicionar_medida(self, nombre_medida, valor)

            # Removed wrapper text and import
