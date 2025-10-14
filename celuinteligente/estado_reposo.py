from celuinteligente.estado_reloj import EstadoReloj
from celuinteligente.excepciones import RelojException


class EstadoReposo(EstadoReloj):
    """
    Estado Reposo del reloj: solo muestra alarmas, no permite obtener medidas.
    """
    
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        """
        En modo reposo, solo muestra mensajes de tipo 'alarma'.
        """
        if tipo_mensaje == "alarma":
            print(mensaje)
    
    def obtener_medida(self, reloj, nombre_medida: str) -> float:
        """
        En modo reposo, no se permiten obtener medidas.
        
        Raises:
            RelojException: Siempre lanza excepción en este estado
        """
        raise RelojException("No se pueden obtener medidas en modo de reposo")
    
    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        """
        En modo reposo, permite adicionar medidas.
        """
        reloj.get_medidas()[nombre_medida] = valor
    
    def mostrar_fondo(self) -> str:
        """
        Color de fondo en modo reposo.
        """
        return "negro"
