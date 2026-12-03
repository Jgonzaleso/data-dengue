-- 07_resumen_hipotesis.sql
-- Consulta final que sostiene la hipotesis del analisis
--
-- HIPOTESIS: Las muertes se concentran donde el sistema
-- espera que el paciente regrese. Lambayeque tiene mas
-- recursos que San Martin pero mas muertes porque sus
-- pacientes se van confiados y no regresan hasta tarde.
--
-- INTERVENCION: Llamada activa dias 4-6 priorizando
-- adultos mayores (60+) y ninos (0-11)

-- Tabla resumen: muertes, graves y eficiencia del sistema
-- NULLIF(x, 0) -> si x es 0 devuelve NULL en vez de error
-- evita division por cero sin filtrar filas con WHERE
SELECT
    d.geo AS departamento,
    d.casos,
    d.defunciones_dengue AS muertes,
    f.casos_grave AS graves,
    ROUND((d.defunciones_dengue::decimal / NULLIF(f.casos_grave, 0)) * 100, 1) AS pct_graves_que_mueren,
    ROUND((d.defunciones_dengue::decimal / NULLIF(d.casos, 0)) * 100, 2) AS letalidad_real
FROM defunciones_x_depto d
JOIN forma_clinica_x_depto f ON d.geo = f.departamento
WHERE d.defunciones_dengue > 0
ORDER BY muertes DESC;