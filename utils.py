"""
utils.py - Utilidades y funciones auxiliares

Este módulo contiene funciones de utilidad como manejo de archivos,
validaciones y formateo de datos.
"""

import json
import logging
from typing import List, Dict, Any
from pathlib import Path
from datetime import datetime


# Configuración de logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class GestorArchivos:
    """Gestiona la lectura y escritura de archivos de datos."""
    
    RUTA_DATOS = Path("gastos.json")
    
    @staticmethod
    def guardar_gastos(gastos: List[Dict]) -> bool:
        """
        Guarda los gastos en un archivo JSON.
        
        Args:
            gastos (List[Dict]): Lista de gastos a guardar
            
        Returns:
            bool: True si se guardó exitosamente
        """
        try:
            with open(GestorArchivos.RUTA_DATOS, 'w', encoding='utf-8') as f:
                json.dump(gastos, f, indent=4, ensure_ascii=False)
            logger.info(f"Datos guardados en {GestorArchivos.RUTA_DATOS}")
            return True
        except IOError as e:
            logger.error(f"Error al guardar datos: {e}")
            return False
    
    @staticmethod
    def cargar_gastos(ruta: Path | None = None) -> List[Dict]:
        """
        Carga los gastos desde un archivo JSON.
        
        Args:
            ruta (Path | None): Ruta del archivo a cargar. Si es None, usa RUTA_DATOS
        
        Returns:
            List[Dict]: Lista de gastos cargados
        """
        try:
            archivo = ruta if ruta is not None else GestorArchivos.RUTA_DATOS
            if Path(archivo).exists():
                with open(archivo, 'r', encoding='utf-8') as f:
                    datos = json.load(f)
                logger.info(f"Datos cargados desde {archivo}")
                return datos
            return []
        except (IOError, json.JSONDecodeError) as e:
            logger.error(f"Error al cargar datos: {e}")
            return []
    
    @staticmethod
    def exportar_a_txt(gastos: List[Dict], ruta: str = "gastos.txt") -> bool:
        """
        Exporta los gastos a un archivo de texto legible.
        
        Args:
            gastos (List[Dict]): Lista de gastos
            ruta (str): Ruta del archivo de salida
            
        Returns:
            bool: True si se exportó exitosamente
        """
        try:
            with open(ruta, 'w', encoding='utf-8') as f:
                f.write("=" * 70 + "\n")
                f.write("REPORTE DE GASTOS PERSONALES\n")
                f.write("=" * 70 + "\n\n")
                
                for idx, gasto in enumerate(gastos, 1):
                    f.write(f"{idx}. {gasto['concepto']}\n")
                    f.write(f"   Monto: ${gasto['monto']:.2f}\n")
                    f.write(f"   Categoría: {gasto['categoria']}\n")
                    f.write(f"   Fecha: {gasto['fecha']}\n\n")
                
                f.write("=" * 70 + "\n")
            
            logger.info(f"Datos exportados a {ruta}")
            return True
        except IOError as e:
            logger.error(f"Error al exportar datos: {e}")
            return False


class Validador:
    """Proporciona métodos de validación."""
    
    @staticmethod
    def es_numero_positivo(valor: str) -> bool:
        """
        Valida que el valor sea un número positivo.
        
        Args:
            valor (str): Valor a validar
            
        Returns:
            bool: True si es válido
        """
        try:
            num = float(valor)
            return num > 0
        except ValueError:
            return False
    
    @staticmethod
    def no_vacio(texto: str) -> bool:
        """
        Valida que el texto no esté vacío.
        
        Args:
            texto (str): Texto a validar
            
        Returns:
            bool: True si no está vacío
        """
        return bool(texto.strip())


class Formateador:
    """Proporciona métodos de formateo de datos."""
    
    @staticmethod
    def formato_moneda(monto: float) -> str:
        """
        Formatea un número como moneda.
        
        Args:
            monto (float): Cantidad a formatear
            
        Returns:
            str: Cadena formateada
        """
        return f"${monto:,.2f}"
    
    @staticmethod
    def formato_fecha(fecha_iso: str) -> str:
        """
        Convierte fecha ISO a formato legible.
        
        Args:
            fecha_iso (str): Fecha en formato ISO
            
        Returns:
            str: Fecha formateada
        """
        try:
            dt = datetime.fromisoformat(fecha_iso)
            return dt.strftime("%d/%m/%Y %H:%M")
        except (ValueError, AttributeError):
            return fecha_iso
