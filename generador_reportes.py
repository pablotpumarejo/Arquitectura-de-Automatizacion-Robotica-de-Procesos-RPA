# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 14:50:42 2026

@author: pablo
"""

import pandas as pd
import random
from datetime import datetime, timedelta

print("🏢 Generando el desorden corporativo (Archivos de Excel)...")

vendedores = ["Ana", "Carlos", "Beatriz", "David", "Elena", "Fernando"]
productos = ["Licencia Cloud", "Soporte Premium", "Consultoría", "Servidor Físico"]
regiones = ["Norte", "Sur", "Centro"]

# El robot va a crear un archivo distinto por cada región
for region in regiones:
    datos = []
    # Generamos 20 ventas aleatorias para cada archivo
    for _ in range(20): 
        datos.append({
            "Fecha_Venta": (datetime.now() - timedelta(days=random.randint(0, 15))).strftime("%Y-%m-%d"),
            "Vendedor_Asignado": random.choice(vendedores),
            "Tipo_Producto": random.choice(productos),
            "Zona": region,
            "Ingreso_USD": random.randint(500, 8500)
        })
    
    df = pd.DataFrame(datos)
    
    # Metemos un pequeño "error" a propósito en el archivo Sur (típico de la vida real)
    if region == "Sur":
        df.loc[2, 'Ingreso_USD'] = None  # Una celda vacía
        
    nombre_archivo = f"Ventas_Mensuales_{region}.xlsx"
    df.to_excel(nombre_archivo, index=False)
    print(f"📄 Archivo generado con éxito: {nombre_archivo}")

print("\n✅ ¡Listo! Tienes 3 archivos de Excel esperándote en tu carpeta.")