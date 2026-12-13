# Análisis de Dengue en Perú 2026

Análisis end-to-end de la epidemia de dengue en Perú: limpieza de datos con Python, consultas analíticas en PostgreSQL y reporte interactivo en Power BI.

**Fuente:** Centro Nacional de Epidemiología, Prevención y Control de Enfermedades (CDC Perú, MINSA), Sala Situacional del Dengue. Datos hasta la **Semana Epidemiológica 45 de 2026**.

**Proceso:** sigue las etapas de CRISP-DM: pregunta de negocio → entendimiento de los datos → limpieza → análisis → evaluación (limitaciones) → comunicación (reporte y video).

---

## Pregunta

¿Dónde se concentran las muertes por dengue en 2026 y qué intervención de bajo costo podría reducirlas?

## Hallazgo principal

> Las muertes no siguen a los casos. La Libertad tiene más casos que cualquier otra región (23,222) y 11 muertes confirmadas. **Lambayeque tiene menos casos (18,343) y 33 muertes**: es la región con más muertes del país.
>
> En Lambayeque murieron **33 de sus 71 casos graves (46 %)**, frente a **18 de 64 en San Martín (28 %)**. La diferencia es estadísticamente significativa (prueba exacta de Fisher, p ≈ 0.03), aunque con números pequeños.

**Hipótesis (no demostrada con estos datos):** el riesgo está en lo que pasa *después* del diagnóstico. Según la literatura clínica (OMS), el dengue tiene una **fase crítica entre los días 4 y 6**, cuando baja la fiebre. Un paciente clasificado como leve y enviado a casa puede agravarse sin seguimiento.

**Propuesta de intervención:** llamada o WhatsApp activo al día 4 para los pacientes clasificados como leves, priorizando adultos mayores (60+), niños (0–11) y las regiones de Lambayeque, Piura y La Libertad. No requiere infraestructura nueva, solo protocolo y organización. Sería necesario un piloto para medir su efecto.

---

## Estructura

```
data-dengue/
├── 01_limpieza-pandas/
│   ├── datos/
│   │   ├── raw/              ← archivos originales del CDC (sin tocar)
│   │   └── limpio/           ← datos procesados listos para SQL y Power BI
│   ├── limpieza.py           ← pipeline de limpieza + validaciones de calidad
│   └── requirements.txt
│
├── 02_consultas-postgresql/
│   ├── 01_exploracion.sql
│   ├── 02_muertes_x_depto.sql
│   ├── 03_graves_vs_muertes.sql
│   ├── 04_casos_x_año.sql
│   ├── 05_poblacion_vulnerable.sql
│   ├── 06_analisis_trujillo.sql
│   └── 07_resumen_hipotesis.sql
│
└── 03_presentacion-power-bi/
    ├── video data dengue.pbip   ← reporte interactivo (9 páginas)
    └── recursos-video-ia/       ← imágenes ilustrativas generadas con IA (no son datos)
```

---

## Stack técnico

| Herramienta | Uso |
|---|---|
| Python 3 + pandas | Limpieza, transformación y validación de 7 fuentes de datos |
| PostgreSQL | Consultas analíticas y validación de hipótesis |
| Power BI (.pbip) | Reporte interactivo de 9 páginas, medidas DAX versionadas en git |

---

## Cómo reproducir

**1. Limpieza y validación de datos**
```bash
cd 01_limpieza-pandas
pip install -r requirements.txt
python -X utf8 limpieza.py
```
Genera los 7 archivos limpios en `datos/limpio/` y ejecuta las validaciones de calidad. Si algún control falla, el script se detiene.

**2. Consultas SQL**
Cargar los 7 archivos de `datos/limpio/` en una base PostgreSQL `dengue_2026` (una tabla por archivo, mismo nombre sin el número inicial) y ejecutar los scripts en orden, de `01_exploracion.sql` a `07_resumen_hipotesis.sql`.

**3. Reporte Power BI**
Abrir `03_presentacion-power-bi/video data dengue.pbip` con Power BI Desktop. Requiere la base PostgreSQL local del paso 2.

---

## Calidad de datos

El script `limpieza.py` verifica automáticamente, siguiendo las dimensiones de calidad de ISO/IEC 25012:

| Dimensión | Control |
|---|---|
| Unicidad | Un registro por departamento (25: 24 departamentos + Callao) |
| Consistencia | La suma por departamento, por edad y por sexo cuadra con el total nacional (112,610 casos) |
| Integridad | El JOIN entre defunciones y forma clínica no pierde departamentos |
| Exactitud | Los 7 grupos de edad y sexo se validan por nombre, no por posición |

---

## Definiciones

