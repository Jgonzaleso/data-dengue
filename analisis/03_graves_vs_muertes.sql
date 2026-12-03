-- 03_graves_vs_muertes.sql
-- Que % de casos graves mueren por departamento
-- Hallazgo: Lambayeque convierte mas graves en muertes
-- que San Martin a pesar de tener mas recursos

-- JOIN entre defunciones y forma clinica
-- d = defunciones_x_depto, f = forma_clinica_x_depto
-- ON d.geo = f.departamento -> punto de union entre tablas
SELECT d.geo,
       d.defunciones_dengue,
       f.casos_grave,
       ROUND((d.defunciones_dengue::decimal / f.casos_grave) * 100, 2) AS pct_graves_que_mueren
FROM defunciones_x_depto d
JOIN forma_clinica_x_depto f ON d.geo = f.departamento
WHERE f.casos_grave > 0
ORDER BY pct_graves_que_mueren DESC;

-- Comparacion directa Lambayeque vs San Martin
SELECT d.geo,
       d.defunciones_dengue,
       f.casos_grave,
       ROUND((d.defunciones_dengue::decimal / f.casos_grave) * 100, 2) AS pct_graves_que_mueren
FROM defunciones_x_depto d
JOIN forma_clinica_x_depto f ON d.geo = f.departamento
WHERE d.geo IN ('LAMBAYEQUE', 'SAN MARTIN')
ORDER BY pct_graves_que_mueren DESC;