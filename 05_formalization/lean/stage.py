"""Extract only the pinned Galvin dependency closure from a local Git clone."""
from pathlib import Path
import json, subprocess, sys

root = Path(__file__).resolve().parent
lock = json.loads((root/'galvin.json').read_text(encoding='utf8'))
clone = Path(sys.argv[1]).resolve()
def git(*args):
    return subprocess.check_output(['git', '-C', clone, *args])

for name, blob in lock['blobs'].items():
    if git('rev-parse', lock['revision']+':'+name).decode().strip() != blob:
        raise ValueError(name)
    path = root/'vendor'/name
    path.parent.mkdir(parents=True, exist_ok=True)
    data = git('cat-file', 'blob', blob)
    if path.exists():
        if path.read_bytes() != data:
            raise ValueError('Different file already exists: '+name)
    else:
        path.write_bytes(data)
print('PASS pinned Galvin sources and license')
