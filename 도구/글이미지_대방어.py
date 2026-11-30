from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parent.parent
out=root/'문서/네이버-코딩가이드/20261129_08개/20261129_겨울-대방어/images'
out.mkdir(parents=True,exist_ok=True)
font='C:/Windows/Fonts/NotoSansKR-VF.ttf'
def f(n,b=False):
 x=ImageFont.truetype(font,n); x.set_variation_by_name('Bold' if b else 'Regular'); return x
im=Image.new('RGB',(1400,720),'#f5f2eb'); d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,1395,715),25,outline='#a4b5b2',width=4)
d.text((75,55),'방어와 대방어, 무엇이 다를까요?',font=f(52,True),fill='#163e48')
d.ellipse((130,225,640,450),fill='#849fa2');d.polygon([(150,335),(45,250),(45,420)],fill='#849fa2')
d.ellipse((760,180,1325,470),fill='#345f6b');d.polygon([(785,325),(680,215),(680,435)],fill='#345f6b')
d.ellipse((580,290,600,310),fill='white');d.ellipse((1255,270,1279,294),fill='white')
d.text((250,490),'방어',font=f(50,True),fill='#345f6b');d.text((930,490),'큰 방어 = 대방어',font=f(50,True),fill='#345f6b')
d.text((75,612),'같은 어종 · 크기 구분은 자료와 판매처마다 다를 수 있어요',font=f(36),fill='#31555a')
im.save(out/'02-방어와-대방어.png')
im=Image.new('RGB',(1080,850),'#f5f2eb');d=ImageDraw.Draw(im);d.rounded_rectangle((4,4,1075,845),25,outline='#a4b5b2',width=4)
d.text((65,25),'한 마리에서도 다른 맛',font=f(50,True),fill='#163e48')
d.ellipse((170,220,900,540),fill='#88a8aa');d.polygon([(190,380),(70,270),(70,490)],fill='#88a8aa');d.ellipse((835,310,855,330),fill='white')
d.arc((290,240,800,510),180,350,fill='#e4b876',width=10)
d.line((740,240,740,200),fill='#274f58',width=4);d.text((700,135),'등 쪽',font=f(42,True),fill='#274f58')
d.line((475,520,475,610),fill='#ab713b',width=4);d.text((370,620),'배 쪽',font=f(42,True),fill='#a06a31')
d.text((70,750),'부위 명칭과 구성은 가게마다 다를 수 있습니다',font=f(34),fill='#31555a')
im.save(out/'03-방어-부위.png')
im=Image.new('RGB',(1600,200),'#f5f2eb');d=ImageDraw.Draw(im);d.rounded_rectangle((4,4,1595,177),25,outline='#345f6b',width=4)
d.text((65,20),'READ NEXT',font=f(27,True),fill='#527e83');d.text((65,58),'함께 보면 좋은 글',font=f(47,True),fill='#163e48');d.text((1000,80),'겨울 이야기, 이어서 읽어요 ↓',font=f(30),fill='#345f6b');d.polygon([(100,176),(135,199),(170,176)],fill='#345f6b');im.save(out/'04-함께-보면-좋은-글.png')
