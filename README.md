# 💰 Analizador de Gastos Personales

Una aplicación profesional de escritorio para registrar, analizar y visualizar gastos personales con interfaz gráfica **PyQt6**.

## ✨ Características

- ✅ Interfaz moderna con 4 pestañas
- ✅ Registro y validación de gastos
- ✅ Base de datos JSON persistente
- ✅ 50 datos de ejemplo incluidos
- ✅ Análisis estadístico completo
- ✅ Gráficas de pie chart y barras
- ✅ 19 tests unitarios (100% ✅)

## 🚀 Instalación y Uso

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Ejecutar la aplicación
python main.py

# 3. ¡Listo! Se cargan automáticamente los 50 datos de ejemplo
```

## 📁 Estructura del Proyecto

```
omAR/
├── main.py              # Punto de entrada
├── views.py             # Interfaz gráfica (PyQt6)
├── controllers.py       # Lógica de control (MVC)
├── models.py            # Modelos de datos
├── utils.py             # Utilidades
├── config.py            # Configuración
├── tests.py             # 19 tests unitarios
├── gastos.json          # Base de datos (50 datos)
├── gastos.backup.json   # Backup automático
├── requirements.txt     # Dependencias
└── README.md            # Este archivo
```

## 📊 Uso de la Aplicación

### Pestaña 1: Registrar Gasto
- Ingresa concepto, monto, categoría y fecha
- Presiona "Guardar" para registrar
- Se guarda automáticamente en gastos.json

### Pestaña 2: Ver Gastos
- Visualiza todos los gastos registrados
- Tabla ordenable y completa

### Pestaña 3: Resumen
- Estadísticas: total, promedio, máximo, mínimo
- **Botón especial**: "📥 Cargar 50 Datos de Ejemplo"
  - Clic para recargar los 50 datos de ejemplo

### Pestaña 4: Gráficas
- Gráfica de pastel (distribución por categoría)
- Gráfica de barras (total por categoría)

## 🛠️ Ejecutar Tests

```bash
python tests.py
```

Todos los tests deben pasar (19/19 ✅)

## 📋 Requisitos

- Python 3.9+
- PyQt6 6.11.0+
- matplotlib 3.8.0+

## 💾 Datos Incluidos

50 gastos de ejemplo:
- **Total**: $5,528.62
- **Promedio**: $110.57
- **Categorías**: Alimentación, Transporte, Escuela, Entretenimiento, Servicios, Otros

## ✅ Pruebas

La aplicación incluye 19 tests unitarios que validan:
- Creación y manipulación de gastos
- Cálculos estadísticos
- Validación de datos
- Manejo de archivos
- Controladores y interfaz

Para ejecutar: `python tests.py`

## 🎯 Categorías Disponibles

- 🍽️ Alimentación
- 🚗 Transporte
- 📚 Escuela
- 🎬 Entretenimiento
- 🔧 Servicios
- 📦 Otros

## 📝 Notas

- Los datos se guardan automáticamente en `gastos.json`
- Se crea un backup automático en `gastos.backup.json`
- El botón "Cargar 50 Datos de Ejemplo" restaura los datos originales
- Todos los cálculos se realizan en tiempo real

## 🚀 ¡Listo para usar!

```bash
python main.py
```
- Clase `GestorGastos`: Gestiona colección de gastos
- Métodos de análisis (total, promedio, categorías)

### `utils.py`
- `GestorArchivos`: Lectura/escritura JSON
- `Validador`: Validaciones de entrada
- `Formateador`: Formateo de datos

## 📦 Instalación

### Requisitos previos
- Python 3.9+
- pip

### Pasos

1. **Clonar/descargar el proyecto**
```bash
cd omAR
```

2. **Crear entorno virtual (recomendado)**
```bash
python -m venv venv
venv\Scripts\activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Ejecutar la aplicación**
```bash
python main.py
```

## 🎯 Uso

### Registrar un Gasto
1. Ingresa el concepto (descripción)
2. Ingresa el monto (número positivo)
3. Selecciona la categoría
4. Presiona "Agregar Gasto"

### Visualizar Datos
- **Tab "Gastos Registrados"**: Tabla con todos los gastos
- **Tab "Resumen"**: Estadísticas generales
- **Tab "Gráfica Pastel"**: Distribución porcentual
- **Tab "Gráfica Barras"**: Comparativa de montos

### Exportar Reporte
- Presiona "📊 Exportar Reporte" para guardar en archivo de texto

### Limpiar Datos
- Presiona "🗑️ Limpiar Todo" para eliminar todos los gastos

## 🏗️ Buenas Prácticas Implementadas

### Arquitectura
- **MVC**: Separación clara entre modelos, vistas y controladores
- **Modularidad**: Código organizado en módulos con responsabilidades claras
- **SOLID**: Principios de diseño aplicados

### Validación
- Validación de entrada en cada campo
- Manejo de errores con try-except
- Mensajes informativos al usuario

### Persistencia
- Almacenamiento en JSON
- Carga automática al iniciar
- Guardado automático después de cambios

### Código
- Type hints para variables y funciones
- Docstrings en todas las clases y funciones
- Logging para debugging
- Código limpio y legible

### Testing
- Validaciones exhaustivas
- Manejo de casos edge
- Feedback claro al usuario

## 📊 Categorías Disponibles

1. Alimentación
2. Transporte
3. Escuela
4. Entretenimiento
5. Servicios
6. Otros

## 📝 Archivos Generados

- `gastos.json`: Base de datos de gastos
- `gastos.txt`: Reporte exportado
- `app.log`: Log de aplicación

## 🔧 Personalización

### Agregar nuevas categorías
Edita la constante en `models.py`:
```python
CATEGORIAS_DISPONIBLES = [
    "Nueva Categoría",
    # ... más categorías
]
```

### Cambiar ruta de almacenamiento
Edita en `utils.py`:
```python
RUTA_DATOS = Path("ruta/personalizada/gastos.json")
```

## 🐛 Troubleshooting

### No se instala PyQt6
```bash
pip install --upgrade pip setuptools wheel
pip install PyQt6
```

### Error al cargar datos
- Verifica que `gastos.json` exista o está bien formado
- Revisa `app.log` para más detalles

### Gráficas no se muestran
- Asegúrate de tener matplotlib instalado
- Verifica que hay gastos registrados

## 📄 Licencia

Este proyecto es de uso educativo.

## 👨‍💻 Autor

Desarrollado como aplicación educativa de Python.
