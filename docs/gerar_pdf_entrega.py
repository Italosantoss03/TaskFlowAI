"""Gera docs/Documento_Entrega.pdf. Uso: python docs/gerar_pdf_entrega.py [link_youtube] [link_instagram]
Requer: pip install reportlab"""
import sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle
from reportlab.lib import colors

yt = sys.argv[1] if len(sys.argv) > 1 else "(a preencher após publicação)"
ig = sys.argv[2] if len(sys.argv) > 2 else "(a preencher após publicação)"
REPO = "https://github.com/Italosantoss03/TaskFlowAI"
membros = [("Italo Waldecy Pereira dos Santos", "01711819"), ("Hugo Duarte Dias", "01635828"),
           ("Caio Gomes Ferrão D'ávila", "01600639"), ("Helio Gomes Cunha", "01599651"),
           ("Caetano Mesquita", "01619888")]

st = getSampleStyleSheet()
H, B = st["Heading2"], st["BodyText"]
out = Path(__file__).with_name("Documento_Entrega.pdf")
doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm,
                        title="Entrega Final - Fábrica de Software", author="Equipe TaskFlow AI")
p = lambda t, s=B: Paragraph(t, s)
tbl = Table([["Nome completo", "Matrícula"]] + [list(m) for m in membros], colWidths=[11*cm, 5*cm])
tbl.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#6c7bff")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                         ("GRID", (0, 0), (-1, -1), 0.5, colors.grey), ("FONTSIZE", (0, 0), (-1, -1), 10)]))
el = [p("Entrega Final — Fábrica de Software", st["Title"]),
      p("<b>Disciplina:</b> 20262 - Fábrica de Software (integrada a Tópicos Avançados) &nbsp; <b>Turma:</b> 8NA"),
      p("<b>Projeto:</b> TaskFlow AI"), Spacer(1, 10), p("Integrantes", H), tbl, Spacer(1, 6),
      p("Descrição da solução", H),
      p("Gerenciador de tarefas para equipes de desenvolvimento. Usa <b>IA</b> (TF-IDF + Regressão Logística) para classificar "
        "prioridade e categoria das tarefas e <b>computação quântica simulada</b> (algoritmo QAOA em simulador de vetor de estado) "
        "para distribuir as tarefas entre os membros balanceando a carga de horas. Stack: Python, Flask, SQLite, scikit-learn, NumPy, Docker."),
      p("Links", H),
      p(f"<b>Repositório GitHub:</b> <link href='{REPO}'>{REPO}</link>"),
      p(f"<b>Documentos finais:</b> <link href='{REPO}/tree/main/docs'>{REPO}/tree/main/docs</link> (manual técnico, manual do usuário, "
        "modelo do banco, arquitetura, guia de instalação)"),
      p(f"<b>Vídeo horizontal (YouTube):</b> {yt}"), p(f"<b>Vídeo vertical (Instagram):</b> {ig}"),
      p("Como executar", H),
      p("<font face='Courier'>docker compose up --build</font> ou <font face='Courier'>pip install -r requirements.txt && python run.py</font>; "
        "acessar http://localhost:5000. Testes: <font face='Courier'>python -m pytest -q</font>."),
      p("Observações técnicas", H),
      p("• O componente quântico é uma simulação clássica (NumPy), não executa em hardware quântico real.<br/>"
        "• O classificador de IA foi treinado com dataset próprio pequeno (acurácia em validação cruzada: prioridade ≈ 0,67; categoria ≈ 0,83).<br/>"
        "• A aplicação não possui autenticação (escopo acadêmico).<br/>"
        "• Os links acima estão com acesso público.")]
doc.build(el)
print(out)
