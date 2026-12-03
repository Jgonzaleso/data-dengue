-- 05_poblacion_vulnerable.sql
-- Letalidad por grupo de edad y sexo

-- Grupos de edad: riesgo individual + peso en el sistema
SELECT grupo, casos, defunciones, letalidad,
       ROUND((casos::decimal / SUM(casos) OVER()) * 100, 1) AS pct_de_casos,
       ROUND((defunciones::decimal / SUM(defunciones) OVER()) * 100, 1) AS pct_de_muertes
FROM curso_vida_sexo
WHERE grupo NOT IN ('Masculino', 'Femenino')
ORDER BY letalidad DESC;

-- Comparacion por sexo
SELECT grupo, casos, defunciones, letalidad
FROM curso_vida_sexo
WHERE grupo IN ('Masculino', 'Femenino')
ORDER BY defunciones DESC;