from pathlib import Path
import json, re, subprocess
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, KeepTogether
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from pypdf import PdfReader
import os, argparse, shutil
REPO = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description='Build employer-neutral resume PDFs and text companions')
parser.add_argument('--pdftoppm', default=os.environ.get('PDFTOPPM') or shutil.which('pdftoppm'))
parser.add_argument('--qa-dir', default=str(REPO / '.qa'))
args = parser.parse_args()
if not args.pdftoppm: raise SystemExit('Provide --pdftoppm with the installed Poppler executable')
POP = Path(args.pdftoppm)
QA = Path(args.qa_dir); QA.mkdir(parents=True, exist_ok=True)
(REPO / 'deck').mkdir(exist_ok=True)

projects = {'Tasteprint': ('TypeScript, JavaScript, Vite', 'https://github.com/victorathomas01-thinker/tasteprint', ['Built and deployed a preference recommendation web application with explainable scoring and shareable result cards.', 'Implemented a typed account-sync core and automated data-contract and browser checks to validate account-data workflows.']), 'JobAgent': ('Python, FastAPI, SQLite, Playwright', 'https://github.com/victorathomas01-thinker/agent-test', ['Built public job-board API adapters feeding a shared SQLite queue and FastAPI dashboard for reviewing opportunities.', 'Added bounded retries, schema migrations and offline form rehearsal; validated workflow behavior with automated checks and a synthetic demonstration.']), 'Marvel Rivals Stat Tracker': ('JavaScript, SQL, Power BI', 'https://github.com/victorathomas01-thinker/marvel-rivals-stat-tracker', ['Built a browser extension to parse match results, identify player teams and deduplicate records before exporting validated history.', 'Created a relational SQL and Power BI reporting model using synthetic demonstration data; tested parsing and export replay with saved fixtures.'])}

styles = {'name': ParagraphStyle('name', fontName='Helvetica-Bold', fontSize=19, leading=22, alignment=TA_CENTER, spaceAfter=4), 'contact': ParagraphStyle('contact', fontName='Helvetica', fontSize=9.2, leading=12, alignment=TA_CENTER, spaceAfter=8), 'section': ParagraphStyle('section', fontName='Helvetica-Bold', fontSize=10.3, leading=13, spaceBefore=8, spaceAfter=3, keepWithNext=True), 'body': ParagraphStyle('body', fontName='Helvetica', fontSize=10, leading=13, spaceAfter=3), 'job': ParagraphStyle('job', fontName='Helvetica-Bold', fontSize=10, leading=13, spaceBefore=3, spaceAfter=3, keepWithNext=True), 'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=10, leading=13, leftIndent=10, firstLineIndent=-8, spaceAfter=3)}

def build(role):
    stem = 'Victor_Thomas_' + role['key']
    out = REPO / 'deck' / f'{stem}.pdf'
    story = []
    text = []

    def add(s, sty='body', html=False):
        story.append(Paragraph(s if html else escape(s), styles[sty]))
        text.append(re.sub('<[^>]+>', '', s))
    add('VICTOR THOMAS', 'name')
    add('Charlotte, NC | (910) 434-2466 | vthoma18@charlotte.edu | <link href="https://www.linkedin.com/in/victor-thomas-50a877388/">LinkedIn</link> | <link href="https://github.com/victorathomas01-thinker">GitHub</link>', 'contact', True)
    add('PROFESSIONAL SUMMARY', 'section')
    add(role['summary'])
    add('EDUCATION', 'section')
    add('University of North Carolina at Charlotte | B.S. Computer Science', 'job')
    add('Concentration: Data Science | Minor: Theatre | Expected December 2027')
    add(role['coursework'])
    add('TECHNICAL SKILLS', 'section')
    add('Python, JavaScript/TypeScript, SQL, HTML/CSS; C/C++ coursework')
    add('FastAPI, SQLite, PostgreSQL, REST APIs, Git/GitHub Actions, Playwright, Power BI; Linux/Unix and Bash basics')

    def work():
        add('WORK EXPERIENCE', 'section')
        add('The Walt Disney Company | Operations Intern | Orlando, FL | Jan-Apr 2023', 'job')
        add('- Handled emergency situations independently, coordinated with police, security and medical personnel, and documented incidents under institutional safety protocols.', 'bullet')
        add('- Communicated with guests, coworkers and leadership to resolve operational issues in a high-volume environment.', 'bullet')
        add('Richmond Community College | Lead Student Ambassador | 2018-2020', 'job')
        add('- Independently coordinated venue requests, ticketing, seating, catering and documentation while supporting customers and event operations.', 'bullet')
    if role['id'] == 'support':
        work()
    add('PROJECT EXPERIENCE', 'section')
    for name in role['order']:
        stack, url, bullets = projects[name]
        add(escape(name + ' | ' + stack) + ' | <link href="' + url + '">GitHub</link>', 'job', True)
        chosen = bullets[:1] if role['id'] == 'support' else bullets
        for b in chosen:
            add('- ' + b, 'bullet')
    if role['id'] != 'support':
        work()
    doc = SimpleDocTemplate(str(out), pagesize=(612, 792), leftMargin=40, rightMargin=40, topMargin=29, bottomMargin=29, title='Victor Thomas Resume', author='Victor Thomas')
    doc.build(story)
    pages = PdfReader(out).pages
    assert len(pages) == 1, (out, len(pages))
    extracted = '\n'.join((p.extract_text() for p in pages))
    assert '2018-2020' in extracted and 'Data Science' in extracted
    assert len(pages[0].get('/Annots', [])) >= 5
    out.with_suffix('.md').write_text('\n\n'.join(text) + '\n', encoding='utf-8')
    subprocess.run([str(POP), '-scale-to', '1500', '-singlefile', '-png', str(out), str(QA / stem)], check=True, capture_output=True)
    print(stem, 'one page; text and links checked', flush=True)


for role in json.loads((REPO / 'tools' / 'deck.json').read_text(encoding='utf-8')):
    build(role)
