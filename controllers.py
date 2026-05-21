"""
controllers.py - Controladores de la aplicación

Este módulo contiene los controladores que coordinan la interacción
entre la vista (interfaz gráfica) y los modelos de datos.
"""

import logging
from typing import Optional, Callable
from models import Gasto, GestorGastos
from utils import GestorArchivos, Validador

logger = logging.getLogger(__name__)


class ControladorGastos:
    """
    Controlador principal que coordina las operaciones de gastos.
    
    Attributes:
        gestor (GestorGastos): Instancia del gestor de gastos
        archivo (GestorArchivos): Gestor de archivos
        en_cambio_callback (Callable): Callback cuando cambian los datos
    """
    
    def __init__(self):
        """Inicializa el controlador."""
        self.gestor = GestorGastos()
        self.archivo = GestorArchivos()
        self.en_cambio_callback: Optional[Callable] = None
    
    def cargar_gastos_guardados(self) -> bool:
        """
        Carga los gastos guardados del archivo.
        
        Returns:
            bool: True si se cargaron exitosamente
        """
        try:
            datos = self.archivo.cargar_gastos()
            if datos:
                self.gestor.from_dict_list(datos)
                logger.info(f"Se cargaron {len(datos)} gastos")
                self._notificar_cambio()
                return True
            return True
        except Exception as e:
            logger.error(f"Error cargando gastos: {e}")
            return False
    
    def registrar_gasto(self, concepto: str, monto: str, 
                       categoria: str) -> tuple[bool, str]:
        """
        Registra un nuevo gasto con validación.
        
        Args:
            concepto (str): Descripción del gasto
            monto (str): Monto como string
            categoria (str): Categoría seleccionada
            
        Returns:
            tuple[bool, str]: (éxito, mensaje)
        """
        # Validaciones
        if not Validador.no_vacio(concepto):
            return False, "El concepto no puede estar vacío"
        
        if not Validador.es_numero_positivo(monto):
            return False, "El monto debe ser un número positivo"
        
        try:
            gasto = Gasto(
                concepto=concepto.strip(),
                monto=float(monto),
                categoria=categoria
            )
            self.gestor.agregar_gasto(gasto)
            self._notificar_cambio()
            self._guardar_automático()
            logger.info(f"Gasto registrado: {concepto} - ${monto}")
            return True, "Gasto registrado exitosamente"
        
        except ValueError as e:
            logger.warning(f"Error al registrar gasto: {e}")
            return False, str(e)
        except Exception as e:
            logger.error(f"Error inesperado: {e}")
            return False, "Error inesperado al registrar el gasto"
    
    def eliminar_gasto(self, indice: int) -> tuple[bool, str]:
        """
        Elimina un gasto.
        
        Args:
            indice (int): Índice del gasto a eliminar
            
        Returns:
            tuple[bool, str]: (éxito, mensaje)
        """
        if self.gestor.eliminar_gasto(indice):
            self._notificar_cambio()
            self._guardar_automático()
            logger.info(f"Gasto eliminado (índice {indice})")
            return True, "Gasto eliminado"
        return False, "No se pudo eliminar el gasto"
    
    def obtener_gastos(self) -> list:
        """
        Obtiene la lista de gastos.
        
        Returns:
            list: Lista de gastos
        """
        return self.gestor.gastos
    
    def obtener_datos_tabla(self) -> list[tuple]:
        """
        Obtiene los datos formateados para mostrar en una tabla.
        
        Returns:
            list[tuple]: Lista de tuplas con datos formateados
        """
        datos = []
        for gasto in self.gestor.gastos:
            datos.append((
                gasto.concepto,
                gasto.categoria,
                f"${gasto.monto:.2f}",
                gasto.fecha
            ))
        return datos
    
    def obtener_resumen(self) -> dict:
        """
        Obtiene el resumen de gastos.
        
        Returns:
            dict: Resumen con análisis
        """
        return self.gestor.obtener_resumen()
    
    def obtener_datos_grafica_pastel(self) -> tuple[list, list]:
        """
        Obtiene datos para la gráfica de pastel.
        
        Returns:
            tuple[list, list]: (categorías, montos)
        """
        gasto_por_cat = self.gestor.obtener_gasto_por_categoria()
        # Filtra categorías con gasto > 0
        categorias = [cat for cat, monto in gasto_por_cat.items() if monto > 0]
        montos = [gasto_por_cat[cat] for cat in categorias]
        return categorias, montos
    
    def obtener_datos_grafica_barras(self) -> tuple[list, list]:
        """
        Obtiene datos para la gráfica de barras.
        
        Returns:
            tuple[list, list]: (categorías, montos)
        """
        gasto_por_cat = self.gestor.obtener_gasto_por_categoria()
        categorias = list(gasto_por_cat.keys())
        montos = list(gasto_por_cat.values())
        return categorias, montos
    
    def hay_datos(self) -> bool:
        """Verifica si hay datos para graficar."""
        return self.gestor.obtener_cantidad_gastos() > 0
    
    def limpiar_datos(self) -> tuple[bool, str]:
        """
        Limpia todos los datos (requiere confirmación del usuario).
        
        Returns:
            tuple[bool, str]: (éxito, mensaje)
        """
        self.gestor.limpiar()
        self._notificar_cambio()
        self._guardar_automático()
        logger.info("Todos los datos fueron limpiados")
        return True, "Datos limpiados"
    
    def exportar_reporte(self, ruta: str = "gastos.txt") -> tuple[bool, str]:
        """
        Exporta un reporte en texto.
        
        Args:
            ruta (str): Ruta del archivo de salida
            
        Returns:
            tuple[bool, str]: (éxito, mensaje)
        """
        try:
            self.archivo.exportar_a_txt(self.gestor.to_dict_list(), ruta)
            logger.info(f"Reporte exportado a {ruta}")
            return True, f"Reporte exportado a {ruta}"
        except Exception as e:
            logger.error(f"Error al exportar: {e}")
            return False, f"Error al exportar: {e}"
    
    def cargar_datos_ejemplo(self) -> tuple[bool, str]:
        """
        Carga los 50 datos de ejemplo desde el backup.
        
        Returns:
            tuple[bool, str]: (éxito, mensaje)
        """
        try:
            from pathlib import Path
            archivo_backup = Path("gastos.backup.json")
            
            if not archivo_backup.exists():
                return False, "No se encontró el archivo de datos de ejemplo (gastos.backup.json)"
            
            # Cargar datos del backup
            datos = self.archivo.cargar_gastos(archivo_backup)
            
            if not datos:
                return False, "El archivo de datos de ejemplo está vacío"
            
            # Limpiar datos actuales
            self.gestor.limpiar()
            
            # Cargar nuevos datos
            self.gestor.from_dict_list(datos)
            
            # Guardar en gastos.json
            self._guardar_automático()
            
            cantidad = len(datos)
            logger.info(f"Se cargaron {cantidad} datos de ejemplo")
            return True, f"✅ Se cargaron {cantidad} datos de ejemplo correctamente"
            
        except Exception as e:
            logger.error(f"Error al cargar datos de ejemplo: {e}")
            return False, f"Error al cargar datos: {str(e)}"
    
    def obtener_categorias(self) -> list[str]:
        """
        Obtiene las categorías disponibles.
        
        Returns:
            list[str]: Lista de categorías
        """
        return self.gestor.CATEGORIAS_DISPONIBLES
    
    def set_en_cambio_callback(self, callback: Callable) -> None:
        """
        Establece el callback para cuando cambian los datos.
        
        Args:
            callback (Callable): Función a llamar
        """
        self.en_cambio_callback = callback
    
    def _notificar_cambio(self) -> None:
        """Notifica que los datos han cambiado."""
        if self.en_cambio_callback:
            self.en_cambio_callback()
    
    def _guardar_automático(self) -> None:
        """Guarda los datos automáticamente."""
        try:
            self.archivo.guardar_gastos(self.gestor.to_dict_list())
        except Exception as e:
            logger.error(f"Error en guardado automático: {e}")
