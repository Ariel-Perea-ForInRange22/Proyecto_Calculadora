# 📸 GUÍA VISUAL - CAPTURAS DEL PROYECTO

## Descripción Visual Detallada de Todas las Pantallas

---

## 1️⃣ PANTALLA DE INICIO - Pestaña "Registrar Gasto"

### Descripción Visual

```
╔════════════════════════════════════════════════════════════════╗
║                💰 Analizador de Gastos Personales              ║
╚════════════════════════════════════════════════════════════════╝

┌──────────────────────────────────────────────────────────────┐
│ 📝 Registrar │ 👀 Ver │ 📈 Resumen │ 📊 Gráficas              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│                 REGISTRAR NUEVO GASTO                        │
│                                                              │
│  📝 Concepto                                                │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ Ejemplo: Café, Gasolina, Netflix                    │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                              │
│  💵 Monto                                                   │
│  ┌─────────────────┐                                        │
│  │ 0.00            │                                        │
│  └─────────────────┘                                        │
│                                                              │
│  🏷️ Categoría                                              │
│  ┌────────────────────────────┐                            │
│  │ ▼ Seleccionar Categoría    │                            │
│  ├────────────────────────────┤                            │
│  │ 🍽️  Alimentación           │                            │
│  │ 🚗 Transporte              │                            │
│  │ 📚 Escuela                 │                            │
│  │ 🎬 Entretenimiento         │                            │
│  │ 🔧 Servicios               │                            │
│  │ 📦 Otros                   │                            │
│  └────────────────────────────┘                            │
│                                                              │
│  📅 Fecha                                                   │
│  ┌──────────────────┐  (Automática: 2026-05-20)           │
│  │ 2026-05-20       │                                      │
│  └──────────────────┘                                      │
│                                                              │
│           ┌───────────┐         ┌────────┐                  │
│           │ 💾 Guardar│         │ 🗑️ Limpiar│               │
│           └───────────┘         └────────┘                  │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### Elementos Principales

- **Campo de Concepto:** Textbox para el nombre del gasto
- **Campo de Monto:** Entrada numérica con decimales
- **Selector de Categoría:** ComboBox con 6 opciones
- **Campo de Fecha:** DateEdit con fecha automática
- **Botón Guardar:** Verde, guarda el gasto
- **Botón Limpiar:** Limpia los campos

### Colores y Diseño

- Fondo: Gris claro (#f5f5f5)
- Inputs: Blanco con bordes grises
- Botón Guardar: Verde (#4CAF50)
- Botón Limpiar: Rojo (#f44336)
- Texto: Gris oscuro (#333)

---

## 2️⃣ PANTALLA DE VISUALIZACIÓN - Pestaña "Ver Gastos"

### Descripción Visual

```
╔════════════════════════════════════════════════════════════════╗
║                💰 Analizador de Gastos Personales              ║
╚════════════════════════════════════════════════════════════════╝

┌──────────────────────────────────────────────────────────────┐
│ 📝 Registrar │ 👀 Ver │ 📈 Resumen │ 📊 Gráficas              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│                   TABLA DE GASTOS                           │
│                                                              │
│  ┌────┬──────────────────┬──────────────┬────────┬────────┐ │
│  │ # │ CONCEPTO         │ CATEGORÍA    │ MONTO  │ FECHA  │ │
│  ├────┼──────────────────┼──────────────┼────────┼────────┤ │
│  │ 1 │ Comida rápida    │ Alimentación │ $38.40 │ 05-20  │ │
│  │ 2 │ Pastas           │ Alimentación │ $36.80 │ 05-20  │ │
│  │ 3 │ Parqueo mensual  │ Transporte   │ $86.43 │ 05-20  │ │
│  │ 4 │ Dentista         │ Servicios    │$276.58 │ 05-20  │ │
│  │ 5 │ Mantenimiento    │ Transporte   │ $82.04 │ 05-18  │ │
│  │ 6 │ Gasolina         │ Transporte   │ $69.46 │ 05-18  │ │
│  │ 7 │ Taller mate      │ Escuela      │$276.58 │ 05-17  │ │
│  │ 8 │ Spotify          │ Entretenimiento│ $56.78 │ 05-16  │ │
│  │ 9 │ Reparación       │ Servicios    │$184.79 │ 05-16  │ │
│  │10 │ Billar           │ Entretenimiento│ $80.85 │ 05-15  │ │
│  │.. │ ...              │ ...          │ ...    │ ...    │ │
│  │50 │ Reparación       │ Servicios    │$259.32 │ 03-21  │ │
│  └────┴──────────────────┴──────────────┴────────┴────────┘ │
│                                                              │
│  📊 Total: 50 gastos cargados | Mostrando 1-50 de 50       │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### Elementos Principales

