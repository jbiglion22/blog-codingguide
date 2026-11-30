from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import re,html
root=Path(__file__).resolve().parent.parent
folder=root/'문서/네이버-코딩가이드/20261129_08개/20261129_겨울-대방어'
imgs=folder/'images'
(imgs/'04-함께-보면-좋은-글.png').rename(imgs/'05-함께-보면-좋은-글.png')
fpath='C:/Windows/Fonts/NotoSansKR-VF.ttf'
def f(size,b=False):
 x=ImageFont.truetype(fpath,size);x.set_variation_by_name('Bold' if b else 'Regular');return x
im=Image.new('RGB',(1400,760),'#f5f2eb');d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,1395,755),25,outline='#a4b5b2',width=4)
d.text((75,45),'방어와 부시리, 위턱 끝을 보세요',font=f(49,True),fill='#163e48')
for x,label in [(90,'방어'),(760,'부시리')]:
 d.text((x,155),label,font=f(49,True),fill='#345f6b')
 d.ellipse((x+40,250,x+470,480),fill='#98afb0')
 d.ellipse((x+108,310,x+128,330),fill='#173f49')
 d.text((x+80,535),'위턱 뒤끝',font=f(39),fill='#345f6b')
d.polygon([(340,320),(480,320),(480,390),(440,390),(440,365),(340,365)],fill='#d08e52')
d.rounded_rectangle((1010,320,1150,390),radius=35,fill='#d08e52')
d.text((200,625),'각진 모양',font=f(45,True),fill='#9c5e2b')
d.text((875,625),'둥근 모양',font=f(45,True),fill='#9c5e2b')
d.text((75,700),'이해를 돕는 단순화 그림 · 회로 썰면 구별하기 어려워요',font=f(32),fill='#345f6b')
im.save(imgs/'04-방어와-부시리.png')
p=folder/'index.html';s=p.read_text(encoding='utf-8')
s=s.replace('04-함께-보면-좋은-글.png','05-함께-보면-좋은-글.png')
s=s.replace('04 관련 글 배너 1600×200','04 방어·부시리 위턱 비교 1400×760 / 05 관련 글 배너 1600×200')
s=s.replace(' ; 뉴스 계기', ' ; 방어 제철 https://www.fsis.go.kr/front/api/totalView.do?cnts_id=34360&select_list_no=97&title= ; 방어·부시리 구별 https://www.fsis.go.kr/front/contents/cmsView.do?cate_id=0101&cnts_id=32195&select_list_no=39 ; 뉴스 계기')
s=s.replace('해양수산부도 겨울 방어를 인기 있는 생선으로 소개합니다.','해양수산부도 겨울 방어를 인기 있는 생선으로 소개합니다. 수산물안전정보서비스는 특히 <strong>12월부터 1월까지</strong>를 맛이 좋은 시기로 소개해요.')
needle='<p>&nbsp;</p><p style="font-size:16px;">부위 이름이나 한 접시에 담기는 구성은 가게마다 다릅니다.'
s=s.replace(needle,'<p style="font-size:16px;margin:0;">• <strong>꼬리 쪽 살:</strong> 꼬리 가까이에서 나오는 살입니다.</p>\n<p style="font-size:16px;margin:0;">• <strong>가마살:</strong> 머리 뒤, 가슴지느러미 주변에 있는 살입니다.</p>\n<p>&nbsp;</p><p style="font-size:16px;">부위 이름이나 한 접시에 담기는 구성은 가게마다 다릅니다.')
marker='<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">포장할 때와 먹을 때</h2>'
insert='''<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">방어와 부시리는 어떻게 구별할까요?</h2>
<p style="font-size:16px;">수산시장에서는 방어와 닮은 <strong>부시리</strong>도 볼 수 있습니다. 둘은 비슷해 보이지만 다른 물고기예요.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 방어와 부시리 위턱 비교 (04-방어와-부시리.png) ]]</p>
<p style="font-size:16px;">식품의약품안전처는 생선의 위턱 뒤끝을 구별점으로 안내합니다. 방어는 각이 지고, 부시리는 둥근 모양이에요. 생선의 몸 모양도 다르지만 비슷한 점이 많아 한 가지 특징만으로 판단하기는 쉽지 않습니다.</p>
<p style="font-size:16px;">이미 회로 썰린 상태라면 이런 특징을 볼 수 없으니, 눈으로 확실히 구별하려 하기보다 판매처에 어종을 확인해 보세요.</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">주문하기 전에 물어보세요</h2>
<p style="font-size:16px;">같은 ‘대방어 한 접시’라도 가게마다 크기와 구성이 다를 수 있습니다. 주문할 때는 아래 내용을 확인해 보세요.</p>
<p style="font-size:16px;margin:0;">• 방어 한 마리의 무게는 어느 정도인지</p>
<p style="font-size:16px;margin:0;">• 한 접시가 몇 인분이고 어떤 부위가 나오는지</p>
<p style="font-size:16px;margin:0;">• 포장 후 보관과 섭취는 어떻게 해야 하는지</p>
<p>&nbsp;</p><p style="font-size:16px;">가게마다 손질과 판매 방식이 다르므로 원하는 부위가 있다면 미리 문의하면 좋겠습니다.</p>
'''
s=s.replace(marker,insert+marker)
body=s.split('-->',1)[1];plain=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'\[\[ 이미지:.*?\]\]','',body))).replace('\xa0',' ');plain=re.sub(r'\s+',' ',plain).strip();n=len(re.sub(r'\s','',plain))
s=re.sub(r'글자 수: 본문 공백 제외 .*?\n',f'글자 수: 본문 공백 제외 {n:,}자 / 공백 포함 {len(plain):,}자\n',s,count=1)
p.write_text(s,encoding='utf-8');print(n,len(plain))
