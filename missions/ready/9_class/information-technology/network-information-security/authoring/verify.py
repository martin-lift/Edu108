"""Validate the authored mission, feedback, chain, illustrations and real reader."""
import argparse,json,os,re,sys
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from uuid import UUID
sys.stdout.reconfigure(encoding='utf-8')

parser=argparse.ArgumentParser()
parser.add_argument('--workspace',type=Path,required=True)
parser.add_argument('--render',action='store_true')
parser.add_argument('--local-images',action='store_true')
args=parser.parse_args()
workspace=args.workspace.resolve()
sys.path[:0]=[str(workspace/'work/new-systems/qt-runtime'),str(workspace/'work/security9-student'),str(workspace/'work/security9-teacher')]
from student108.mission import validate_mission
from teacher108.mission import validate_mission as teacher_validate
from student108.model import Attempt
from build import DATA,MISSION_ID
folder=Path(__file__).resolve().parent.parent
m=json.loads((folder/'network-information-security.mission.json').read_text(encoding='utf-8'))
assert validate_mission(m)==m and teacher_validate(m)==m
assert UUID(MISSION_ID).version==4
steps=m['mission_content']['steps']
assert len(steps)==30
assert [s['id'] for s in steps if s['step_content']['type']=='information']==['intro']+[r[0] for r in DATA]+['summary']
assert not any(s['step_rules'].get('ai_feedback') or s['step_rules'].get('allow_ai_hint') for s in steps)
assert not any(s['step_content']['type']=='file' for s in steps)
class Body(HTMLParser):
    def __init__(self):super().__init__();self.stack=[];self.images=[]
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag not in {'meta','img','br','hr','link'}:self.stack.append(tag)
        if tag=='img':assert attrs.get('alt');self.images.append(attrs['src'])
    def handle_endtag(self,tag):assert self.stack.pop()==tag
count=0
for i,s in enumerate(steps):
    c=s['step_content'];p=Body();p.feed(c['instruction']);assert not p.stack
    assert not re.search(r'<h[12]\b',c['instruction'])
    if c['type']=='information':
        assert len(p.images)==1 and p.images[0].startswith('https://raw.githubusercontent.com/')
        ET.parse(folder/'images'/Path(p.images[0]).name)
    elif c['type']=='multiple_choice':
        assert steps[i-1]['step_content']['type']=='information'
        assert len(c['options'])==6 and len(c['correct_option_ids'])==2
        good=c['correct_option_ids'];bad=next(o['id'] for o in c['options'] if o['id'] not in good)
        for answer,wanted in [(good,True),(good[:-1],False),(good+[bad],False)]:
            a=Attempt(m,{'id':'qa'});a.current=i;a.submit(s['id'],answer);a.check_feedback()
            f=a.feedback_for(s['id']);assert f['correct']==wanted and f['explanation']==c['feedback'];count+=1
    elif c['type']=='open_answer':
        assert c['reference_answer'] and s['step_rules']['automatic_feedback'] and s['step_rules']['ai_feedback'] is False
        a=Attempt(m,{'id':'qa'});a.current=i;a.submit(s['id'],'Ще запазя карантината, ще оставя защитата включена и ще потърся учителя.');a.check_feedback()
        assert a.feedback_for(s['id'])['reference_answer']==c['reference_answer']
assert steps[-1]['step_content']['instruction'].count('<li>')==5
previous=folder.parent
chain=[json.loads((previous/name/file).read_text(encoding='utf-8')) for name,file in [
 ('communication-devices-and-media','communication-devices-and-media.mission.json'),('small-network','small-network.mission.json')]]+[m]
assert len({x['mission_id'] for x in chain})==3
for a,b in zip(chain,chain[1:]):assert a['next_mission_id']==b['mission_id']
assert chain[-1].get('next_mission_id') is None
assert all(x['mission_content']['subject']=='Информационни технологии' for x in chain)
for linked in chain:
    assert validate_mission(linked)==linked and teacher_validate(linked)==linked
print(f'PASS: both models; 30 steps; 16 illustrations; {count} choice checks; prepared open-answer feedback; no AI; chain 6 → 7 → 9.',flush=True)
if not args.render:sys.exit()
if args.local_images:
    from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
    from functools import partial
    from threading import Thread
    class Quiet(SimpleHTTPRequestHandler):
        def log_message(self,*args):pass
    server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(folder)))
    Thread(target=server.serve_forever,daemon=True).start()
    for s in steps:
        c=s['step_content']
        c['instruction']=re.sub(r'src="https://raw.githubusercontent.com/[^\"]+/images/([^\"]+)"',lambda match:f'src="http://127.0.0.1:{server.server_port}/images/{match.group(1)}"',c['instruction'])
os.environ['QT_QPA_PLATFORM']='offscreen'
os.environ['QTWEBENGINE_CHROMIUM_FLAGS']='--disable-gpu --no-sandbox'
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
from PySide6.QtWebEngineWidgets import QWebEngineView
from student108.preview import PreviewWindow
out=workspace/'work/security9-qa';out.mkdir(exist_ok=True)
app=QApplication([]);w=PreviewWindow(out/'session');w.resize(1180,1000);w.show();w.accept_mission(m)
state={'i':0,'poll':0};results=[]
def advance():
    if state['i']==len(steps):app.quit();return
    state['poll']=0;w.render(state['i']);QTimer.singleShot(800,inspect)
def inspect():
    w.findChildren(QWebEngineView)[0].page().runJavaScript("JSON.stringify({text:document.body.innerText,frames:Array.from(document.querySelectorAll('iframe.lesson-html')).map(f=>({width:f.contentDocument.body.scrollWidth,viewport:f.contentDocument.documentElement.clientWidth,images:Array.from(f.contentDocument.images).map(i=>({width:i.naturalWidth,complete:i.complete}))}))})",got)
def got(raw):
    r=json.loads(raw or '{}');images=[im for f in r.get('frames',[]) for im in f['images']]
    if (not r.get('text') or any(not im['complete'] or not im['width'] for im in images)) and state['poll']<12:
        state['poll']+=1;QTimer.singleShot(500,inspect);return
    i=state['i'];results.append({'id':steps[i]['id'],**r})
    if steps[i]['id'] in {'account','guest','firewall','scan-answer','summary'}:w.grab().save(str(out/(steps[i]['id']+'.png')))
    print('Rendered',steps[i]['id'],[(im['width'],im['complete']) for im in images],flush=True)
    state['i']+=1;QTimer.singleShot(0,advance)
QTimer.singleShot(600,advance);QTimer.singleShot(180000,app.quit);app.exec()
(out/'render.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
assert len(results)==len(steps)
assert all(r.get('frames') and len(r['frames'][0]['images'])==1 for r,s in zip(results,steps) if s['step_content']['type']=='information')
assert all(im['width']>0 for r in results for f in r['frames'] for im in f['images'])
assert all(f['width']<=f['viewport']+2 for r in results for f in r['frames'])
print('PASS: all steps rendered in current Student108; one loaded illustration per information step; no horizontal clipping.',flush=True)
