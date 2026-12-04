inscritos = {"Ana", "Luis", "Sofía", "Pedro"}
presentes_lunes = {"Juan", "Ana", "Luis"}
presentes_martes = {"Sofía", "Pedro", "Ana"}

presentes_un_solo_dia = presentes_lunes ^ presentes_martes
presentes_ambos_dias = presentes_lunes & presentes_martes
presentes_al_menos_un_dia = presentes_lunes | presentes_martes
print("Personas que asistieron un solo día:", presentes_un_solo_dia)
print("Personas que asistieron ambos días:", presentes_ambos_dias)
print("Personas que asistieron al menos un día:", presentes_al_menos_un_dia)