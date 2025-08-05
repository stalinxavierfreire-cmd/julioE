def exportar_balance_a_csv(balance_data, filename):
    import csv
    with open(filename, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        for row in balance_data:
            writer.writerow(row)
    print(f"Balance exportado a {filename}")

def exportar_balance_a_pdf(balance_data, filename):
    try:
        from fpdf import FPDF
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)
        for row in balance_data:
            pdf.cell(200, 10, txt=" | ".join([str(x) for x in row]), ln=1)
        pdf.output(filename)
        print(f"Balance exportado a {filename}")
    except ImportError:
        print("Debes instalar el paquete fpdf para exportar a PDF.")