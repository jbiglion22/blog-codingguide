from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
root=Path(__file__).resolve().parent.parent
p=root/'문서/네이버-코딩가이드/20261129_08개/20261129_올영세일-가격비교/images/02-단위가격-비교.png'
im=Image.new('RGB',(1500,1100),'#f7f7f1');d=ImageDraw.Draw(im)
def ft(n,b=False):
 f=ImageFont.truetype('C:/Windows/Fonts/NotoSansKR-VF.ttf',n);f.set_variation_by_name('Bold' if b else 'Regular');return f
d.rounded_rectangle((5,5,1494,1094),30,outline='#afc3aa',width=4)
d.text((75,45),'1+1과 대용량, 같은 양으로 비교해요',font=ft(52,True),fill='#263f2c')
d.text((75,122),'동일 제품을 비교한 가상 예시',font=ft(35),fill='#617462')
d.line((750,210,750,900),fill='#d2dfcb',width=3)
def bottle(x,y,w,h,label):
 d.rounded_rectangle((x+w*.28,y,x+w*.72,y+32),6,fill='#9bb88b')
 d.rounded_rectangle((x,y+25,x+w,y+h),22,fill='#e1ebd9',outline='#75946c',width=4)
 d.text((x+15,y+h*.56),label,font=ft(35,True),fill='#35593b')
d.text((110,205),'1+1',font=ft(48,True),fill='#456c3f')
bottle(150,310,165,280,'100mL');bottle(365,310,165,280,'100mL')
d.text((110,665),'총 200mL · 18,000원',font=ft(41),fill='#405644')
d.text((110,760),'100mL당 9,000원',font=ft(48,True),fill='#2f6338')
d.text((820,205),'대용량',font=ft(48,True),fill='#456c3f')
bottle(1015,270,220,320,'300mL')
d.text((820,665),'총 300mL · 24,000원',font=ft(41),fill='#405644')
d.text((820,760),'100mL당 8,000원',font=ft(48,True),fill='#2f6338')
d.rounded_rectangle((80,925,1420,1035),22,fill='#e5eedc')
d.text((115,948),'이 예시에서는 대용량이 100mL당 1,000원 저렴',font=ft(40,True),fill='#355c38')
im.save(p)
index=p.parent.parent/'index.html';s=index.read_text(encoding='utf-8').replace('02 단위가격 비교 1400×940','02 단위가격 비교 1500×1100');index.write_text(s,encoding='utf-8')
