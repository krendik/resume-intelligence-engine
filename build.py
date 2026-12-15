import json,re,collections,math
from pathlib import Path
profile=json.loads(Path('resume.json').read_text())
def tokens(s):
    return re.findall('[a-z0-9]+',s.lower())
def train(rows):
    counts=[collections.Counter(tokens(r['topics'])) for r in rows]
    vocab=set().union(*counts)
    return [{w:round(math.log((1+c[w])/(sum(c.values())+len(vocab))),5) for w in sorted(vocab)} for c in counts]
if __name__=='__main__':
    data=json.dumps([profile,train(profile['evidence'])],ensure_ascii=False).replace('<','\\u003c')
    Path('index.html').write_text(Path('template.html').read_text().replace('PROFILE_DATA',data).replace('ENGINE_CODE',Path('engine.js').read_text()).replace('APP_CODE',Path('app.js').read_text()))
