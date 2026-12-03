"""Export the Markdown practice report with installed ReportLab and local fonts."""
from pathlib import Path
from html import escape
import re
import zipfile
import xml.etree.ElementTree as ET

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

# A DOCX is an Office Open XML package; this uses only the Python standard library.
ns = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
ET.register_namespace('w', ns)
document = ET.Element(f'{{{ns}}}document')
body = ET.SubElement(document, f'{{{ns}}}body')
for block in (root / 'docs/practice-report.md').read_text(encoding='utf-8').split('\n\n'):
    if not block.strip():
        continue
    p = ET.SubElement(body, f'{{{ns}}}p')
    heading = block.startswith('# ')
    subheading = block.startswith('## ')
    if heading or subheading:
        properties = ET.SubElement(p, f'{{{ns}}}pPr')
        ET.SubElement(properties, f'{{{ns}}}pStyle', {f'{{{ns}}}val': 'Title' if heading else 'Heading1'})
        block = block[2:] if heading else block[3:]
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', r'\1', block)
    text = text.replace('`', '').replace('\n', ' ')
    run = ET.SubElement(p, f'{{{ns}}}r')
    ET.SubElement(run, f'{{{ns}}}t').text = text
section = ET.SubElement(body, f'{{{ns}}}sectPr')
ET.SubElement(section, f'{{{ns}}}pgSz', {f'{{{ns}}}w': '11906', f'{{{ns}}}h': '16838'})
ET.SubElement(section, f'{{{ns}}}pgMar', {f'{{{ns}}}top': '900', f'{{{ns}}}bottom': '900', f'{{{ns}}}left': '900', f'{{{ns}}}right': '900'})
styles_xml = f'''<?xml version="1.0" encoding="UTF-8"?>
<w:styles xmlns:w="{ns}">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="21"/></w:rPr></w:rPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:pPr><w:spacing w:after="120"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Title"><w:name w:val="Title"/><w:basedOn w:val="Normal"/><w:rPr><w:b/><w:sz w:val="36"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="240"/></w:pPr><w:rPr><w:b/><w:sz w:val="27"/></w:rPr></w:style>
</w:styles>'''
docx = root / 'docs/practice-report.docx'
with zipfile.ZipFile(docx, 'w', compression=zipfile.ZIP_DEFLATED) as package:
    package.writestr('[Content_Types].xml', '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/><Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/></Types>')
    package.writestr('_rels/.rels', '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/></Relationships>')
    package.writestr('word/document.xml', ET.tostring(document, encoding='utf-8', xml_declaration=True))
    package.writestr('word/styles.xml', styles_xml)
    package.writestr('word/_rels/document.xml.rels', '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>')
print(docx)
