# 🤖 RPA Corporativo: Automatización de Reportes y ETL Pipeline

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458.svg)
![RPA](https://img.shields.io/badge/Automation-RPA-orange.svg)
![Excel](https://img.shields.io/badge/Reporting-Excel%2FOpenPyXL-green.svg)

## 📌 Visión General
Este proyecto es un script de **Automatización Robótica de Procesos (RPA)** construido en Python. Resuelve uno de los cuellos de botella más comunes en corporativos: la consolidación manual de múltiples reportes regionales dispersos y la posterior distribución de resultados.

El objetivo de negocio es erradicar el trabajo manual repetitivo, reduciendo un proceso propenso a errores humanos que toma horas a una ejecución estructurada de escasos milisegundos, garantizando la integridad de los datos financieros.

## 🚀 Arquitectura del Flujo de Trabajo (Pipeline)

* **1. Extracción Dinámica (`glob`):** El motor escanea de forma autónoma directorios locales o en red para identificar y recolectar todos los archivos `.xlsx` fragmentados de las distintas zonas operativas.
* **2. Limpieza de Datos e Integridad (`pandas`):** * Unificación vertical masiva de registros.
  * Detección algorítmica de valores nulos (NaN) o celdas vacías (Data Quality Check).
  * Imputación de datos estructurada para evitar la ruptura de cálculos financieros posteriores.
* **3. Transformación Analítica:** Generación de un *Resumen Ejecutivo* utilizando lógica de Tablas Dinámicas (`pd.pivot_table`) estructurada en un cruce de Vendedores vs. Regiones.
* **4. Carga y Exportación:** Creación de un archivo Maestro multi-pestaña, separando la base de datos limpia del reporte ejecutivo para distintas audiencias.
* **5. Distribución Automatizada (`email.message`):** Redacción dinámica de un correo electrónico corporativo, adjuntando el reporte generado y enviándolo a la mesa directiva.

## 🛠️ Stack Tecnológico

* **Lenguaje:** Python
* **Procesamiento de Datos:** Pandas
* **Manipulación de Archivos:** Glob, OS
* **I/O de Excel:** OpenPyXL
* **Protocolos de Red:** Smtplib, EmailMessage

## 💡 Impacto y Retorno de Inversión (ROI)
Este desarrollo demuestra capacidad técnica orientada al negocio. Al implementar este pipeline de consolidación de datos, una empresa logra:
1. **Ahorro de horas-hombre:** Eliminación del 100% del tiempo de *copy-paste* y formateo.
2. **Mitigación de Riesgos:** Prevención de pérdida de datos por errores humanos durante el cierre de mes.
3. **Escalabilidad:** El código procesa 3 archivos de la misma forma en que procesaría 3,000, sin impacto en el rendimiento humano.
