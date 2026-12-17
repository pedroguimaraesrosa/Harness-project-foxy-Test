from pathlib import Path
import json, hashlib, sys
root = Path(__file__).resolve().parent
expected = json.loads((root / 'MANIFESTO.json').read_text(encoding='utf8'))
paths = list(root.rglob('*'))
if any(p.is_symlink() for p in paths):
    sys.exit('Link inesperado')
actual = {}
for p in paths:
    if not p.is_file() or p == root / 'MANIFESTO.json':
        continue
    data = p.read_bytes()
    actual[p.relative_to(root).as_posix()] = dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
if actual != expected:
    sys.exit('Conteúdo divergente')
if actual['manual/Manual_Mestre_D02_v0.1.0.md']['sha256'] != '9844dae59cf5f0bacf275392120c1c0aa47995e683c8a767e390078e87ef0ccd':
    sys.exit('Manual divergente')
print('Integridade OK')