- **Tabla con 4 columnas:** Concepto, Categoría, Monto, Fecha
- **50 filas de datos:** Todos los gastos de ejemplo
- **Scroll vertical:** Para ver todos los datos
- **Headers ordenables:** Clic para ordenar
- **Montos alineados a la derecha:** Moneda formateada

### Datos Visibles

- Concepto: Descripción del gasto (hasta 100 caracteres)
- Categoría: Una de 6 opciones disponibles
- Monto: Formato $X.XX
- Fecha: Formato YYYY-MM-DD

---

## 3️⃣ PANTALLA DE RESUMEN - Pestaña "📈 Resumen"

### Descripción Visual

```
╔════════════════════════════════════════════════════════════════╗
║                💰 Analizador de Gastos Personales              ║
╚════════════════════════════════════════════════════════════════╝

┌──────────────────────────────────────────────────────────────┐
│ 📝 Registrar │ 👀 Ver │ 📈 Resumen │ 📊 Gráficas              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌──────────────────────────────────────────────────┐      │
│  │ 📥 CARGAR 50 DATOS DE EJEMPLO                    │      │
│  └──────────────────────────────────────────────────┘      │
│  ──────────────────────────────────────────────────────     │
│                                                              │
│              RESUMEN DE GASTOS PERSONALES                   │
│  ══════════════════════════════════════════════════         │
│                                                              │
│  ├─ Total Gastado:           $5,528.62                     │
│  │                                                          │
│  ├─ Cantidad de Registros:   50 gastos                     │
│  │                                                          │
│  ├─ Promedio por Gasto:      $110.57                       │
│  │                                                          │
│  ├─ Gasto Máximo:            $276.58                       │
│  │                                                          │
│  ├─ Gasto Mínimo:            $36.80                        │
│  │                                                          │
│  └─ Categoría Mayor:         Servicios ($1,459.57)         │
│                                                              │
│  ══════════════════════════════════════════════════         │
│                                                              │
│  DISTRIBUCIÓN POR CATEGORÍA:                               │
│  ─────────────────────────────                              │
│                                                              │
│  🔧 Servicios        $1,459.57  (26.4%) ████████████▌      │
│  📚 Escuela          $1,447.21  (26.2%) ████████████▌      │
│  🎬 Entretenimiento    $769.09  (13.9%) ██████▌             │
│  📦 Otros             $683.23   (12.4%) ██████▌             │
│  🍽️ Alimentación      $650.72   (11.8%) █████▊              │
│  🚗 Transporte        $518.80   ( 9.4%) ████▌               │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### Elementos Principales

- **Botón "Cargar 50 Datos":** Verde brillante (#4CAF50)
- **Estadísticas principales:** Total, Cantidad, Promedio, Max, Min
- **Categoría Mayor:** Destacada
- **Distribución visual:** Barras de porcentaje
- **Iconos por categoría:** 🍽️ 🚗 📚 🎬 🔧 📦

### Colores por Categoría

- 🍽️ Alimentación: Rojo (#FF6B6B)
- 🚗 Transporte: Turquesa (#4ECDC4)
- 📚 Escuela: Azul (#45B7D1)
- 🎬 Entretenimiento: Naranja (#FFA07A)
- 🔧 Servicios: Verde (#98D8C8)
- 📦 Otros: Amarillo (#F7DC6F)

---

## 4️⃣ PANTALLA DE GRÁFICAS - Pestaña "📊 Gráficas"

### Descripción Visual - Parte Superior

```
╔════════════════════════════════════════════════════════════════╗
║                💰 Analizador de Gastos Personales              ║
╚════════════════════════════════════════════════════════════════╝

