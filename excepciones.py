class RelojException(Exception):
    """
    Informa de acciones no permitidas en la comunicación
    entre el reloj y el celular.
    """
    pass
"""Wrapper que re-exporta `ejercicio.excepciones`"""
from ejercicio.excepciones import *

__all__ = []
__all__.extend(c for c in dir() if not c.startswith('_'))
