"""
tests.py - Pruebas unitarias

Este módulo contiene pruebas para validar el funcionamiento correcto
de los componentes principales de la aplicación.
"""

import unittest
from models import Gasto, GestorGastos
from controllers import ControladorGastos
from utils import Validador, Formateador


class TestGasto(unittest.TestCase):
    """Pruebas para la clase Gasto."""
    
    def test_crear_gasto_valido(self):
        """Verifica que se puede crear un gasto válido."""
        gasto = Gasto("Café", 50.0, "Alimentación")
        self.assertEqual(gasto.concepto, "Café")
        self.assertEqual(gasto.monto, 50.0)
        self.assertEqual(gasto.categoria, "Alimentación")
        self.assertIsNotNone(gasto.fecha)
    
    def test_gasto_to_dict(self):
        """Verifica la conversión de gasto a diccionario."""
        gasto = Gasto("Comida", 100.0, "Alimentación")
        d = gasto.to_dict()
        self.assertIn("concepto", d)
        self.assertIn("monto", d)
        self.assertIn("categoria", d)


class TestGestorGastos(unittest.TestCase):
    """Pruebas para la clase GestorGastos."""
    
    def setUp(self):
        """Inicializa un gestor antes de cada prueba."""
        self.gestor = GestorGastos()
    
    def test_agregar_gasto(self):
        """Verifica que se puede agregar un gasto."""
        gasto = Gasto("Bus", 25.0, "Transporte")
        result = self.gestor.agregar_gasto(gasto)
        self.assertTrue(result)
        self.assertEqual(len(self.gestor.gastos), 1)
    
    def test_validar_gasto_invalido(self):
        """Verifica que rechaza gastos inválidos."""
        gasto_vacio = Gasto("", 50.0, "Alimentación")
        with self.assertRaises(ValueError):
            self.gestor.agregar_gasto(gasto_vacio)
        
        gasto_negativo = Gasto("Comida", -50.0, "Alimentación")
        with self.assertRaises(ValueError):
            self.gestor.agregar_gasto(gasto_negativo)
    
    def test_obtener_total(self):
        """Verifica cálculo del total."""
        self.gestor.agregar_gasto(Gasto("Gasto1", 100.0, "Alimentación"))
        self.gestor.agregar_gasto(Gasto("Gasto2", 50.0, "Transporte"))
        self.assertEqual(self.gestor.obtener_total(), 150.0)
    
    def test_obtener_promedio(self):
        """Verifica cálculo del promedio."""
        self.gestor.agregar_gasto(Gasto("G1", 100.0, "Alimentación"))
        self.gestor.agregar_gasto(Gasto("G2", 50.0, "Transporte"))
        self.assertEqual(self.gestor.obtener_promedio(), 75.0)
    
    def test_obtener_cantidad(self):
        """Verifica conteo de gastos."""
        self.gestor.agregar_gasto(Gasto("G1", 100.0, "Alimentación"))
        self.assertEqual(self.gestor.obtener_cantidad_gastos(), 1)
    
    def test_gasto_por_categoria(self):
        """Verifica distribución por categoría."""
        self.gestor.agregar_gasto(Gasto("G1", 100.0, "Alimentación"))
        self.gestor.agregar_gasto(Gasto("G2", 100.0, "Alimentación"))
        self.gestor.agregar_gasto(Gasto("G3", 50.0, "Transporte"))
        
        gasto_cat = self.gestor.obtener_gasto_por_categoria()
        self.assertEqual(gasto_cat["Alimentación"], 200.0)
        self.assertEqual(gasto_cat["Transporte"], 50.0)
    
    def test_categoria_con_mas_gasto(self):
        """Verifica identificación de categoría con mayor gasto."""
        self.gestor.agregar_gasto(Gasto("G1", 100.0, "Alimentación"))
        self.gestor.agregar_gasto(Gasto("G2", 50.0, "Transporte"))
        
        cat, monto = self.gestor.obtener_categoria_con_mas_gasto()
        self.assertEqual(cat, "Alimentación")
        self.assertEqual(monto, 100.0)
    
    def test_eliminar_gasto(self):
        """Verifica eliminación de gasto."""
        self.gestor.agregar_gasto(Gasto("G1", 100.0, "Alimentación"))
        self.assertTrue(self.gestor.eliminar_gasto(0))
        self.assertEqual(len(self.gestor.gastos), 0)
    
    def test_limpiar(self):
        """Verifica limpieza de gastos."""
        self.gestor.agregar_gasto(Gasto("G1", 100.0, "Alimentación"))
        self.gestor.limpiar()
        self.assertEqual(len(self.gestor.gastos), 0)


class TestValidador(unittest.TestCase):
    """Pruebas para la clase Validador."""
    
    def test_numero_positivo_valido(self):
        """Verifica validación de número positivo."""
        self.assertTrue(Validador.es_numero_positivo("100.50"))
        self.assertTrue(Validador.es_numero_positivo("50"))
    
    def test_numero_positivo_invalido(self):
        """Verifica rechazo de números inválidos."""
        self.assertFalse(Validador.es_numero_positivo("-50"))
        self.assertFalse(Validador.es_numero_positivo("0"))
        self.assertFalse(Validador.es_numero_positivo("abc"))
    
    def test_no_vacio(self):
        """Verifica validación de texto no vacío."""
        self.assertTrue(Validador.no_vacio("texto"))
        self.assertFalse(Validador.no_vacio(""))
        self.assertFalse(Validador.no_vacio("   "))


class TestFormateador(unittest.TestCase):
    """Pruebas para la clase Formateador."""
    
    def test_formato_moneda(self):
        """Verifica formateo de moneda."""
        resultado = Formateador.formato_moneda(100.50)
        self.assertEqual(resultado, "$100.50")
    
    def test_formato_fecha(self):
        """Verifica formateo de fecha."""
        fecha = "2026-05-20T10:30:00"
        resultado = Formateador.formato_fecha(fecha)
        self.assertIn("20/05/2026", resultado)


class TestControlador(unittest.TestCase):
    """Pruebas para la clase ControladorGastos."""
    
    def setUp(self):
        """Inicializa un controlador antes de cada prueba."""
        self.controlador = ControladorGastos()
    
    def test_registrar_gasto_valido(self):
        """Verifica registro de gasto válido."""
        exito, msg = self.controlador.registrar_gasto("Café", "50", "Alimentación")
        self.assertTrue(exito)
        self.assertEqual(len(self.controlador.obtener_gastos()), 1)
    
    def test_registrar_gasto_invalido(self):
        """Verifica rechazo de gasto inválido."""
        exito, msg = self.controlador.registrar_gasto("", "50", "Alimentación")
        self.assertFalse(exito)
        
        exito, msg = self.controlador.registrar_gasto("Café", "-50", "Alimentación")
        self.assertFalse(exito)
    
    def test_obtener_resumen(self):
        """Verifica generación de resumen."""
        self.controlador.registrar_gasto("G1", "100", "Alimentación")
        self.controlador.registrar_gasto("G2", "50", "Transporte")
        
        resumen = self.controlador.obtener_resumen()
        self.assertEqual(resumen["total"], 150.0)
        self.assertEqual(resumen["cantidad"], 2)
        self.assertEqual(resumen["promedio"], 75.0)


def ejecutar_pruebas():
    """Ejecuta todas las pruebas."""
    unittest.main(argv=[''], exit=False, verbosity=2)


if __name__ == "__main__":
    ejecutar_pruebas()
