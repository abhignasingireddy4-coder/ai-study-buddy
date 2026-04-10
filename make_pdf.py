from fpdf import FPDF

pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="AI Study Notes", ln=True, align="C")
pdf.multi_cell(0, 10, txt="Artificial Intelligence (AI) is the simulation of human intelligence processes by machines.\n\nKey areas include:\n- Machine Learning\n- Natural Language Processing\n- Computer Vision")

pdf.output("test_notes.pdf")
