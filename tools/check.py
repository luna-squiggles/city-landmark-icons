"""Needs Google Chrome on a Mac for the sheet. Checks every icon, and draws a contact sheet: python3 tools/check.py [sheet.png] [id ...]"""
import json,os,re,subprocess,sys,tempfile
import xml.etree.ElementTree as ET
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cities=json.load(open(root+'/cities.json')); only=sys.argv[2:]
if only: cities=[c for c in cities if c['id'] in only]
bad=0; cells=''
for c in cities:
    p=f"{root}/{c['icon']}"
    if not os.path.exists(p): print('missing',c['id']); bad+=1; continue
    s=open(p).read(); why=[]
    try: r=ET.fromstring(s)
    except Exception as e: print(c['id'],e); bad+=1; continue
    if r.get('viewBox')!='0 0 64 64': why.append('viewBox')
    for k,v in dict(fill='none',stroke='currentColor').items():
        if r.get(k)!=v: why.append(k)
    if r.get('stroke-width')!='2.5' or r.get('stroke-linecap')!='round' or r.get('stroke-linejoin')!='round': why.append('stroke')
    tags={e.tag.split('}')[1] for e in r.iter()}-{'svg','title','path','circle','line','polyline','polygon','rect','ellipse','g'}
    if tags: why.append(f'tags {tags}')
    if any(k in s for k in ('style=','class=','transform=','<text','#')): why.append('style, class, transform, text or hex colour')
    if len(s)>2500: why.append(f'{len(s)} bytes')
    if why: print(c['id'],', '.join(why)); bad+=1
    big=re.sub('<svg ','<svg width="112" height="112" ',s,1); small=re.sub('<svg ','<svg width="28" height="28" ',s,1)
    cells+=f'<div><b>{big}</b>{small}<p>{c["name"]}</p></div>'
print(len(cities),'checked,',bad,'problems')
if len(sys.argv)>1:
    out=os.path.abspath(sys.argv[1]); d=tempfile.mkdtemp(); cols=6; rows=-(-len(cities)//cols)
    open(d+'/i.html','w').write('<meta charset=utf8><style>body{margin:20px;background:#fff;color:#cc0018;font:15px Helvetica;display:grid;grid-template-columns:repeat(6,180px);gap:12px}div{height:176px;text-align:center}p{color:#111;margin:6px}b svg{vertical-align:middle}</style>'+cells)
    subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--user-data-dir='+d+'/c',f'--window-size=1200,{rows*188+40}','--force-device-scale-factor=2','--screenshot='+out,'file://'+d+'/i.html'],capture_output=True,timeout=60)
sys.exit(bad>0)
