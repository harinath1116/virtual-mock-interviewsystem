from fpdf import FPDF
import matplotlib.pyplot as plt
import os

def generate_score_chart(scores, output_path):
    categories = list(scores.keys())
    values = list(scores.values())

    plt.figure(figsize=(6, 4))
    bars = plt.bar(categories, values, color='skyblue')
    plt.ylim(0, 10)
    plt.ylabel("Score (out of 10)")
    plt.title("Candidate Performance")

    for bar in bars:
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, 
                 str(round(bar.get_height(), 2)), ha='center', va='bottom')

    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()

def generate_pdf_report(scores, emotions, filename="interview_report.pdf"):
    chart_path = "chart.png"
    generate_score_chart(scores, chart_path)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=14)
    pdf.cell(200, 10, txt="AI Mock Interview Report", ln=True, align='C')

    pdf.set_font("Arial", size=12)
    for category, score in scores.items():
        pdf.cell(200, 10, txt=f"{category.replace('_', ' ').title()}: {score}/10", ln=True)

    pdf.ln(10)
    pdf.cell(200, 10, txt="Emotions Detected:", ln=True)
    for e in emotions:
        pdf.cell(200, 8, txt=f"- {e}", ln=True)

    pdf.image(chart_path, x=30, y=None, w=150)
    pdf.output(filename)

    if os.path.exists(chart_path):
        os.remove(chart_path)

    return filename
