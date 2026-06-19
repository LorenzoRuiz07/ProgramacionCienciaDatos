# 📊 Inteligencia de Mercado y Predicción en Google Play Store

**Autores:** Lorenzo Ruiz & Millaray Peñaloza  
**Asignatura:** Programación para la Ciencia de Datos (SCY1101)  

## 🎯 Descripción del Proyecto
Este proyecto es una solución analítica end-to-end (ETL, Modelado y Despliegue) diseñada para mitigar el riesgo financiero al lanzar nuevas aplicaciones móviles en la Google Play Store. Mediante técnicas de **Machine Learning**, el sistema predice si una aplicación alcanzará una calificación de excelencia (Rating >= 4.3) basándose en sus características técnicas y de mercado.

## 🛠️ Arquitectura y Tecnologías
La solución fue construida utilizando un flujo de trabajo profesional simulado:
* **Lenguaje:** Python 3
* **ETL e Integración:** Pandas, Requests (API REST de Divisas), SQLite.
* **Machine Learning:** Scikit-Learn (Random Forest, K-Means, GridSearchCV).
* **Despliegue y Visualización:** Dash y Plotly.

## 📁 Estructura del Repositorio
* `/dashboard/`: Contiene el script `app.py` con el panel interactivo Dash adaptado para audiencias técnicas y gerenciales.
* `/etl/`: Script de integración automatizada de las fuentes de datos.
* `/notebooks/`: Cuaderno de Google Colab con el Análisis Exploratorio (EDA) y entrenamiento del modelo predictivo.
* `/docs/`: Documentación formal, informe ejecutivo y conclusiones de negocio.

## 💡 Principales Hallazgos de Negocio
A través de la extracción de la importancia de variables del modelo Random Forest, logramos descubrir que:
1. **La comunidad es el rey:** El volumen de `Reviews` concentra el **50% del peso predictivo** del éxito.
2. **El modelo de monetización es secundario:** El `Price` (Precio) tiene un impacto marginal del 3%. La recomendación corporativa es priorizar la fidelización de la comunidad y la generación de reseñas por sobre estrategias agresivas de precios.

## 🚀 Cómo ejecutar el Dashboard
1. Clonar el repositorio.
2. Instalar las dependencias (`pip install dash pandas plotly`).
3. Ejecutar el panel localmente: `python dashboard/app.py`.