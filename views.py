"""
views.py - Vistas de la interfaz gráfica

Este módulo contiene la interfaz gráfica de la aplicación construida con PyQt6.
"""

import sys
import matplotlib
matplotlib.use('Agg')  # Backend no-GUI compatible con PyQt6
import matplotlib.pyplot as plt
import io
import tempfile
from pathlib import Path

from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QComboBox, QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox, QGroupBox, QTabWidget, QTextEdit, QDialog, QScrollArea
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont, QIcon, QPixmap
from controllers import ControladorGastos


class VentanaPrincipal(QMainWindow):
    """
    Ventana principal de la aplicación.
    
    Coordina la interfaz gráfica con el controlador de datos.
    """
    
    def __init__(self):
        """Inicializa la ventana principal."""
        super().__init__()
        self.controlador = ControladorGastos()
        self.controlador.set_en_cambio_callback(self.actualizar_interfaz)
        
        self.setWindowTitle("Analizador de Gastos Personales")
        self.setGeometry(100, 100, 1200, 700)
        
        # Carga los gastos guardados
        self.controlador.cargar_gastos_guardados()
        
        self._crear_interfaz()
        self.actualizar_interfaz()
    
    def _crear_interfaz(self):
        """Crea los componentes de la interfaz."""
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        
        layout_principal = QHBoxLayout()
        
        # Panel izquierdo: Entrada de datos
        layout_izquierdo = self._crear_panel_entrada()
        
        # Panel derecho: Tabs con información
        tabs = self._crear_tabs()
        
        layout_principal.addLayout(layout_izquierdo, 30)
        layout_principal.addWidget(tabs, 70)
        
        widget_central.setLayout(layout_principal)
    
    def _crear_panel_entrada(self) -> QVBoxLayout:
        """Crea el panel de entrada de datos."""
        layout = QVBoxLayout()
        
        # Título
        titulo = QLabel("REGISTRAR GASTO")
        fuente = QFont()
        fuente.setBold(True)
        fuente.setPointSize(12)
        titulo.setFont(fuente)
        layout.addWidget(titulo)
        
        # Campo Concepto
        layout.addWidget(QLabel("Concepto:"))
        self.entrada_concepto = QLineEdit()
        self.entrada_concepto.setPlaceholderText("Ej: Comida, Camión")
        layout.addWidget(self.entrada_concepto)
        
        # Campo Monto
        layout.addWidget(QLabel("Monto:"))
        self.entrada_monto = QLineEdit()
        self.entrada_monto.setPlaceholderText("Ej: 100.50")
        layout.addWidget(self.entrada_monto)
        
        # Combo Categoría
        layout.addWidget(QLabel("Categoría:"))
        self.combo_categoria = QComboBox()
        self.combo_categoria.addItems(self.controlador.obtener_categorias())
        layout.addWidget(self.combo_categoria)
        
        # Botón Agregar
        self.boton_agregar = QPushButton("Agregar Gasto")
        self.boton_agregar.setStyleSheet(
            "background-color: #4CAF50; color: white; font-weight: bold; padding: 8px;"
        )
        self.boton_agregar.clicked.connect(self._agregar_gasto)
        layout.addWidget(self.boton_agregar)
        
        # Separador
        layout.addSpacing(20)
        
        # Botones de acción
        self.boton_exportar = QPushButton("📊 Exportar Reporte")
        self.boton_exportar.clicked.connect(self._exportar_reporte)
        layout.addWidget(self.boton_exportar)
        
        self.boton_limpiar = QPushButton("🗑️ Limpiar Todo")
        self.boton_limpiar.setStyleSheet(
            "background-color: #f44336; color: white; font-weight: bold; padding: 8px;"
        )
        self.boton_limpiar.clicked.connect(self._limpiar_todo)
        layout.addWidget(self.boton_limpiar)
        
        layout.addStretch()
        
        return layout
    
    def _crear_tabs(self) -> QTabWidget:
        """Crea los tabs con la información."""
        tabs = QTabWidget()
        
        # Tab 1: Tabla de gastos
        tab_tabla = QWidget()
        layout_tabla = QVBoxLayout()
        
        self.tabla_gastos = QTableWidget()
        self.tabla_gastos.setColumnCount(4)
        self.tabla_gastos.setHorizontalHeaderLabels(
            ["Concepto", "Categoría", "Monto", "Fecha"]
        )
        self.tabla_gastos.resizeColumnsToContents()
        
        layout_tabla.addWidget(self.tabla_gastos)
        tab_tabla.setLayout(layout_tabla)
        tabs.addTab(tab_tabla, "📋 Gastos Registrados")
        
        # Tab 2: Resumen
        tab_resumen = QWidget()
        layout_resumen = QVBoxLayout()
        
        # Botón para cargar datos de ejemplo
        layout_botones = QHBoxLayout()
        self.boton_cargar_datos = QPushButton("📥 Cargar 50 Datos de Ejemplo")
        self.boton_cargar_datos.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold; padding: 8px;")
        self.boton_cargar_datos.clicked.connect(self._cargar_datos_ejemplo)
        layout_botones.addWidget(self.boton_cargar_datos)
        layout_botones.addStretch()
        layout_resumen.addLayout(layout_botones)
        
        # Separador
        separador = QLabel("─" * 50)
        layout_resumen.addWidget(separador)
        
        # Texto de resumen
        self.texto_resumen = QTextEdit()
        self.texto_resumen.setReadOnly(True)
        layout_resumen.addWidget(self.texto_resumen)
        tab_resumen.setLayout(layout_resumen)
        tabs.addTab(tab_resumen, "📈 Resumen")
        
        # Tab 3: Gráfica de Pastel
        tab_pastel = QWidget()
        layout_pastel = QVBoxLayout()
        
        self.boton_grafica_pastel = QPushButton("Generar Gráfica de Pastel")
        self.boton_grafica_pastel.clicked.connect(self._mostrar_grafica_pastel)
        layout_pastel.addWidget(self.boton_grafica_pastel)
        
        self.canvas_pastel = QWidget()
        layout_pastel.addWidget(self.canvas_pastel)
        
        tab_pastel.setLayout(layout_pastel)
        tabs.addTab(tab_pastel, "🥧 Gráfica Pastel")
        
        # Tab 4: Gráfica de Barras
        tab_barras = QWidget()
        layout_barras = QVBoxLayout()
        
        self.boton_grafica_barras = QPushButton("Generar Gráfica de Barras")
        self.boton_grafica_barras.clicked.connect(self._mostrar_grafica_barras)
        layout_barras.addWidget(self.boton_grafica_barras)
        
        self.canvas_barras = QWidget()
        layout_barras.addWidget(self.canvas_barras)
        
        tab_barras.setLayout(layout_barras)
        tabs.addTab(tab_barras, "📊 Gráfica Barras")
        
        return tabs
    
    def _agregar_gasto(self):
        """Maneja el evento de agregar gasto."""
        concepto = self.entrada_concepto.text()
        monto = self.entrada_monto.text()
        categoria = self.combo_categoria.currentText()
        
        exito, mensaje = self.controlador.registrar_gasto(
            concepto, monto, categoria
        )
        
        if exito:
            self._mostrar_mensaje("Éxito", mensaje)
            self._limpiar_campos()
        else:
            self._mostrar_error("Error", mensaje)
    
    def _limpiar_campos(self):
        """Limpia los campos de entrada."""
        self.entrada_concepto.clear()
        self.entrada_monto.clear()
        self.combo_categoria.setCurrentIndex(0)
    
    def _exportar_reporte(self):
        """Exporta un reporte en texto."""
        exito, mensaje = self.controlador.exportar_reporte()
        if exito:
            self._mostrar_mensaje("Éxito", mensaje)
        else:
            self._mostrar_error("Error", mensaje)
    
    def _limpiar_todo(self):
        """Limpia todos los datos."""
        respuesta = QMessageBox.warning(
            self,
            "Confirmación",
            "¿Estás seguro de que deseas eliminar todos los gastos?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if respuesta == QMessageBox.StandardButton.Yes:
            self.controlador.limpiar_datos()
            self._mostrar_mensaje("Éxito", "Todos los datos han sido eliminados")
    
    def _cargar_datos_ejemplo(self):
        """Carga los 50 datos de ejemplo."""
        respuesta = QMessageBox.question(
            self,
            "Cargar Datos de Ejemplo",
            "¿Deseas cargar 50 gastos de ejemplo?\n\nEsto sobrescribirá los datos actuales.",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if respuesta == QMessageBox.StandardButton.Yes:
            try:
                exito, mensaje = self.controlador.cargar_datos_ejemplo()
                if exito:
                    self._mostrar_mensaje("Éxito", mensaje)
                    self.actualizar_interfaz()
                else:
                    self._mostrar_error("Error", mensaje)
            except Exception as e:
                self._mostrar_error("Error", f"Error al cargar datos: {str(e)}")
    
    def _mostrar_grafica_pastel(self):
        """Muestra la gráfica de pastel en un diálogo."""
        if not self.controlador.hay_datos():
            self._mostrar_error("Sin datos", "No hay gastos registrados")
            return
        
        categorias, montos = self.controlador.obtener_datos_grafica_pastel()
        
        if not categorias or not montos:
            self._mostrar_error("Sin datos", "No hay datos para mostrar en la gráfica")
            return
        
        try:
            # Crear figura
            fig = plt.figure(figsize=(10, 6), dpi=100)
            ax = fig.add_subplot(111)
            
            colores = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F']
            ax.pie(montos, labels=categorias, autopct='%1.1f%%', colors=colores, startangle=90)
            ax.set_title("Distribución de Gastos por Categoría", fontsize=14, fontweight='bold')
            fig.tight_layout()
            
            # Guardar como archivo temporal
            with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
                fig.savefig(tmp.name, dpi=100, bbox_inches='tight')
                tmp_path = tmp.name
            
            plt.close(fig)
            
            # Mostrar en diálogo
            self._mostrar_grafica_en_dialogo("Gráfica de Pastel", tmp_path)
            
        except Exception as e:
            self._mostrar_error("Error", f"Error al generar gráfica: {str(e)}")
    
    def _mostrar_grafica_barras(self):
        """Muestra la gráfica de barras en un diálogo."""
        if not self.controlador.hay_datos():
            self._mostrar_error("Sin datos", "No hay gastos registrados")
            return
        
        categorias, montos = self.controlador.obtener_datos_grafica_barras()
        
        if not categorias or not montos:
            self._mostrar_error("Sin datos", "No hay datos para mostrar en la gráfica")
            return
        
        try:
            # Crear figura
            fig = plt.figure(figsize=(12, 6), dpi=100)
            ax = fig.add_subplot(111)
            
            colores = ['#FF6B6B' if m > 0 else '#CCCCCC' for m in montos]
            ax.bar(categorias, montos, color=colores)
            ax.set_xlabel("Categoría", fontweight='bold', fontsize=12)
            ax.set_ylabel("Monto ($)", fontweight='bold', fontsize=12)
            ax.set_title("Gasto Total por Categoría", fontsize=14, fontweight='bold')
            fig.autofmt_xdate(rotation=45)
            fig.tight_layout()
            
            # Guardar como archivo temporal
            with tempfile.NamedTemporaryFile(suffix='.png', delete=False) as tmp:
                fig.savefig(tmp.name, dpi=100, bbox_inches='tight')
                tmp_path = tmp.name
            
            plt.close(fig)
            
            # Mostrar en diálogo
            self._mostrar_grafica_en_dialogo("Gráfica de Barras", tmp_path)
            
        except Exception as e:
            self._mostrar_error("Error", f"Error al generar gráfica: {str(e)}")
    
    def _mostrar_grafica_en_dialogo(self, titulo: str, ruta_imagen: str):
        """Muestra una gráfica (imagen) en un diálogo."""
        try:
            dialogo = QDialog(self)
            dialogo.setWindowTitle(titulo)
            dialogo.setGeometry(150, 150, 900, 700)
            
            layout = QVBoxLayout()
            
            # Crear label con imagen
            label_imagen = QLabel()
            pixmap = QPixmap(ruta_imagen)
            
            # Escalar imagen si es muy grande
            if pixmap.width() > 900 or pixmap.height() > 650:
                pixmap = pixmap.scaledToWidth(900, Qt.TransformationMode.SmoothTransformation)
            
            label_imagen.setPixmap(pixmap)
            label_imagen.setAlignment(Qt.AlignmentFlag.AlignCenter)
            
            # Agregar scroll si es necesario
            scroll = QScrollArea()
            scroll.setWidget(label_imagen)
            scroll.setWidgetResizable(True)
            
            layout.addWidget(scroll)
            
            # Botón cerrar
            boton_cerrar = QPushButton("Cerrar")
            boton_cerrar.clicked.connect(dialogo.close)
            layout.addWidget(boton_cerrar)
            
            dialogo.setLayout(layout)
            dialogo.exec()
            
            # Limpiar archivo temporal
            Path(ruta_imagen).unlink(missing_ok=True)
            
        except Exception as e:
            self._mostrar_error("Error", f"Error al mostrar gráfica: {str(e)}")
    
    def actualizar_interfaz(self):
        """Actualiza todos los elementos de la interfaz."""
        self._actualizar_tabla()
        self._actualizar_resumen()
    
    def _actualizar_tabla(self):
        """Actualiza la tabla de gastos."""
        datos = self.controlador.obtener_datos_tabla()
        self.tabla_gastos.setRowCount(len(datos))
        
        for fila, dato in enumerate(datos):
            for columna, valor in enumerate(dato):
                item = QTableWidgetItem(str(valor))
                self.tabla_gastos.setItem(fila, columna, item)
        
        self.tabla_gastos.resizeColumnsToContents()
    
    def _actualizar_resumen(self):
        """Actualiza el texto de resumen."""
        resumen = self.controlador.obtener_resumen()
        
        texto = f"""
RESUMEN DE GASTOS
{'='*50}

Total Gastado:              ${resumen['total']:.2f}
Cantidad de Registros:      {resumen['cantidad']}
Promedio por Gasto:         ${resumen['promedio']:.2f}

Categoría con Mayor Gasto:  {resumen['categoria_mayor']}
Monto en esa Categoría:     ${resumen['monto_categoria_mayor']:.2f}

{'='*50}
"""
        self.texto_resumen.setText(texto)
    
    def _mostrar_mensaje(self, titulo: str, mensaje: str):
        """Muestra un mensaje de información."""
        QMessageBox.information(self, titulo, mensaje)
    
    def _mostrar_error(self, titulo: str, mensaje: str):
        """Muestra un mensaje de error."""
        QMessageBox.critical(self, titulo, mensaje)


def main():
    """Función principal para ejecutar la aplicación."""
    app = QApplication(sys.argv)
    ventana = VentanaPrincipal()
    ventana.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