| Término | Definición usada |
|---|---|
| **Muertes confirmadas** | `defunciones_dengue`: **110** en 2026. Se usan en el análisis por departamento. |
| **Muertes totales** | Confirmadas + en investigación: **148** en 2026 (38 en investigación). El CDC solo publica el desglose por edad y sexo con este total. |
| **Letalidad** | Muertes confirmadas / casos × 100 (se recalculó; la del archivo original usa muertes totales). |
| **% de graves que mueren** | Muertes confirmadas / casos de dengue grave. Es una aproximación: los datos no indican si cada fallecido fue clasificado antes como grave. |
| **Casos** | Confirmados + probables. |

---

## Cifras clave (SE 45, 2026)

| Indicador | Valor |
|---|---|
| Casos (confirmados + probables) | 112,610 |
| Muertes confirmadas | 110 |
| Muertes totales (incluye 38 en investigación) | 148 |
| Letalidad nacional (confirmadas) | 0.10 % |
| Lambayeque: graves que mueren | 33 de 71 (46 %) |
| San Martín: graves que mueren | 18 de 64 (28 %) |
| Semana 45 | 9,313 casos · 19 muertes en una semana |
| Lima: 2024 → 2026 | 87,824 → 10,107 casos (−88 %) |
| Lambayeque: 2021 → 2023 → 2026 | 822 → 30,867 (pico) → 18,343 casos |
| Muertes totales por año (2021–2026) | 43 · 86 · **444** · 261 · 56 · 148 |

---

## Limitaciones

- **Correlación, no causalidad.** Los datos son consistentes con la hipótesis del seguimiento, pero no la prueban.
- **Los días 4–6 no están en los datos.** Ninguna variable registra el día de enfermedad del paciente; la fase crítica proviene de la literatura clínica. Las semanas epidemiológicas son semanas del calendario.
- **Falacia ecológica.** Los datos son totales por departamento: no permiten concluir sobre el comportamiento individual de los pacientes. Tampoco hay datos de recursos hospitalarios por región.
- **Diferencias de vigilancia.** Lambayeque tiene 41 % de casos *probables* frente a 7 % en San Martín. Distintas prácticas de diagnóstico pueden explicar parte de la diferencia en casos graves y muertes.
- **Números pequeños.** 71 y 64 casos graves: los porcentajes tienen mucha incertidumbre.
- **Sin ID de paciente.** No se puede rastrear si una persona aparece dos veces (consulta temprana y reingreso grave).
- **Muestra de Trujillo.** Los 2,000 registros individuales son de **2000 a 2024**, no de 2026, y no se conoce el método de muestreo. Se usan solo como referencia descriptiva. La diferencia de casos con signos de alarma entre mujeres (8.4 %) y hombres (6.1 %) **no es significativa** (p ≈ 0.06).
- **Variables no controladas:** calidad de atención por región, comorbilidades, automedicación (ibuprofeno y aspirina están contraindicados), serotipo del virus.

---

## Precisiones sobre el video

El video del canal se grabó antes de esta revisión. Las cifras correctas son las de este README:

- En 2026 hubo **110 muertes confirmadas** y **148 en total** (incluye 38 en investigación).
- 2026 **no es el año con más muertes**: en 2023 hubo 444 y en 2024, 261.
- Los días 4–6 son una hipótesis basada en la literatura clínica, no un resultado de estos datos.
- Lambayeque tuvo su pico de casos en 2023. Lo que destaca en 2026 es su número de muertes, no un aumento continuo de casos.

---

## Datos fuente

| Archivo | Descripción |
|---|---|
| `BASE_CRUDA_DENGUE_2026.xlsx` | Base con las 7 hojas consolidadas (ver hoja `LEEME`) |
| `casos_y_defunciones_por_departamentos_2026_*.xlsx` | Casos y muertes por región |
| `casos_totales_por_año_y_departamentos_*.xlsx` | Serie histórica 2021–2026 (corte SE 45 en todos los años) |
| `casos_por_tipo_de_diagnóstico_y_forma_clínica_*.xlsx` | Distribución por gravedad clínica |
| `casos_y_defunciones_por_curso_de_vida_y_sexo_*.xlsx` | Grupo de edad y sexo (muertes totales) |
| `tabla_de_indicadores_de_dengue_*.xlsx` | Indicadores nacionales 2021–2026 |
| `dengue_trujillo_muestra.csv` | 2,000 registros individuales de Trujillo, años 2000–2024 |
| `pantallazos-cdc/` | Capturas de la Sala Situacional del CDC |

---

## Estado

- [x] Limpieza de datos con pandas (7 fuentes) + validaciones de calidad
- [x] Carga a PostgreSQL (base `dengue_2026`)
- [x] Análisis SQL (7 scripts)
- [x] Reporte Power BI (9 páginas)
- [x] Video publicado
- [ ] Script de carga a PostgreSQL (DDL) para reproducir sin pasos manuales
