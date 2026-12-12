"""Stage an editable HyperFrames lesson. Run with Python 3.10+."""
from pathlib import Path
import argparse,hashlib,json,re,shutil,subprocess,zipfile
root=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('row',choices='a ka sa ta na ha ma ya ra wa all'.split())
p.add_argument('section',nargs='?',type=int)
p.add_argument('--render',action='store_true')
p.add_argument('--check',action='store_true')
p.add_argument('--audio',type=Path,default=root.parent/'audio')
p.add_argument('--gsap',type=Path,default=root/'node_modules/gsap/dist/gsap.min.js')
args=p.parse_args()
parts=json.loads((root/'sections.json').read_text(encoding='utf8'))
count=0
for info in parts:
    key=info['part']
    row,num=key.split('/')
    if args.row not in (row,'all') or (args.section is not None and int(num)!=args.section):continue
    folder=root/'lessons'/key
    audio=args.audio/(key+'.zip')
    if hashlib.sha256(audio.read_bytes()).hexdigest()!=info['audio_sha256']:raise ValueError(str(audio))
    index=(folder/'index.html').read_text(encoding='utf8')
    with zipfile.ZipFile(audio) as z:
        names=set(re.findall(r'<audio [^>]*?src="([^"]+)"',index))
        if names!=set(z.namelist()) or len(names)!=info['entries']*2:raise ValueError(key)
        for name in names:
            if not re.fullmatch(r'assets/voice/[^/\\:]+\.wav',name):raise ValueError(name)
            if not args.check:z.extract(name,folder)
    scenes=re.findall(r'data-composition-src="([^"]+)"',index)
    if len(scenes)!=info['entries'] or not all((folder/s).is_file() for s in scenes):raise ValueError(key)
    count+=len(scenes)
    if args.check:continue
    (folder/'assets/vendor').mkdir(exist_ok=True,parents=True)
    shutil.copyfile(args.gsap,folder/'assets/vendor/gsap.min.js')
    if args.render:
        out=root/'renders'/(key+'.mp4')
        out.parent.mkdir(exist_ok=True,parents=True)
        subprocess.run([shutil.which('npx.cmd') or 'npx','--yes','hyperframes@0.9.71','render','--quality','delivery','--fps','30','--no-browser-gpu','-o',str(out)],cwd=folder,check=True)
if not count:raise SystemExit('Unknown section')
print('Checked',count,'entries')
