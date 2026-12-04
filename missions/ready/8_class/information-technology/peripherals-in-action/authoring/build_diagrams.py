from pathlib import Path
from html import escape
OUT=Path(__file__).resolve().parent.parent/'assets';OUT.mkdir(exist_ok=True)
def text(x,y,lines,size=24,color='#20354c',anchor='middle'):
 return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Arial,Segoe UI,sans-serif" font-size="{size}" fill="{color}">'+''.join(f'<tspan x="{x}" dy="{0 if i==0 else size*1.35}">{escape(s)}</tspan>' for i,s in enumerate(lines))+'</text>'
def box(x,y,w,h,lines,fill='#fff',size=24):
 return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="17" fill="{fill}" stroke="#a8c4d5" stroke-width="2"/>'+text(x+w/2,y+h/2-(len(lines)-1)*size*.65+8,lines,size)
def arrow(x,y,xx,yy,both=False):
 return f'<path d="M{x} {y}L{xx} {yy}" fill="none" stroke="#237e91" stroke-width="4" marker-end="url(#a)"'+(' marker-start="url(#a)"' if both else '')+'/>'
def save(name,b):
 head='<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="650" viewBox="0 0 1100 650"><rect width="1100" height="650" rx="20" fill="#f2f8fb"/><defs><marker id="a" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#237e91"/></marker></defs>'
 (OUT/(name+'.svg')).write_text(head+b+'</svg>','utf-8')
b=text(550,55,['НАКЪДЕ СЕ ДВИЖИ ИНФОРМАЦИЯТА?'],30)
b+=box(420,245,260,110,['Компютър','Обработва данните'],'#dceefa')
b+=box(40,245,280,110,['Въвеждане','Писалка, микрофон'],'#e1f4e9')
b+=box(780,245,280,110,['Извеждане','Екран, принтер'],'#fff0d0')
b+=arrow(340,300,400,300)+arrow(700,300,760,300)
b+=box(130,475,350,100,['Съхранение','Четене и запис на файлове'],'#e8e5f6',23)
b+=box(620,475,350,100,['Обмен','Други устройства в мрежа'],'#e0f3f3',23)
b+=arrow(455,375,350,455,True)+arrow(645,375,750,455,True)
b+=text(550,130,['Едно изделие може да изпълнява повече от една роля.'],24)
b+=text(550,620,['Стрелките показват данни, а не физическо местене на устройствата.'],22)
save('roles',b)
b=text(550,52,['КАК ДВИЖЕНИЕТО СТАВА ЛИНИЯ НА ЕКРАНА?'],28)
for x,y,lines,col in [(50,120,['Писалката се движи'],'#fff0d0'),(420,120,['Таблетът подава','данни'],'#fff0d0'),(790,120,['Контролерът управлява','обмена'],'#fff0d0'),(790,330,['Драйверът осигурява','работата с Windows'],'#e1f4e9'),(420,330,['Приложението','създава рисунка'],'#e1f4e9'),(50,330,['Екранът показва','резултата'],'#fff0d0')]:
 b+=box(x,y,260,110,lines,col,22)
b+=arrow(335,175,395,175)+arrow(705,175,765,175)+arrow(920,250,920,310)+arrow(765,385,705,385)+arrow(395,385,335,385)
b+=box(90,510,420,75,['Жълто: хардуер'],'#fff0d0')+box(590,510,420,75,['Зелено: софтуер'],'#e1f4e9')
b+=text(550,625,['Опростена схема на основните роли в този пример.'],22)
save('driver-path',b)
b=text(550,52,['РАЗПОЗНАТО УСТРОЙСТВО — ПОСЛЕ ПРОВЕРКА'],28)
b+=box(40,105,300,90,['Разпознаване'],'#e2eefb')+box(400,105,300,90,['Подходящ драйвер'],'#e1f4e9')+box(760,105,300,90,['Проверка на задачата'],'#fff0d0',22)
b+=arrow(355,150,385,150)+arrow(715,150,745,150)
b+=box(70,260,960,90,['Device Manager → Мишки → Учебна мишка → Properties'],'#ffffff',24)
b+=box(70,380,460,100,['Driver','Информация за драйвера'],'#e1f4e9',23)
b+=box(570,380,460,100,['Driver Details','Файлове на драйвера'],'#e1f4e9',23)
b+=text(550,555,['Статусът е полезна информация.','За мишката проверяваме и дали показалецът се движи.'],25)
b+=text(550,625,['Опростен учебен изглед; не е отчет от твоя компютър.'],21)
save('recognized',b)
b=text(550,52,['КАБЕЛЪТ И ИЗБРАНИЯТ ВХОД ТРЯБВА ДА СЪВПАДАТ'],27)
b+=box(50,190,300,150,['Компютър','Изпраща картина'],'#e1f4e9')
b+='<rect x="620" y="100" width="410" height="290" rx="18" fill="#25435a"/><rect x="640" y="120" width="370" height="245" rx="6" fill="#e2eefb"/>'
b+=text(825,220,['Дисплей','„Няма сигнал“'],30)
b+='<path d="M825 395V440M730 440H920" stroke="#25435a" stroke-width="14"/>'
b+=arrow(375,270,580,270)+text(480,240,['Кабел'],22)
b+=box(570,455,230,75,['HDMI 1'],'#ffe4dd')+box(820,455,230,75,['HDMI 2'],'#e1f4e9')
b+=text(330,410,['Кабелът е в HDMI 2.'],24)
b+=text(550,580,['Преди: избран HDMI 1 → няма картина.','След: избран HDMI 2 → картината се появява.'],25)
save('display',b)
b=text(550,52,['КОЙ ПРИНТЕР Е ИЗБРАН?'],30)
b+=box(60,125,430,115,['В приложението: Принтер А','Библиотека'],'#ffe5dd',24)
b+=box(610,125,430,115,['До нас: Принтер Б','Кабинет'],'#e1f4e9',24)
b+=box(60,310,430,110,['Старата заявка е към А.','Проверяваме я отделно.'],'#ffffff',23)
b+=box(610,310,430,110,['Избираме Б за нов печат.','Проверяваме пробната страница.'],'#ffffff',23)
b+=arrow(275,260,275,290)+arrow(825,260,825,290)
b+=box(200,510,700,85,['Наблюдение → подходяща проверка → резултат'],'#e2eefb',25)
save('diagnosis',b)
print('Built 5 new diagrams')
