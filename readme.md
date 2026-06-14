# Perfilado de Datos CSV

## Descripción

Este proyecto implementa un módulo de **perfilado de datos (Data Profiling)** para archivos CSV utilizando Python y Pandas.

El módulo analiza automáticamente un conjunto de datos y genera un reporte con métricas relacionadas con el almacenamiento, volumen y estructura de la información, permitiendo evaluar la calidad del dataset antes de su procesamiento.

El proyecto fue desarrollado para su integración dentro del sistema **STORI Validation**.

---

## Estructura del proyecto

```
├── 📁 data
│   └── 📄 H_Rates.csv (Data Base)
├── 📝 Arbol_Carpetas.md
├── 🐍 main.py
├── 🐍 perfiladoCSV.py
├── 📝 readme.md
└── 📄 requirements.txt
```

---

## Requisitos

- Python 3.10 o superior
- Pandas

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

---

## Ejecución

Desde la carpeta del proyecto ejecutar:

```bash
python main.py
```

o en terminal meterse ala carpeta fuente del servicio
/Perfilado de datos CSV

Y ejecutar el archivo main

```bash
python3 main.py
```

---

## Funcionamiento

El módulo recibe la ruta de un archivo CSV y calcula automáticamente las siguientes métricas generales:

- Tamaño del archivo (MB)
- Total de registros
- Total de columnas
- Memoria RAM estimada

Posteriormente realiza un perfilado por cada columna obteniendo:

- Nombre de la columna
- Tipo de dato
- Cantidad de valores nulos
- Cantidad de valores únicos
- Memoria utilizada

Toda esta información se almacena en un diccionario llamado `reporte`.

---

## Ejemplo

```python
from perfiladoCSV import perfilado_csv

reporte = perfilado_csv("data/H_Rates.csv")

print(reporte["metricas_generales"])
```

Salida esperada:

```
---- Metricas de Almacenamiento y Volumen ----

Tamaño del archivo (MB): 4.9265
Total de registros: 34211
Total de columnas: 17
Memoria RAM estimada (MB): 22.7046
```

---

## Archivos principales

### perfiladoCSV.py

Contiene la función:

```python
perfilado_csv(ruta_csv)
```

La cual recibe la ruta de un archivo CSV y devuelve un diccionario con todas las métricas obtenidas.

### main.py

Ejemplo de utilización del módulo y visualización de resultados.

---

## Autor

Jesús Eduardo Leal Gámez

Junio 2026