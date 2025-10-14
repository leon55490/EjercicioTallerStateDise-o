from celuinteligente.estado_reloj import EstadoReloj


class EstadoNormal(EstadoReloj):
    """
    Estado Normal del reloj: permite todas las operaciones y mensajes.
    """
    
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        """
        En modo normal, muestra todos los mensajes.
        """
        print(mensaje)
    
    def obtener_medida(self, reloj, nombre_medida: str) -> float:
        """
        En modo normal, permite obtener cualquier medida.
        """
        return reloj.get_medidas().get(nombre_medida)
    
    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        """
        En modo normal, permite adicionar medidas.
        """
        reloj.get_medidas()[nombre_medida] = valor
    
    def mostrar_fondo(self) -> str:
        """
        Color de fondo en modo normal.
        """
        return "blanco"
