# Tablero de Análisis de Abandono de Clientes Bancarios (Bank Churn)

Este proyecto presenta una solución analítica avanzada desarrollada con **Streamlit (v1.58+)**, diseñada para visualizar y comprender los factores que influyen en la retención de clientes de una institución bancaria.

## 📊 Descripción del Proyecto

El tablero proporciona una interfaz interactiva y moderna para explorar un conjunto de datos de clientes, permitiendo identificar patrones demográficos y financieros asociados al abandono (*churn*). La aplicación utiliza patrones de diseño contemporáneos, incluyendo **Material Symbols** y una paleta de colores personalizada para una experiencia de usuario optimizada.

### Características Principales:

*   **Indicadores Clave de Desempeño (KPIs)**: Visualización inmediata del total de clientes, tasa de abandono, puntaje crediticio promedio, saldo promedio y miembros activos.
*   **Análisis Geoespacial y Demográfico**: Gráficos interactivos que segmentan el abandono por geografía, grupo de edad y número de productos contratados.
*   **Explorador de Detalles**: Una herramienta de búsqueda y filtrado granular para inspeccionar registros individuales basados en apellidos, estado de abandono y rango de crédito.
*   **Exportación de Datos**: Funcionalidad para descargar la selección filtrada en formato CSV para análisis externos.
*   **Diseño Moderno**: Interfaz limpia que utiliza contenedores con bordes, alineación precisa y una paleta de colores cálida y profesional (#FFFBF1, #E36A6A).

## 🚀 Tecnologías Utilizadas

*   **Python 3.12+**
*   **Streamlit**: Marco de trabajo principal para la interfaz web.
*   **Pandas**: Procesamiento y manipulación de datos.
*   **Plotly Express**: Generación de gráficos interactivos y dinámicos.

## 🛠️ Instalación y Ejecución

1.  **Clonar el repositorio**:
    ```bash
    git clone <url-del-repositorio>
    cd bank-churn-dashboard
    ```

2.  **Instalar dependencias**:
    ```bash
    pip install -r requirements.txt
    ```

3.  **Ejecutar la aplicación**:
    ```bash
    streamlit run app.py
    ```

## 📁 Estructura de Archivos

*   `app.py`: Aplicación principal de Streamlit.
*   `Bank_Churn.csv`: Conjunto de datos principal.
*   `.streamlit/config.toml`: Configuración del tema visual personalizado.
*   `GEMINI.md`: Instrucciones y convenciones de desarrollo del proyecto.
*   `requirements.txt`: Lista de dependencias del sistema.

## 📈 Decisiones de Diseño

Se han implementado los estándares más recientes de Streamlit (v1.57+), eliminando el uso de parámetros obsoletos como `use_container_width` en favor de `width='stretch'`, y sustituyendo emojis tradicionales por la biblioteca de iconos **Material Symbols** para garantizar una estética profesional y consistente.
