-- 06_analisis_trujillo.sql
-- Muestra individual Trujillo (2000 registros)
-- Unica tabla con un registro por paciente
-- Permite cruzar edad, sexo y forma clinica

-- Distribucion por forma clinica
-- COUNT(*) cuenta filas, OVER() calcula el total para sacar %
SELECT enfermedad, COUNT(*) AS casos,
       ROUND(COUNT(*)::decimal / SUM(COUNT(*)) OVER() * 100, 1) AS porcentaje
FROM muestra_trujillo
GROUP BY enfermedad
ORDER BY casos DESC;

-- Casos por año en Trujillo
SELECT ano, COUNT(*) AS casos
FROM muestra_trujillo
GROUP BY ano
ORDER BY ano;

-- Casos con signos de alarma o graves por grupo de edad
-- CASE WHEN -> crea categorias segun condicion (como if/else)
SELECT
       CASE
           WHEN tipo_edad = 'M' THEN 'Bebe'
           WHEN edad < 12 THEN 'Niño'
           WHEN edad < 18 THEN 'Adolescente'
           WHEN edad < 30 THEN 'Joven'
           WHEN edad < 60 THEN 'Adulto'
           ELSE 'Adulto mayor'
       END AS grupo_edad,
       COUNT(*) AS casos
FROM muestra_trujillo
WHERE enfermedad != 'DENGUE SIN SIGNOS DE ALARMA'
GROUP BY grupo_edad
ORDER BY casos DESC;