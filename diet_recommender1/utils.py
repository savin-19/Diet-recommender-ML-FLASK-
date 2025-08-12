from fpdf import FPDF
def generate_diet_pdf(user_info, diet_plan, filename='diet_plan.pdf'):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt="Personalized Diet Plan", ln=1, align='C')
    pdf.ln(10)
    pdf.cell(200, 10, txt=f"Age: {user_info['age']}", ln=1)
    pdf.cell(200, 10, txt=f"BMI: {user_info['bmi']}", ln=1)
    pdf.cell(200, 10, txt=f"Goal: {user_info['goal']}", ln=1)
    pdf.ln(10)
    pdf.multi_cell(0, 10, txt=f"Diet Plan:\n{diet_plan}")

    pdf.output(filename)
    return filename
