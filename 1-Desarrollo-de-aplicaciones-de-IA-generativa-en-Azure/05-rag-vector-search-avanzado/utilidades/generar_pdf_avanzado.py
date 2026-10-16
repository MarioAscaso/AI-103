from fpdf import FPDF
import random

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Manual Corporativo Avanzado - Contoso Global', 0, 1, 'C')

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()} / {{nb}}', 0, 0, 'C')

pdf = PDF()
pdf.alias_nb_pages()

# Generación de contenido denso y estructurado
secciones = [
    ("Capítulo 1: Políticas de Seguridad Informática", 
     "Todo el personal debe cambiar sus contraseñas cada 45 días. Las contraseñas deben tener una longitud mínima de 14 caracteres, incluyendo al menos dos números, un carácter especial y alternar mayúsculas y minúsculas. El uso de gestores de contraseñas aprobados por el departamento de IT (como ContosoSafe) es obligatorio. Si un empleado bloquea su cuenta por 3 intentos fallidos, deberá solicitar un desbloqueo manual mediante el formulario IT-88A firmado por su supervisor directo.\n\nPara el acceso remoto (VPN), se requiere Autenticación Multifactor (MFA) obligatoria utilizando la aplicación Microsoft Authenticator. El uso de tokens físicos RSA solo está autorizado para el personal del nivel C-Level y administradores de bases de datos de producción."),
    
    ("Capítulo 2: Beneficios Extralegales y Seguros", 
     "Contoso Global ofrece un seguro de vida por un monto equivalente a 4.5 veces el salario base anual del empleado, el cual entra en vigor tras superar el periodo de prueba de 6 meses. Además, el seguro dental cubre implantes hasta un tope de 3,500 euros anuales, y ortodoncia con un co-pago del 20% por parte del empleado.\n\nEl bono de guardería es aplicable para empleados con hijos menores de 3 años, otorgando una ayuda de 350 euros mensuales. Para solicitar este beneficio, el empleado debe enviar el certificado de nacimiento y el contrato de la guardería al departamento de RRHH (buzón de beneficios) antes del día 15 de cada mes."),
    
    ("Capítulo 3: Protocolo de Viajes y Gastos Reembolsables", 
     "Los viajes de empresa deben ser reservados a través de la plataforma interna 'ContosoTravel'. Los vuelos con una duración inferior a 6 horas deberán realizarse obligatoriamente en clase Turista. Si el vuelo excede las 6 horas, el empleado tiene derecho a viajar en clase Business (Clase J).\n\nEn cuanto al alojamiento, el límite por noche es de 150 euros para ciudades europeas, 250 dólares para Norteamérica y 30,000 yenes para Japón. Los gastos de minibar no son reembolsables bajo ninguna circunstancia. Si un empleado utiliza su vehículo particular para desplazamientos laborales, se le compensará a razón de 0.28 euros por kilómetro, con un límite mensual de 1,500 kilómetros."),
    
    ("Capítulo 4: Código de Conducta y Vestimenta", 
     "En la sede central de Madrid, el código de vestimenta es 'Business Casual' de lunes a jueves. Los viernes se aplica el 'Casual Friday', permitiendo el uso de pantalones vaqueros y calzado deportivo. Sin embargo, si un empleado tiene reuniones con clientes externos, deberá usar vestimenta formal ('Business Professional') independientemente del día de la semana.\n\nEstá estrictamente prohibido el uso de redes sociales personales desde los equipos corporativos, a excepción de LinkedIn, cuyo uso está permitido únicamente para fines de prospección de clientes (Social Selling) y networking profesional."),
    
    ("Capítulo 5: Propiedad Intelectual y Confidencialidad", 
     "Todo el código fuente, diseños, patentes y documentos creados durante la jornada laboral o utilizando equipos de la empresa son propiedad exclusiva e intransferible de Contoso Global. El empleado se compromete a no utilizar repositorios públicos (como GitHub o GitLab externos) para almacenar código corporativo. La penalización por filtración de datos confidenciales (Nivel de clasificación: 'Top Secret' o 'Confidencial') conlleva el despido disciplinario inmediato y la posibilidad de acciones legales por daños que ascienden hasta los 500,000 euros."),
    
    ("Capítulo 6: Procedimiento de Evacuación y Emergencias", 
     "En caso de alarma de incendios, los empleados del edificio Norte deben evacuar por la escalera B y dirigirse al punto de encuentro número 4 (situado junto a la fuente principal). El personal del edificio Sur debe usar la escalera A hacia el punto de encuentro 2. Bajo ningún concepto se deben utilizar los ascensores durante una emergencia. El responsable de seguridad de cada planta (identificado con chaleco amarillo) será el último en salir y deberá asegurar que nadie quede en los baños ni en las salas de reuniones acústicas."),
    
    ("Capítulo 7: Licencias y Permisos Especiales", 
     "Por mudanza (traslado de domicilio habitual), el empleado tiene derecho a 2 días naturales si es dentro de la misma comunidad autónoma, y 4 días si implica un cambio de provincia. En caso de matrimonio, se otorgan 15 días naturales que deben comenzar a contar desde el primer día laborable posterior a la boda. El permiso por fallecimiento de un familiar de primer grado es de 3 días laborables (5 días si requiere desplazamiento internacional)."),
    
    ("Capítulo 8: Uso de Inteligencia Artificial (IA) Interna", 
     "El uso de herramientas de IA generativa (como ChatGPT, Claude o Gemini) en sus versiones públicas está estrictamente prohibido para procesar datos de la empresa. Los empleados deben utilizar exclusivamente el portal 'Contoso AI Foundry'. Cualquier dato introducido en el portal interno no se utiliza para entrenar modelos externos. Si un empleado necesita procesar PII (Información Personal Identificable), debe asegurarse de activar el filtro de anonimización en el portal antes de enviar la consulta al LLM.")
]

for titulo, contenido in secciones:
    pdf.add_page()
    pdf.set_font('Arial', 'B', 14)
    pdf.cell(0, 10, titulo, 0, 1, 'L')
    pdf.ln(5)
    
    pdf.set_font('Arial', '', 11)
    # Añadimos un poco de paja (texto relleno) para hacer el documento más largo y difícil
    texto_relleno = "\n\nDe acuerdo con la normativa ISO 27001 y las leyes locales de protección de datos vigentes en la región de operaciones, así como las normativas internas del comité de dirección, se establece lo siguiente:\n\n"
    
    pdf.multi_cell(0, 7, texto_relleno + contenido.encode('latin-1', 'replace').decode('latin-1'))
    
    # Generar algunos datos tabulares simulados como texto
    if "Viajes" in titulo:
        pdf.ln(10)
        pdf.set_font('Courier', '', 10)
        pdf.multi_cell(0, 5, "ANEXO 1 - TASAS DE REEMBOLSO (Tabla)\nCiudad        | Límite Alojamiento | Dieta Máxima\n-------------------------------------------------\nParís         | 180 EUR            | 95 EUR\nLondres       | 200 GBP            | 110 GBP\nBerlín        | 140 EUR            | 85 EUR\nNueva York    | 300 USD            | 120 USD")

pdf.output('Manual_Corporativo_Avanzado.pdf')
print("Archivo 'Manual_Corporativo_Avanzado.pdf' (8 páginas completas) generado correctamente.")
