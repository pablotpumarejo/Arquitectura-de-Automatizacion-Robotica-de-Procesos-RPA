# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 14:53:00 2026

@author: pablo
"""

import pandas as pd
import glob

print("🤖 Despertando al Robot Oficinista...")

# ==========================================
# 1. EXTRACCIÓN (Barrer la carpeta)
# ==========================================
# glob busca todos los archivos que terminen en .xlsx y tengan ese patrón
archivos_encontrados = glob.glob("Ventas_Mensuales_*.xlsx")
print(f"📂 Encontré {len(archivos_encontrados)} reportes regionales.")

# ==========================================
# 2. TRANSFORMACIÓN (Unir y Limpiar)
# ==========================================
print("🔄 Unificando los archivos...")
lista_de_tablas = []

for archivo in archivos_encontrados:
    df_temporal = pd.read_excel(archivo)
    lista_de_tablas.append(df_temporal)

# Pegamos todos los archivos uno debajo del otro
df_maestro = pd.concat(lista_de_tablas, ignore_index=True)
print(f"📊 Archivos unificados. Total de registros: {len(df_maestro)}")

# Búsqueda y destrucción de errores (Limpieza de Datos)
registros_nulos = df_maestro.isnull().sum().sum()
if registros_nulos > 0:
    print(f"⚠️ ¡Alerta! El robot detectó {registros_nulos} celda(s) vacía(s) en los reportes.")
    print("🧹 Limpiando datos: Rellenando la celda vacía con $0 para no arruinar la contabilidad...")
    df_maestro["Ingreso_USD"] = df_maestro["Ingreso_USD"].fillna(0)

# ==========================================
# 3. ANÁLISIS (La Tabla Dinámica)
# ==========================================
print("📈 Calculando el resumen para los directivos...")
# Hacemos exactamente lo mismo que una Pivot Table de Excel, pero en Python
resumen_ejecutivo = pd.pivot_table(
    df_maestro, 
    values='Ingreso_USD', 
    index='Vendedor_Asignado', 
    columns='Zona', 
    aggfunc='sum',
    fill_value=0 # Si un vendedor no vendió en una zona, ponle 0 en vez de dejarlo en blanco
)

# ==========================================
# 4. CARGA (Exportar el Reporte Maestro)
# ==========================================
nombre_final = "Reporte_Maestro_Consolidado.xlsx"
print(f"💾 Guardando el reporte final en: {nombre_final}")

# Guardamos en un Excel con dos pestañas distintas para que se vea súper profesional
with pd.ExcelWriter(nombre_final, engine='openpyxl') as writer:
    resumen_ejecutivo.to_excel(writer, sheet_name='Resumen_Directivo')
    df_maestro.to_excel(writer, sheet_name='Base_Datos_Limpia')

print("\n✅ ¡Trabajo terminado! El robot consolidó el cierre de mes en milisegundos.")
print("☕ Misión cumplida.")

# ==========================================
# 5. DISTRIBUCIÓN (El Cartero Automático)
# ==========================================
from email.message import EmailMessage
import os

print("\n✉️ Preparando el envío a la mesa directiva...")

# 1. Redactamos el correo
correo = EmailMessage()
correo['Subject'] = '📊 Reporte Maestro Consolidado - Cierre de Mes (Automático)'
correo['From'] = 'robot.analitica@tuempresa.com'
correo['To'] = 'directores@tuempresa.com'

# El cuerpo del correo con los datos clave
mensaje = f"""
Estimado equipo directivo,

Adjunto encontrarán el Reporte Maestro Consolidado generado automáticamente.

📌 Resumen de la operación de hoy:
- Total de registros procesados: {len(df_maestro)}
- Datos faltantes detectados y corregidos: {registros_nulos}

Por favor, revisen el archivo adjunto para el desglose regional por vendedor.

Saludos cordiales,
Tu Robot de Python 🤖
"""
correo.set_content(mensaje)

# 2. Adjuntamos el Excel mágico que acabamos de crear
with open(nombre_final, 'rb') as f:
    datos_archivo = f.read()
    nombre_adjunto = os.path.basename(f.name)

correo.add_attachment(datos_archivo, maintype='application', subtype='vnd.ms-excel', filename=nombre_adjunto)

print("-" * 40)
print("📤 SIMULACIÓN DE CORREO SALIENTE:")
print(f"De: {correo['From']}\nPara: {correo['To']}\nAsunto: {correo['Subject']}")
print(f"Cuerpo: {mensaje}")
print(f"📎 Archivo adjunto preparado: {nombre_adjunto}")
print("-" * 40)
print("✅ El ciclo de automatización está completo.")