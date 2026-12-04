"""Illustrated reference for ten familiar physical ports."""
import json,html
from build import ROOT,info

def add_ports_gallery():
 images=json.loads((ROOT/'authoring/port-images.json').read_text('utf-8'))
 descriptions={
 'usb-a': '<strong>USB-A</strong><br>Правоъгълният USB порт. Често включваме в него мишка, клавиатура или флашпамет. Накрайникът влиза в определена посока; не го натискаме насила.',
 'usb-c': '<strong>USB-C</strong><br>Малък порт със заоблени краища. Среща се на лаптопи, телефони и таблети. Накрайникът може да се обърне на 180°. Използва се за данни и захранване; връзка с монитор е възможна само ако устройствата и кабелът я поддържат.',
 'usb-b': '<strong>USB-B</strong><br>Почти квадратен порт с два скосени горни ъгъла. Често е от страната на принтер или скенер. Кабелът го свързва с компютъра за обмен на данни.',
 'micro-usb': '<strong>Micro-USB (Micro-B)</strong><br>Малък и плосък порт, срещан при по-стари телефони, електронни четци и други малки устройства. Използва се за зареждане и, при подходящ кабел, данни. Формата му е различна от USB-C и не влиза в двете посоки.',
 'hdmi': '<strong>HDMI</strong><br>За цифрова картина и звук към монитор, телевизор или проектор. Формата е широка, с два скосени долни ъгъла. Например с HDMI кабел показваме презентация на голям екран.',
 'displayport': '<strong>DisplayPort (DP)</strong><br>За цифрова картина и звук към съвместим монитор. При обичайния пълноразмерен порт единият ъгъл е скосен. Някои кабели имат заключване с бутон — то се освобождава преди изваждане.',
 'vga': '<strong>VGA</strong><br>По-стар порт за изображение, все още срещан на училищни проектори и компютри. Има три реда с общо 15 отвора и места за винтчета отстрани. Пренася картина, а за звука е нужна отделна връзка.',
 'ethernet': '<strong>LAN / Ethernet, често наричан RJ-45</strong><br>За кабелна мрежова връзка — например от компютър към рутер или суич. Гнездото е с осем контакта и място за щипката на накрайника. Това не е USB порт.',
 'audio': '<strong>Аудио гнездо 3,5 mm („жак“)</strong><br>Кръгъл отвор за слушалки, говорители или микрофон според означението. Някои компютри имат общо гнездо за слушалки с микрофон, други — отделни. Гледаме символа до него, а не само формата.',
 'ps2': '<strong>PS/2</strong><br>По-стар кръгъл порт за клавиатура или мишка. На снимката лилавото гнездо е за клавиатура, зеленото — за мишка. Срещат се и комбинирани портове. Не го бъркаме с кръглото аудио гнездо.',
 }
 rows=[]
 for key,explanation in descriptions.items():
  im=images[key];credit=''
  if im['license'].lower() not in ('public domain','cc0'):
   credit='<div class="credit">'+html.escape(im.get('attribution',im['author']))+' · <a href="'+html.escape(im['source'],quote=True)+'">източник</a> · <a href="'+html.escape(im['license_url'],quote=True)+'">'+html.escape(im['license'])+'</a></div>'
  rows.append('<tr><td class="port-picture"><img loading="eager" src="'+html.escape(im['url'],quote=True)+'" alt="'+html.escape(im['caption'],quote=True)+'">'+credit+'</td><td>'+explanation+'</td></tr>')
 body='''<style>.port-table{table-layout:fixed}.port-table th:first-child{width:34%}.port-picture{background:#f5f9fc;vertical-align:middle}.port-picture img{display:block;width:100%;height:auto;max-height:160px;object-fit:contain;margin:auto}.credit{font-size:11px;line-height:1.4;margin-top:8px;overflow-wrap:anywhere}.port-table td{vertical-align:middle}@media(max-width:550px){.port-table th:first-child{width:38%}.credit{font-size:10px}}</style>
 <p>Портът е мястото, в което включваме накрайника на кабела. В този смисъл можем да кажем и <strong>гнездо</strong> или <strong>букса за свързване</strong>. <strong>Конектор</strong> е по-обща дума за съединител: може да означава както гнездото, така и накрайника.</p>
 <p>Разгледай десет често срещани порта. Част от тях са характерни за по-стари устройства, които още използваме. Картинките показват гнездата или ясни схеми на формата им; размерите им тук не са в общ мащаб.</p>
 <table class="port-table"><thead><tr><th scope="col">Картинка на порта</th><th scope="col">Как го разпознаваме и за какво служи?</th></tr></thead><tbody>'''+''.join(rows)+'''</tbody></table>
 <div class="example"><strong>Пример:</strong> кабелът на слушалките влиза в означеното аудио гнездо, а кабелът за мрежата — в LAN. Еднакво близко разположение върху корпуса не означава еднакво предназначение. USB се използва за много устройства.</div>
 <p>Освен показаните портове при по-стари компютри можеш да срещнеш и <strong>LPT — за принтер</strong>. Формата, надписът и предназначението ни помагат да изберем правилната връзка.</p>'''
 info('ports-gallery','Разпознай портовете по форма и предназначение',body)
