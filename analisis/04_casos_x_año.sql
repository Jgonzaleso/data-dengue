-- 04_casos_x_año.sql
-- Evolucion del brote 2021-2026 por departamento
-- Todos los años medidos al corte SE45 para ser comparables

-- Total nacional por año
SELECT
    SUM(casos_2021) AS total_2021,
    SUM(casos_2022) AS total_2022,
    SUM(casos_2023) AS total_2023,
    SUM(casos_2024) AS total_2024,
    SUM(casos_2025) AS total_2025,
    SUM(casos_2026) AS total_2026
FROM "casos_x_año_depto";

-- Top 5 departamentos con mas casos en 2026
SELECT departamento, casos_2026
FROM "casos_x_año_depto"
ORDER BY casos_2026 DESC
LIMIT 5;

-- Lima vs Lambayeque: evolucion comparada
-- Lima bajo drasticamente, Lambayeque sigue subiendo
SELECT departamento, casos_2021, casos_2022, casos_2023, casos_2024, casos_2025, casos_2026
FROM "casos_x_año_depto"
WHERE departamento IN ('LIMA', 'LAMBAYEQUE')
ORDER BY departamento;