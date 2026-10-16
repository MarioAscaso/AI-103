from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'Manual del Empleado - Contoso Inc.', 0, 1, 'C')

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Página {self.page_no()}', 0, 0, 'C')

pdf = PDF()
pdf.add_page()
pdf.set_font('Arial', '', 12)

texto_pag_1 = """
Bienvenido a Contoso Inc.
Este manual contiene las políticas oficiales de la empresa.

1. Horario Laboral
El horario de oficina estándar es de 09:00 a 18:00 de lunes a jueves.
Los viernes la jornada termina a las 15:00.

2. Beneficios Médicos
Contoso ofrece un seguro médico privado con cobertura dental para todos los empleados con un contrato indefinido.
El seguro cubre el 80% de los tratamientos odontológicos.
"""

texto_pag_2 = """
3. Política de Trabajo Remoto
Se permite trabajar desde casa hasta 2 días a la semana, previa aprobación del manager directo.
Es obligatorio asistir a la oficina el primer lunes de cada mes para la reunión general.

4. Gastos de Viaje
La dieta diaria para viajes nacionales es de 50 euros.
Para viajes internacionales, la dieta asciende a 90 euros diarios.
Se requiere guardar todos los recibos originales.
"""

pdf.multi_cell(0, 10, texto_pag_1)
pdf.add_page()
pdf.multi_cell(0, 10, texto_pag_2)

pdf.output('Manual_Empleado.pdf')
print("Archivo 'Manual_Empleado.pdf' generado correctamente.")
