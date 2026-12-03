"""Export the Markdown practice report with installed ReportLab and local fonts."""
from pathlib import Path
from html import escape
import re

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak

root = Path(__file__).resolve().parents[2]
font = Path('C:/Windows/Fonts/arial.ttf')
bold = Path('C:/Windows/Fonts/arialbd.ttf')
if font.exists() and bold.exists():
    pdfmetrics.registerFont(TTFont('ReportText', str(font)))
    pdfmetrics.registerFont(TTFont('ReportBold', str(bold)))
    normal, strong = 'ReportText', 'ReportBold'
else:
    normal, strong = 'Helvetica', 'Helvetica-Bold'
styles = getSampleStyleSheet()
for name in ['Normal', 'BodyText', 'Heading1', 'Heading2', 'Title']:
    styles[name].fontName = strong if name.startswith('Heading') or name == 'Title' else normal
styles['BodyText'].fontSize = 10
styles['BodyText'].leading = 14
styles['BodyText'].spaceAfter = 8
styles.add(ParagraphStyle(name='Caption', fontName=normal, fontSize=9, leading=12, textColor=colors.HexColor('#475569'), spaceAfter=8))

def inline(text):
    text = escape(text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', text)
    text = re.sub(r'`([^`]+)`', r'\1', text)
    return text

story = []
for block in (root / 'docs/practice-report.md').read_text(encoding='utf-8').split('\n\n'):
    if block.startswith('# '):
        story.append(Paragraph(inline(block[2:]), styles['Title']))
    elif block.startswith('## '):
        story.append(Paragraph(inline(block[3:]), styles['Heading2']))
    elif block.strip():
        story.append(Paragraph(inline(block).replace('  \n', '<br/>').replace('\n', ' '), styles['BodyText']))

story.append(PageBreak())
story.append(Paragraph('Selected genuine screenshots', styles['Heading1']))
for filename, caption in [
    ('validation-before-desktop.png', 'Original validation feedback at the baseline.'),
    ('validation-after-desktop.png', 'Improved validation feedback after the focused change.'),
    ('running-application.png', '120-minute adjacent interval remains Available; fictional bookings are unchanged.'),
    ('github-merge-status.png', 'Actual GitHub status of implementation PR #3. No prior human approval was recorded.'),
]:
    path = root / 'evidence/screenshots' / filename
    if path.exists():
        image = Image(str(path))
        ratio = min(480 / image.imageWidth, 360 / image.imageHeight)
        image.drawWidth = image.imageWidth * ratio
        image.drawHeight = image.imageHeight * ratio
        story.extend([image, Spacer(1, 6), Paragraph(escape(caption), styles['Caption']), Spacer(1, 12)])

def footer(canvas, doc):
    canvas.setFont(normal, 8)
    canvas.drawRightString(A4[0] - 44, 24, f'Practice #14 | {doc.page}')

target = root / 'docs/practice-report.pdf'
SimpleDocTemplate(str(target), pagesize=A4, rightMargin=44, leftMargin=44, topMargin=42, bottomMargin=42, title='AI-Driven Software Engineering — Practice #14', author='').build(story, onFirstPage=footer, onLaterPages=footer)
print(target)
