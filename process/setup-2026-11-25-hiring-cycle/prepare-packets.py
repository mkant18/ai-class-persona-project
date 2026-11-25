"""Freeze five authorized questions and an explicitly summarized evidence packet."""
import json
from pathlib import Path

HERE = Path(__file__).parent
text = (HERE / 'questions.md').read_text(encoding='utf-8')
common = text.split('## Shared assignment\n\n', 1)[1].split('\n## Q1', 1)[0]
sources = [
    {'id': 'S1', 'title': 'NALP (2026-01-26), Law Student Recruiting Moves Earlier as Employer-Sponsored Hiring Expands',
     'locator': 'https://www.nalp.org/uploads/PressReleases/NALP2026PerspectivesLawStudentRec_1.26.26.pdf',
     'read_scope': 'Public press release, pages 1–3 read as extracted text on 2026-11-25; full paid report not accessed. Summary below is coordinator paraphrase, not verbatim source text.',
     'text': 'Coordinator summary: For the 2025 recruiting cycle serving 2026 2L summers, NALP reports 80% of offers came through employer-sponsored recruitment and 85% preceded July. It changed reporting categories in 2025, complicating comparisons with older OCI categories. Individual offices averaged eight 2L summer associates in 2025, versus nine in 2024. The return-offer rate from summer 2025 was 97%. Offers for summer 2026 were nearly unchanged in aggregate, up 0.4%, while the median per office was four. These describe different measures and cohorts. Office data are distinguished from some multi-office or firm-wide submissions. Locators: p1 reporting categories; p2 program outcomes and offer volumes; p3 timing. Limits: descriptive respondent data, not a census or an AI causal study; no firm-level AI exposure or future hiring estimate. Source existence and these reported figures checked by coordinator; human verification pending.'},
    {'id': 'S2', 'title': 'NALP (May 2026), U.S. Law Firm Lateral Hiring Shows Broad Growth in 2025',
     'locator': 'https://www.nalp.org/0526research',
     'read_scope': 'Public article introduction, sample description and Key Findings sections read on 2026-11-25; no underlying microdata. Coordinator paraphrase, not verbatim.',
     'text': 'Coordinator summary: NALP reports lateral hiring rose 16.4% from 2024 to 2025 in 305 responding offices/firms reporting both years, covering 3,535 lateral hires. Associate lateral hiring rose 17.1%. The sample was concentrated in larger firms: 34% of respondents were from firms of 251–1,000 lawyers and 56% from firms above 1,000. Regional and firm-size results varied. The share recruiting 3Ls rose from 14% to 22%; the publisher identifies rescinded federal offers as one possible contributor. Locators: introduction/sample paragraphs, Lateral Hiring and 3L Hiring. Limits: respondent composition and reporting unit matter; lateral hires are movements, not net job creation. These observations cannot establish AI substitution for entrants, a future shortage or its cause. Earlier entry cohorts supply later experienced hires. Human verification pending.'},
    {'id': 'S3', 'title': 'Thomson Reuters Institute (2026-11-03), Law Firm Financial Index Q3 2026: Expense pressure dampens law firms’ hottest summer',
     'locator': 'https://www.thomsonreuters.com/en/institute/reports/lffi-q3-2026-expense-pressure',
     'read_scope': 'Public article key takeaways, introductory expense/demand discussion and Figure 3 caption read on 2026-11-25; full dataset/report not independently audited. Coordinator paraphrase.',
     'text': 'Coordinator summary: The publisher reports weekday-adjusted demand growth of 3.2% in Q3 2026 alongside rising expenses. Its discussion gives combined counter-cyclical practice growth of 3.4%, compared with transactional growth of 2.8%. It describes demand weakening in September after stronger July and August. Figure 3 covers billable time on non-contingent matters, all timekeepers. Locators: Key takeaways, expense/demand paragraphs and Figure 3 caption. Limits: these are publisher-reported market observations; hours billed are not interchangeable with matter counts, quality, revenue or entry-level hiring. Practice mix and macroeconomic conditions are rival explanations for staffing changes. Thomson Reuters sells legal technology, a relevant commercial interest. No causal AI productivity or hiring effect is established. Human verification pending.'},
]
(HERE / 'sources.json').write_text(json.dumps(sources, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
for number in range(1, 6):
    section = text.split(f'## Q{number} — ', 1)[1].split('\n## ', 1)[0]
    title, body = section.split('\n\n', 1)
    packet = {'question': f'Q{number}: {title}\n\n{body}\n\nShared assignment:\n{common}', 'sources': sources}
    path = HERE / f'q{number}-packet.json'
    if path.exists():
        raise RuntimeError('Frozen packet already exists; do not overwrite')
    path.write_text(json.dumps(packet, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('Prepared five frozen packets with three dated, explicitly summarized sources.')
