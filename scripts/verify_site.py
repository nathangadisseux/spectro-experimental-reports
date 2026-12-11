"""Verify a generated site before deployment, using Python's standard library."""
import base64
import gzip
import hashlib
import json
from pathlib import Path
import re
import sys


def verify(root):
    root=Path(root).resolve()
    if not (root/'index.html').is_file():raise ValueError('Missing site index')
    reports=[]
    for number in range(1,7):
        path=root/f'Test_{number}'/'evolution_spectres.html'
        html=path.read_text()
        encoded=re.search(r'<script id="payload" type="application/octet-stream">(.*?)</script>',html,re.S)[1]
        payload=json.loads(gzip.decompress(base64.b64decode(encoded)))
        reference=payload.get('time_reference',{})
        if (reference.get('unit')!='s' or reference.get('convention')!='seconds_since_plasma_on'
                or reference.get('origin_clock_seconds')!=payload['events']['plasma']['on_time']):
            raise ValueError(f'Invalid plasma-relative time reference: {path}')
        manifest=json.loads((path.parent/'sharing-manifest.json').read_text())
        if hashlib.sha256(path.read_bytes()).hexdigest()!=manifest['source_html_sha256']:
            raise ValueError(f'HTML does not match manifest: {path.name}')
        frames=0
        for camera in payload.get('cameras',[]):
            for frame in camera.get('frames',[]):
                target=(path.parent/frame['src']).resolve()
                if not target.is_relative_to(path.parent/'camera_frames') or not target.is_file():
                    raise ValueError(f'Missing/invalid preview: {frame["src"]}')
                frames+=1
        if re.search(r'<(?:script|link)[^>]+(?:src|href)=[\'\"]https?://',html):
            raise ValueError('External JS/CSS dependency')
        reports.append(dict(test=f'Test_{number}',html_bytes=path.stat().st_size,frames=frames,
                            samples=sum(len(r['y']) for a in payload['series'].values() for r in a)))
    files=[p for p in root.rglob('*') if p.is_file()]
    size=sum(p.stat().st_size for p in files)
    if size>=1_000_000_000:raise ValueError('Site exceeds GitHub Pages 1 GB limit')
    if any(p.stat().st_size>=100_000_000 for p in files):raise ValueError('A site file exceeds 100 MB')
    result=dict(bytes=size,files=len(files),reports=reports)
    print(json.dumps(result,indent=2))
    return result


if __name__=='__main__':verify(sys.argv[1] if len(sys.argv)>1 else 'site')