┌──────────────────────────────────────────────────────────────┐
│ 📝 Registrar │ 👀 Ver │ 📈 Resumen │ 📊 Gráficas              │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  ┌─────────────────────────────────────────────────┐        │
│  │ [🥧 Gráfica de Pastel]  [📊 Gráfica Barras]   │        │
│  └─────────────────────────────────────────────────┘        │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### 4A. Gráfica de Pastel

```
╔════════════════════════════════════════════════════════════════╗
║              GRÁFICA DE PASTEL - DISTRIBUCIÓN DE GASTOS        ║
╠════════════════════════════════════════════════════════════════╣
║                                                                ║
║                    Distribución de Gastos por                 ║
║                         Categoría                             ║
║                                                                ║
║                         ╱──────╲                              ║
║                      ╱────────────╲                           ║
║                    ╱  Servicios    ╲                          ║
║                   │  26.4%          │                         ║
║                   │ $1,459.57       │                         ║
║                    ╲                ╱                         ║
║              ╱──────╲            ╱──────╲                     ║
║           ╱─────── ──╲        ╱──────────╲                    ║
║         ╱ Escuela     ╲    ╱   Entretenimiento ╲             ║
║        │ 26.2%        │──│  13.9%              │             ║
║        │$1,447.21     │  │  $769.09            │             ║
║        │              │  │                     │             ║
║        ╲              ╱  ╲   Otros           ╱              ║
║         ╲────────────╱    ╲  12.4%         ╱               ║
║              ║               ╲ $683.23    ╱                ║
║           Alimentación         ╲─────────╱                 ║
║           11.8%                                             ║
║           $650.72              Transporte                   ║
║                                9.4%                         ║
║                                $518.80                      ║
║                                                                ║
║  Leyenda:                                                      ║
║  ■ Servicios (26.4%)     ■ Escuela (26.2%)                   ║
║  ■ Entretenimiento (13.9%) ■ Otros (12.4%)                  ║
║  ■ Alimentación (11.8%)  ■ Transporte (9.4%)                ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
```

### 4B. Gráfica de Barras

```
╔════════════════════════════════════════════════════════════════╗
║             GRÁFICA DE BARRAS - GASTO TOTAL POR CATEGORÍA      ║
╠════════════════════════════════════════════════════════════════╣
║                                                                ║
║ $1,600 │                                                      ║
║ $1,400 │     ████         ████                               ║
║ $1,200 │     ████         ████                               ║
║ $1,000 │ ███ ████ ████ ███ ████ ████                         ║
║   $800 │ ███ ████ ████ ███ ████ ████                         ║
║   $600 │ ███ ████ ████ ███ ████ ████                         ║
║   $400 │ ███ ████ ████ ███ ████ ████                         ║
║   $200 │ ███ ████ ████ ███ ████ ████                         ║
║       $0 ├────┬────┬────┬────┬────┬────├───────────────    ║
║         │ 🍽️ │ 🚗 │ 📚 │ 🎬 │ 🔧 │ 📦 │  CATEGORÍA      ║
║         └────┴────┴────┴────┴────┴────┘                    ║
║         Alim.Trans.Escl.Entret.Serv.Otros                   ║
║                                                                ║
║  Valores (de izquierda a derecha):                             ║
║  $650.72  $518.80  $1,447.21  $769.09  $1,459.57  $683.23   ║
║                                                                ║
║  Colores por barra:                                            ║
║  🍽️ Rojo  🚗 Turquesa  📚 Azul  🎬 Naranja  🔧 Verde  📦 Amarillo
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
```

---

## 5️⃣ DIÁLOGO DE CONFIRMACIÓN - Cargar Datos

### Paso 1: Clic en Botón

```
Al hacer clic en "📥 CARGAR 50 DATOS DE EJEMPLO"
```

### Paso 2: Cuadro de Confirmación Aparece

```
╔═══════════════════════════════════════════╗
║  ⓘ  Cargar Datos de Ejemplo             ║
╠═══════════════════════════════════════════╣
║                                           ║
║  ¿Deseas cargar 50 gastos de ejemplo?    ║
║                                           ║
║  Esto sobrescribirá los datos actuales.   ║
║                                           ║
║              [ Yes ]  [ No ]              ║
║                                           ║
╚═══════════════════════════════════════════╝
```

### Paso 3: Resultado Exitoso (Click Yes)

