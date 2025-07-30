# 🛒 Predictor de Pedidos - Sistema Inteligente

Una aplicación completa en Python con interfaz gráfica para predecir la demanda de productos en pulperías usando Machine Learning.

## 🚀 Características

- **Interfaz Gráfica Intuitiva**: GUI moderna construida con tkinter
- **Machine Learning**: Modelo Random Forest para predicciones precisas
- **Visualizaciones**: Gráficos interactivos con matplotlib
- **Gestión de Datos**: Carga de CSV y generación de datos de ejemplo
- **Análisis Estadístico**: Métricas de evaluación y análisis de importancia
- **Persistencia**: Guardar y cargar modelos entrenados

## 📋 Requisitos del Sistema

- Python 3.7 o superior
- Sistema operativo: Windows, macOS, o Linux

## 🔧 Instalación

1. **Clonar o descargar** los archivos del proyecto

2. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

3. **Ejecutar la aplicación**:
```bash
python predictor_pedidos.py
```

## 📊 Formato de Datos

La aplicación espera datos con las siguientes columnas:

- `fecha`: Fecha en formato YYYY-MM-DD
- `pulperia`: Nombre de la pulpería
- `semana_mes`: Semana del mes (1-4)
- `lugar`: Ubicación geográfica
- `pedido`: Nombre del producto
- `cantidad_total`: Cantidad pedida (variable objetivo)

### Ejemplo de CSV:
```csv
fecha,pulperia,semana_mes,lugar,pedido,cantidad_total
2023-01-15,Pulpería Central,3,Centro,Producto A,125
2023-01-16,Pulpería Norte,3,Zona Norte,Producto B,89
```

## 🎯 Cómo Usar la Aplicación

### 1. Gestión de Datos
- **Cargar Datos CSV**: Importa tus propios datos históricos
- **Generar Datos de Ejemplo**: Crea un dataset sintético para pruebas
- **Entrenar Modelo**: Entrena el algoritmo de Machine Learning
- **Guardar/Cargar Modelo**: Persiste modelos entrenados

### 2. Realizar Predicciones
1. Completa los campos:
   - **Fecha**: Fecha de la predicción (YYYY-MM-DD)
   - **Pulpería**: Nombre de la pulpería
   - **Semana del Mes**: Número de semana (1-4)
   - **Lugar**: Ubicación geográfica
   - **Producto**: Nombre del producto

2. Haz clic en **"🎯 Predecir Cantidad"**

3. Revisa los resultados en el panel de estadísticas

### 3. Análisis de Resultados
- **Predicción**: Cantidad estimada de demanda
- **Intervalo de Confianza**: Rango probable (95%)
- **Recomendaciones**: Sugerencias de inventario
- **Visualizaciones**: Gráficos de análisis

## 🧠 Algoritmo de Machine Learning

### Modelo: Random Forest Regressor
- **Ventajas**:
  - Maneja variables categóricas y numéricas
  - Resistente al overfitting
  - Proporciona importancia de características
  - Robusto ante datos faltantes

### Características Utilizadas:
1. **Pulpería** (codificada)
2. **Semana del Mes** (1-4)
3. **Lugar** (codificado)
4. **Mes** (extraído de fecha)
5. **Día de la Semana** (extraído de fecha)

### Métricas de Evaluación:
- **MAE (Error Absoluto Medio)**: Promedio de errores absolutos
- **R² (Coeficiente de Determinación)**: Porcentaje de varianza explicada

## 📈 Interpretación de Resultados

### Niveles de Demanda:
- **BAJA** (< 50 unidades): Reducir inventario
- **MEDIA** (50-150 unidades): Mantener inventario normal
- **ALTA** (> 150 unidades): Aumentar inventario

### Factores Estacionales:
- **Fin de año** (Nov-Ene): Alta demanda esperada
- **Invierno** (Jun-Ago): Demanda media

## 🔧 Funcionalidades Avanzadas

### Visualizaciones Incluidas:
1. **Importancia de Características**: Qué factores más influyen
2. **Predicción con Intervalos**: Confianza estadística
3. **Distribución Histórica**: Contexto de la predicción

### Gestión de Modelos:
- Guardar modelos entrenados (formato .pkl)
- Cargar modelos previamente entrenados
- Reutilizar configuraciones de codificación

## ⚠️ Consideraciones Importantes

1. **Calidad de Datos**: Mejores datos = mejores predicciones
2. **Tamaño del Dataset**: Mínimo 100 registros recomendado
3. **Actualización Regular**: Reentrenar con datos nuevos
4. **Validación**: Verificar predicciones con datos reales

## 🐛 Solución de Problemas

### Errores Comunes:

**"Valor no encontrado en los datos de entrenamiento"**
- Solución: Usar solo valores que existen en el dataset de entrenamiento

**"Primero debe cargar datos"**
- Solución: Cargar CSV o generar datos de ejemplo antes de entrenar

**Error al cargar CSV**
- Verificar formato de columnas
- Asegurar codificación UTF-8

### Requisitos de Hardware:
- **RAM**: Mínimo 4GB (8GB recomendado)
- **Espacio**: 100MB libres
- **Procesador**: Cualquier CPU moderna

## 📞 Soporte

Para problemas técnicos:
1. Verificar instalación de dependencias
2. Revisar formato de datos
3. Consultar mensajes de error en la aplicación

## 🔄 Actualizaciones Futuras

Funcionalidades planeadas:
- [ ] Predicciones múltiples (batch)
- [ ] Exportar predicciones a Excel
- [ ] Análisis de tendencias temporales
- [ ] API REST para integración
- [ ] Dashboard web complementario

## 📄 Licencia

Este proyecto está disponible bajo licencia MIT. Libre para uso comercial y personal.

---

**¡Desarrollado con ❤️ para optimizar la gestión de inventarios en pulperías!**