"""Local resume text audit. No network calls."""
import re,sys,json,subprocess,zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

def extract(path):
    if path.suffix.lower()=='.pdf':
        return subprocess.check_output(['pdftotext',str(path.resolve()),'-']).decode()
    if path.suffix.lower()=='.docx':
        with zipfile.ZipFile(path) as z:
            root=ET.fromstring(z.read('word/document.xml'))
        return '\n'.join(''.join(t.text or '' for t in p.findall('.//{*}t')) for p in root.findall('.//{*}p'))
    return path.read_text(encoding='utf8')

def audit(body,job):
    def terms(s):
        return set(re.findall(r'[a-z0-9]+',s.lower()))-set('a an and in with the for of to on or is required'.split())
    known=terms(body)
    return {'characters':len(body),'check_extraction':len(body.strip())<200 or '�' in body,
            'requirements':[{'line':s,'shared':sorted(terms(s)&known),'review':sorted(terms(s)-known)}
                            for s in job.splitlines() if s.strip()]}

if __name__=='__main__':
    if len(sys.argv)!=3:
        sys.exit('Usage: python intelligence.py resume.pdf requirements.txt')
    print(json.dumps(audit(extract(Path(sys.argv[1])),Path(sys.argv[2]).read_text()),indent=2))
