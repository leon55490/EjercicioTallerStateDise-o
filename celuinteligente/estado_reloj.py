from abc import ABC, abstractmethod


class EstadoReloj(ABC):
    """
    Interfaz para los diferentes estados del reloj inteligente.
    Define el comportamiento que varía según el modo del reloj.
    """
    
    @abstractmethod
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        """
        Muestra un mensaje en el reloj según el estado actual.
        
        Args:
            reloj: Referencia al objeto Reloj
            mensaje: El mensaje a mostrar
            tipo_mensaje: Tipo de mensaje ('llamada', 'alarma', etc.)
        """
        pass
    
    @abstractmethod
    def obtener_medida(self, reloj, nombre_medida: str) -> float:
        """
        Obtiene una medida del reloj según el estado actual.
        
        Args:
            reloj: Referencia al objeto Reloj
            nombre_medida: Nombre de la medida a obtener
            
        Returns:
            El valor de la medida
            
        Raises:
            RelojException: Si no se puede obtener la medida en este estado
        """
        pass
    
    @abstractmethod
    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        """
        Adiciona una medida al reloj según el estado actual.
        
        Args:
            reloj: Referencia al objeto Reloj
            nombre_medida: Nombre de la medida
            valor: Valor de la medida
        """
        pass
    
    @abstractmethod
    def mostrar_fondo(self) -> str:
        """
        Retorna el color de fondo según el estado actual.
        
        Returns:
            El color de fondo
        """
        pass
