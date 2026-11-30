from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import html,re
root=Path(__file__).resolve().parent.parent
folder=root/'문서/네이버-코딩가이드/20261129_08개/20261129_올영세일-가격비교'; imgs=folder/'images'
fpath='C:/Windows/Fonts/NotoSansKR-VF.ttf'
def ft(n,b=False):
 f=ImageFont.truetype(fpath,n);f.set_variation_by_name('Bold' if b else 'Regular');return f
im=Image.new('RGB',(1400,800),'#f7f7f1');d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,1395,795),25,outline='#bacbb0',width=4)
d.text((65,42),'배송비를 더하면 얼마일까요?',font=ft(51,True),fill='#2b4430')
d.text((65,120),'같은 상품을 비교한 가상 예시',font=ft(34),fill='#607261')
for x,title,a,b,total in [(65,'온라인','상품 15,000원','배송비 3,000원','18,000원'),(725,'매장','상품 17,000원','배송비 없음','17,000원')]:
 d.rounded_rectangle((x,205,x+610,630),22,fill='white',outline='#cbd9c1',width=3)
 d.text((x+35,225),title,font=ft(44,True),fill='#456c3f')
 d.text((x+35,315),a,font=ft(39),fill='#405644');d.text((x+35,385),b,font=ft(39),fill='#405644')
 d.line((x+35,465,x+570,465),fill='#d5e0d0',width=3);d.text((x+35,500),'합계 '+total,font=ft(44,True),fill='#2f6338')
d.text((65,680),'교통비·시간·쿠폰은 별도로 고려해요',font=ft(35),fill='#405644')
im.save(imgs/'04-배송비-비교.png')
(imgs/'04-함께-보면-좋은-글.png').rename(imgs/'05-함께-보면-좋은-글.png')
p=folder/'index.html';s=p.read_text(encoding='utf-8').replace('04-함께-보면-좋은-글.png','05-함께-보면-좋은-글.png')
s=s.replace('03 쿠폰 총지출 1080×1000 / 04 배너 1600×200','03 쿠폰 총지출 1080×1000 / 04 온라인·매장 배송비 비교 1400×800 / 05 배너 1600×200')
needle='이 경우 매장 가격이 1,000원 낮아요.</p>'
s=s.replace(needle,needle+'\n<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 온라인·매장 배송비 비교 (04-배송비-비교.png) ]]</p>')
body=s.split('-->',1)[1];plain=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'\[\[ 이미지:.*?\]\]','',body))).replace('\xa0',' ');plain=re.sub(r'\s+',' ',plain).strip();n=len(re.sub(r'\s','',plain))
s=re.sub(r'글자 수: 본문 공백 제외 .*?\n',f'글자 수: 본문 공백 제외 {n:,}자 / 공백 포함 {len(plain):,}자\n',s,count=1)
p.write_text(s,encoding='utf-8');print(n,len(plain))
