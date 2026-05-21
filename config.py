"""
config.py - Configuración de la aplicación

Centraliza todas las constantes y configuraciones de la aplicación.
"""

from pathlib import Path

# Rutas
RUTA_PROYECTO = Path(__file__).parent
RUTA_DATOS = RUTA_PROYECTO / "gastos.json"
RUTA_LOG = RUTA_PROYECTO / "app.log"
RUTA_REPORTE = RUTA_PROYECTO / "gastos.txt"

# Configuración de la interfaz
TITULO_VENTANA = "Analizador de Gastos Personales"
ANCHO_VENTANA = 1200
ALTO_VENTANA = 700
POSICION_X = 100
POSICION_Y = 100

# Categorías disponibles
CATEGORIAS = [
    "Alimentación",
    "Transporte",
    "Escuela",
    "Entretenimiento",
    "Servicios",
    "Otros"
]

# Colores para gráficas
COLORES_GRAFICA = [
    '#FF6B6B',  # Rojo
    '#4ECDC4',  # Turquesa
    '#45B7D1',  # Azul claro
    '#FFA07A',  # Salmón
    '#98D8C8',  # Menta
    '#F7DC6F'   # Amarillo
]

# Estilos
ESTILO_BOTON_EXITO = (
    "background-color: #4CAF50; "
    "color: white; "
    "font-weight: bold; "
    "padding: 8px;"
)

ESTILO_BOTON_PELIGRO = (
    "background-color: #f44336; "
    "color: white; "
    "font-weight: bold; "
    "padding: 8px;"
)

# Configuración de logging
NIVEL_LOG = "INFO"
FORMATO_LOG = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# Validación
MONTO_MINIMO = 0.01
LONGITUD_MAXIMA_CONCEPTO = 100

# Mensajes
MENSAJE_ERROR_CONCEPTO_VACIO = "El concepto no puede estar vacío"
MENSAJE_ERROR_MONTO_INVALIDO = "El monto debe ser un número positivo"
MENSAJE_ERROR_CATEGORIA_INVALIDA = "Categoría no válida"
MENSAJE_EXITO_GASTO_AGREGADO = "Gasto registrado exitosamente"
MENSAJE_EXITO_REPORTE_EXPORTADO = "Reporte exportado exitosamente"
MENSAJE_ERROR_SIN_DATOS = "No hay gastos registrados"
MENSAJE_CONFIRMAR_LIMPIAR = "¿Estás seguro de que deseas eliminar todos los gastos?"
