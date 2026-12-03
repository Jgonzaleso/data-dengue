# Análisis de Dengue en Perú 2026

Análisis end-to-end de la epidemia de dengue en Perú: limpieza de datos con Python, consultas analíticas en PostgreSQL y reporte interactivo en Power BI.

**Fuente:** Centro Nacional de Epidemiología, Prevención y Control de Enfermedades (CDC Perú) — datos hasta Semana Epidemiológica 45, 2026.

---

## Hallazgo principal

> El problema no es que los pacientes lleguen tarde al sistema — es que el sistema los clasifica una vez y los pierde de vista. El dengue se complica en los días 4–6, en casa, sin que nadie lo sepa.

**Propuesta de intervención:** llamada o WhatsApp activo al día 4 para pacientes clasificados como leves, priorizando adultos mayores (60+), niños (0–11) y las regiones de Lambayeque, Piura y La Libertad. Sin infraestructura nueva — solo protocolo y organización.

---

## Estructura

```
data-dengue/
├── 01_limpieza-pandas/
│   ├── datos/
│   │   ├── raw/          ← archivos originales del CDC
│   │   └── limpio/       ← datos procesados listos para SQL y Power BI
│   └── limpieza.py       ← pipeline de limpieza (7 fuentes → 7 outputs)
│
├── 02_consultas-postgresql/
│   ├── 01_exploracion.sql
│   ├── 02_muertes_x_depto.sql
│   ├── 03_graves_vs_muertes.sql
│   ├── 04_casos_x_año.sql
│   ├── 05_poblacion_vulnerable.sql
│   ├── 06_analisis_trujillo.sql
│   ├── 07_resumen_hipotesis.sql
│   └── resultados/       ← capturas de hallazgos clave
│
└── 03_presentacion-power-bi/
    └── video data dengue.pbip   ← reporte interactivo (9 páginas)
```

---

## Stack técnico

| Herramienta | Uso |
|---|---|
| Python 3 + pandas | Limpieza y transformación de 7 fuentes de datos |
| PostgreSQL | Consultas analíticas y validación de hipótesis |
| Power BI (.pbip) | Reporte interactivo de 9 páginas |

---

## Cómo reproducir

**1. Limpieza de datos**
```bash
# Requiere: pip install pandas openpyxl
cd 01_limpieza-pandas
python -X utf8 limpieza.py
```
Genera los 7 archivos limpios en `datos/limpio/`.

**2. Consultas SQL**
```sql
-- Cargar los datos limpios en PostgreSQL, luego ejecutar en orden:
-- 02_consultas-postgresql/01_exploracion.sql  →  07_resumen_hipotesis.sql
```

**3. Reporte Power BI**
```
Abrir: 03_presentacion-power-bi/video data dengue.pbip
Requiere: Power BI Desktop + conexión a PostgreSQL local
```

---

## Datos fuente

| Archivo | Descripción |
|---|---|
| `BASE_CRUDA_DENGUE_2026.xlsx` | Base cruda con múltiples hojas — punto de partida |
| `casos_y_defunciones_por_departamentos_2026_*.xlsx` | Muertes y casos confirmados por región |
| `casos_totales_por_año_y_departamentos_*.xlsx` | Serie histórica 2021–2026 (SE45) |
| `casos_por_tipo_de_diagnóstico_y_forma_clínica_*.xlsx` | Distribución por gravedad clínica |
| `casos_y_defunciones_por_curso_de_vida_y_sexo_*.xlsx` | Análisis por grupo etario y sexo |
| `tabla_de_indicadores_de_dengue_*.xlsx` | Indicadores nacionales resumen |
| `dengue_trujillo_muestra.csv` | 2,000 registros individuales — muestra Trujillo |

---

## Cifras clave (SE45, 2026)

| Indicador | Valor |
|---|---|
| Casos confirmados | 112,610 |
| Muertes confirmadas | 120 |
| Letalidad nacional | 0.11% |
| Lambayeque — % graves que mueren | 46% |
| Semana 45 activa | 9,313 casos · 19 muertes en una semana |
| Lima: reducción 2024 → 2026 | 87,824 → 10,107 casos (−88%) |
| Lambayeque: incremento 2023 → 2026 | 822 → 30,867 casos (+3,655%) |

---

## Estado

- [x] Limpieza de datos — pandas (7 fuentes)
- [x] Carga a PostgreSQL — base `dengue_2026`
- [x] Análisis SQL — 7 scripts
- [x] Reporte Power BI — 9 páginas
