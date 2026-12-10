# 🌊 Ríos Geoproceso — Plugin de PyQGIS

![QGIS](https://img.shields.io/badge/QGIS-3.44%2B-589632?logo=qgis&logoColor=white)
![Python](https://img.shields.io/badge/PyQGIS-Python%203-3776AB?logo=python&logoColor=white)
![Curso](https://img.shields.io/badge/UNAH-CTE%20334-003366)
![Output](https://img.shields.io/badge/Salida-Capas%20en%20Memoria-orange)

Complemento desarrollado para **QGIS** que automatiza el flujo de análisis espacial sobre redes hídricas departamentales mediante geoprocesamiento vectorial en memoria.

> **Contexto académico:** Evaluación Práctica — Unidad III  
> **Asignatura:** CTE 334 — Desarrollo de Aplicaciones SIG  
> **Institución:** Universidad Nacional Autónoma de Honduras (UNAH)

---

## ⚙️ Flujo de Geoprocesamiento

Al ejecutarse, el plugin encadena tres operaciones espaciales sin escribir archivos temporales en disco (`TEMPORARY_OUTPUT`):

1. **Extracción espacial (`Clip`):** Recorta la red hídrica nacional utilizando la geometría del departamento seleccionado o filtrado.
2. **Clasificación jerárquica:** Segmenta los tramos recortados según el atributo numérico `Codigo`.
3. **Zonas de amortiguamiento (`Buffer`):** Genera áreas de influencia diferenciadas por orden hidrográfico:

| Código | Jerarquía de Red | Distancia de Buffer | Salida generada |
| :---: | :--- | :---: | :--- |
| `1` | Red Primaria | **100 m** | Capa temporal en memoria |
| `2` | Red Secundaria | **50 m** | Capa temporal en memoria |
| `3` | Red Terciaria | **20 m** | Capa temporal en memoria |

---

## 📋 Requisitos Previos

* **Software:** QGIS **3.44** o superior.
* **Insumos vectoriales:**
  * Capa de líneas de red hídrica (`Red_Hidrica_HN`) con el campo numérico **`Codigo`** (`1`, `2`, `3`).
  * Capa de polígonos de límites administrativos (`Limite_Departamental_HN`).
* **Sistema de Referencia (CRS):** Se recomienda utilizar un CRS proyectado en metros (ej. *WGS 84 / UTM zona 16N - EPSG:32616*) para garantizar precisión métrica en los buffers.

---

## 📦 Instalación

1. Descarga o clona este repositorio:
   ```bash
   git clone [https://github.com/andurayb10/CTE334-Examen03.git](https://github.com/andurayb10/CTE334-Examen03.git)


   <img width="516" height="640" alt="image" src="https://github.com/user-attachments/assets/3a0f83cd-13c4-4c37-91b2-dd17a65a4a78" />


   <img width="639" height="391" alt="image" src="https://github.com/user-attachments/assets/d10813e2-578c-445b-8ce8-7e3a2d60417a" />

