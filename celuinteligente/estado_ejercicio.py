from celuinteligente.estado_reloj import EstadoReloj


class EstadoEjercicio(EstadoReloj):
    """
    Estado Ejercicio del reloj: solo muestra llamadas, permite obtener medidas.
    """
    
    def mostrar_mensaje(self, reloj, mensaje: str, tipo_mensaje: str):
        """
        En modo ejercicio, solo muestra mensajes de tipo 'llamada'.
        """
        if tipo_mensaje == "llamada":
            print(mensaje)
    
    def obtener_medida(self, reloj, nombre_medida: str) -> float:
        """
        En modo ejercicio, permite obtener medidas.
        """
        return reloj.get_medidas().get(nombre_medida)
    
    def adicionar_medida(self, reloj, nombre_medida: str, valor: float):
        """
        En modo ejercicio, permite adicionar medidas.
        """
        reloj.get_medidas()[nombre_medida] = valor
    
    def mostrar_fondo(self) -> str:
        """
        Color de fondo en modo ejercicio.
        """
        return "verde"
