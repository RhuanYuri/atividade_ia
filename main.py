from google import genai
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from dotenv import load_dotenv
import os
from reportlab.lib.styles import getSampleStyleSheet

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

with open("texto.txt", "r", encoding="utf-8") as f:
    texto = f.read()

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
    Você é uma inteligência artificial que cria fábulas,
    crie uma fábula explicando de forma simbólica e leve como surgiu a Inteligência Artificial.
    Use como base o seguinte texto:

    {texto}

    Retorne apenas em texto simples.
    """
)

fabula_text = response.text

doc = SimpleDocTemplate("resposta.pdf")
styles = getSampleStyleSheet()
story = []
story.append(Paragraph("Fábula:", styles["Heading2"]))
story.append(Spacer(1, 12))
story.append(Paragraph(fabula_text.replace("\n", "<br/>"), styles["Normal"]))
doc.build(story)

print("PDF gerado com sucesso!")
