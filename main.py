"""
main.py - Punto de entrada de la aplicación

Este módulo es el punto de entrada principal de la aplicación.
Se encarga de inicializar y ejecutar la interfaz gráfica.
"""

import sys
import logging
from views import main

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)


if __name__ == "__main__":
    """
    Punto de entrada de la aplicación.
    
    Ejecuta la interfaz gráfica principal.
    """
    try:
        logger.info("Iniciando aplicación de Analizador de Gastos")
        main()
    except Exception as e:
        logger.critical(f"Error crítico en la aplicación: {e}", exc_info=True)
        sys.exit(1)
