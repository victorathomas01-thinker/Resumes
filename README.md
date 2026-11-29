# Victor Thomas Resume Deck

Seven employer-neutral starting points for job applications, maintained from verified project work and employment history. Choose the closest family, then adapt it to a real posting.

| Resume | Best use | PDF | Editable text |
|---|---|---|---|
| Software Engineering | Software internships and junior development | [PDF](deck/Victor_Thomas_Software_Engineering.pdf) | [Markdown](deck/Victor_Thomas_Software_Engineering.md) |
| Systems Integration | API integrations and implementation | [PDF](deck/Victor_Thomas_Systems_Integration.pdf) | [Markdown](deck/Victor_Thomas_Systems_Integration.md) |
| Data Analytics | SQL, reporting and data internships | [PDF](deck/Victor_Thomas_Data_Analytics.pdf) | [Markdown](deck/Victor_Thomas_Data_Analytics.md) |
| IT Infrastructure Support | Help desk and infrastructure trainee roles | [PDF](deck/Victor_Thomas_IT_Infrastructure_Support.pdf) | [Markdown](deck/Victor_Thomas_IT_Infrastructure_Support.md) |
| Healthcare Application Support | Healthcare application support and integration traineeships | [PDF](deck/Victor_Thomas_Healthcare_Application_Support.pdf) | [Markdown](deck/Victor_Thomas_Healthcare_Application_Support.md) |
| Industrial IT Integration | Industrial IT and supervised integration internships | [PDF](deck/Victor_Thomas_Industrial_IT_Integration.pdf) | [Markdown](deck/Victor_Thomas_Industrial_IT_Integration.md) |
| Student Application Development | Student development and application support | [PDF](deck/Victor_Thomas_Student_Application_Development.pdf) | [Markdown](deck/Victor_Thomas_Student_Application_Development.md) |

## Using the deck

1. Check hard requirements first: degree completion, enrollment, graduation window, GPA, location, license, hours and work authorization. A resume cannot fix an unmet mandatory requirement.
2. Review the selected resume as a skeptical recruiter: what evidence supports each requirement, what is unclear, and what would prevent an interview?
3. Adjust the summary, project order and bullets to the posting. Use action, technical method and observable result. Add numbers only when documented; keep synthetic data labeled.
4. Check links, readable text and layout. Be ready to explain the code, debugging, tests and personal decisions behind each claim, including AI assistance.
5. Keep employer-specific application copies outside this public deck. Never publish receipts, correspondence, private academic records, references or credentials here.

The seven PDFs have matching Markdown companions and a reproducible PDF builder. Edit family summaries/order/coursework in `tools/deck.json` and project/work wording in `tools/build_deck.py`; regenerate both PDF and Markdown together. Python dependencies are listed in `tools/requirements.txt`. Poppler is required for page preview checks:

```sh
python tools/build_deck.py --pdftoppm /path/to/pdftoppm
```

Inspect every generated `.qa` page before using a changed PDF. New deck variants are PDF-first; their Markdown companions are editable, and they do not have Word counterparts. The existing [master DOCX](master/Victor_Thomas_Master_Software_Resume_2026.docx), [PDF](master/Victor_Thomas_Master_Software_Resume_2026.pdf) and [text](master/resume.md) remain available as an alternative editing base.

## Evidence boundaries

Education is Computer Science with a Data Science concentration, expected December 2027. Computer engineering coursework is not an engineering degree. Network Theory is electrical circuit theory, not evidence of TCP/IP administration. Richmond Community College employment is 2018-2020. Projects are project experience, not professional technical employment; synthetic reporting is labeled. No PLC/SCADA commissioning, clinical system certification, professional infrastructure administration or OT-security expertise is claimed. AI-assisted work must be represented honestly in interviews.

This deck follows evidence-based recruiter review, not proprietary ATS scoring or guaranteed hiring outcomes. Public facts and project links only. See [change history](CHANGELOG.md).