```
╔═══════════════════════════════════════════╗
║  ✓  Éxito                                ║
╠═══════════════════════════════════════════╣
║                                           ║
║  ✅ Se cargaron 50 datos de ejemplo      ║
║     correctamente                        ║
║                                           ║
║                 [ OK ]                    ║
║                                           ║
╚═══════════════════════════════════════════╝
```

### Paso 4: Interfaz Se Actualiza Automáticamente

- Tabla: Muestra 50 filas
- Resumen: Actualiza estadísticas
- Gráficas: Se regeneran con nuevos datos

---

## 6️⃣ FLUJO DE USO - Diagrama Completo

### Flujo Principal

```
                    INICIAR APP
                         ↓
                  [python main.py]
                         ↓
                ┌─────────────────┐
                │ Cargar 50 datos │
                └─────────────────┘
                         ↓
          ┌──────────────────────────────┐
          │  VENTANA PRINCIPAL ABIERTA   │
          └──────────────────────────────┘
                         ↓
        ┌────────────────┬────────────────────────┐
        │                │                        │
        ↓                ↓                        ↓
   📝 REGISTRAR    👀 VER GASTOS          📈 RESUMEN/GRÁFICAS
        │                │                        │
    Ingresa             Ve tabla            Ve estadísticas
     datos           de gastos               y gráficas
        │                │                        │
        ↓                ↓                        ↓
   Guardar         Se actualiza         Botón especial:
  automático      automáticamente      Cargar 50 datos
        │                │                        │
        └────────────────┴────────────────────────┘
                         ↓
                  Datos persistentes
                  en gastos.json
```

### Flujo de Cargar Datos

```
          PESTAÑA RESUMEN
               ↓
    [📥 CARGAR 50 DATOS]
               ↓
        Confirmar diálogo
          (Yes / No)
             ↙    ↘
          No      Yes
           ↓        ↓
       Cancela   Carga datos
                 desde backup
                     ↓
              Limpia BD actual
                     ↓
              Carga 50 nuevos
                     ↓
              Guarda en JSON
                     ↓
              Actualiza UI:
            • Tabla (50 filas)
            • Resumen ($5,529)
            • Gráficas
```

---

## 7️⃣ PALETA DE COLORES

### Colores Principales

| Color | Hex | Uso |
|-------|-----|-----|
| Púrpura | #667eea | Fondo gradiente primario |
| Púrpura Oscuro | #764ba2 | Fondo gradiente secundario |
| Verde | #4CAF50 | Botón Guardar, botón especial |
| Rojo | #f44336 | Botón Limpiar |
| Gris Claro | #f5f5f5 | Fondo |
| Blanco | #ffffff | Componentes |

### Colores de Categorías

| Categoría | Color | Hex |
|-----------|-------|-----|
| Alimentación | Rojo | #FF6B6B |
| Transporte | Turquesa | #4ECDC4 |
| Escuela | Azul | #45B7D1 |
| Entretenimiento | Naranja | #FFA07A |
| Servicios | Verde | #98D8C8 |
| Otros | Amarillo | #F7DC6F |

---

## 8️⃣ TIPOGRAFÍA Y ESTILOS

### Fuentes

- **Principal:** Segoe UI / Arial
- **Monoespaciada:** Courier New (para montos)

### Tamaños

- **Títulos:** 14-16pt
- **Subtítulos:** 12pt
- **Contenido:** 10-11pt
- **Botones:** 10pt

### Estilos Especiales

- **Montos:** Alineado a derecha, formato $X.XX
- **Fechas:** Formato YYYY-MM-DD
- **Errores:** Rojo, con icono ❌
- **Éxito:** Verde, con icono ✅

---

## ✅ CHECKLIST DE VALIDACIÓN VISUAL

Al ver la aplicación, deberías confirmar:

- [ ] Ventana abre sin errores
- [ ] Las 4 pestañas son visibles
- [ ] 50 datos se cargan automáticamente
- [ ] Tabla muestra todos los gastos
- [ ] Resumen calcula correctamente
- [ ] Gráficas se generan correctamente
- [ ] Botón "Cargar 50 Datos" funciona
- [ ] Nueva entrada se guarda al hacer clic
- [ ] Interfaz se actualiza en tiempo real
- [ ] Colores son consistentes

---

**¡Ahora ya conoces visualmente toda la aplicación! 📸**

Ejecuta: `python main.py` para ver todo en acción.
