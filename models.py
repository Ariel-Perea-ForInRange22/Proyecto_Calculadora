"""
models.py - Modelos de datos y lógica de negocios

Este módulo contiene las clases que representan la lógica de negocios de la aplicación.
Maneja la estructura de datos y las operaciones sobre los gastos.
"""

from dataclasses import dataclass, asdict
from datetime import datetime
from typing import List, Dict, Tuple
import json


@dataclass
class Gasto:
    """
    Representa un gasto individual.
    
    Attributes:
        concepto (str): Descripción del gasto
        monto (float): Cantidad gastada
        categoria (str): Categoría del gasto
        fecha (str): Fecha del registro (formato ISO)
    """
    concepto: str
    monto: float
    categoria: str
    fecha: str = None
    
    def __post_init__(self):
        """Inicializa la fecha si no se proporciona."""
        if self.fecha is None:
            self.fecha = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """Convierte el gasto a diccionario."""
        return asdict(self)
    
    @staticmethod
    def from_dict(data: Dict) -> 'Gasto':
        """Crea un gasto a partir de un diccionario."""
        return Gasto(**data)


class GestorGastos:
    """
    Gestiona la colección de gastos y proporciona análisis.
    
    Attributes:
        gastos (List[Gasto]): Lista de gastos registrados
        categorias_disponibles (List[str]): Categorías definidas
    """
    
    CATEGORIAS_DISPONIBLES = [
        "Alimentación",
        "Transporte",
        "Escuela",
        "Entretenimiento",
        "Servicios",
        "Otros"
    ]
    
    def __init__(self):
        """Inicializa el gestor con una lista vacía de gastos."""
        self.gastos: List[Gasto] = []
    
    def agregar_gasto(self, gasto: Gasto) -> bool:
        """
        Agrega un gasto a la lista.
        
        Args:
            gasto (Gasto): El gasto a agregar
            
        Returns:
            bool: True si se agregó exitosamente
            
        Raises:
            ValueError: Si el gasto es inválido
        """
        self._validar_gasto(gasto)
        self.gastos.append(gasto)
        return True
    
    def eliminar_gasto(self, indice: int) -> bool:
        """
        Elimina un gasto por índice.
        
        Args:
            indice (int): Índice del gasto a eliminar
            
        Returns:
            bool: True si se eliminó exitosamente
        """
        if 0 <= indice < len(self.gastos):
            self.gastos.pop(indice)
            return True
        return False
    
    def _validar_gasto(self, gasto: Gasto) -> None:
        """
        Valida que un gasto cumpla con los requisitos.
        
        Args:
            gasto (Gasto): El gasto a validar
            
        Raises:
            ValueError: Si el gasto es inválido
        """
        if not gasto.concepto or not gasto.concepto.strip():
            raise ValueError("El concepto no puede estar vacío")
        
        if gasto.monto <= 0:
            raise ValueError("El monto debe ser mayor que cero")
        
        if gasto.categoria not in self.CATEGORIAS_DISPONIBLES:
            raise ValueError(f"Categoría no válida: {gasto.categoria}")
    
    def obtener_total(self) -> float:
        """Calcula el total de gastos."""
        return sum(gasto.monto for gasto in self.gastos)
    
    def obtener_cantidad_gastos(self) -> int:
        """Retorna la cantidad de gastos registrados."""
        return len(self.gastos)
    
    def obtener_promedio(self) -> float:
        """Calcula el promedio de gastos."""
        if len(self.gastos) == 0:
            return 0.0
        return self.obtener_total() / len(self.gastos)
    
    def obtener_gasto_por_categoria(self) -> Dict[str, float]:
        """
        Calcula el total gastado por categoría.
        
        Returns:
            Dict[str, float]: Diccionario con totales por categoría
        """
        gasto_por_cat = {cat: 0.0 for cat in self.CATEGORIAS_DISPONIBLES}
        for gasto in self.gastos:
            gasto_por_cat[gasto.categoria] += gasto.monto
        return gasto_por_cat
    
    def obtener_categoria_con_mas_gasto(self) -> Tuple[str, float]:
        """
        Identifica la categoría con mayor gasto.
        
        Returns:
            Tuple[str, float]: Tupla con (categoría, monto)
        """
        gasto_por_cat = self.obtener_gasto_por_categoria()
        if not gasto_por_cat or all(v == 0 for v in gasto_por_cat.values()):
            return ("Sin datos", 0.0)
        return max(gasto_por_cat.items(), key=lambda x: x[1])
    
    def obtener_resumen(self) -> Dict:
        """
        Genera un resumen completo de los gastos.
        
        Returns:
            Dict: Diccionario con análisis completo
        """
        return {
            "total": self.obtener_total(),
            "cantidad": self.obtener_cantidad_gastos(),
            "promedio": self.obtener_promedio(),
            "categoria_mayor": self.obtener_categoria_con_mas_gasto()[0],
            "monto_categoria_mayor": self.obtener_categoria_con_mas_gasto()[1]
        }
    
    def limpiar(self):
        """Limpia todos los gastos."""
        self.gastos.clear()
    
    def to_dict_list(self) -> List[Dict]:
        """Convierte todos los gastos a lista de diccionarios."""
        return [gasto.to_dict() for gasto in self.gastos]
    
    def from_dict_list(self, data: List[Dict]) -> None:
        """Carga gastos desde una lista de diccionarios."""
        self.gastos = [Gasto.from_dict(item) for item in data]
