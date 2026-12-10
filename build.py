from pathlib import Path
import json
p=Path(__file__).resolve().parent
# Escape script-closing sequences in JSON so imported text cannot terminate script tags.
def embedded(path):
    return json.dumps(json.loads(path.read_text(encoding='utf-8')),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
html=(p/'template.html').read_text(encoding='utf-8').replace('/*__DATA__*/',embedded(p/'brands.json')).replace('/*__ICONS__*/',embedded(p/'reference-icons.json'))
(p/'index.html').write_text(html,encoding='utf-8')
