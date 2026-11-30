from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import re, html
root=Path(__file__).resolve().parent.parent
folder=root/'문서/네이버-코딩가이드/20261129_08개/20261129_올영세일-가격비교'
images=folder/'images'; images.mkdir(parents=True,exist_ok=True)
fp='C:/Windows/Fonts/NotoSansKR-VF.ttf'
def font(n,b=False):
 x=ImageFont.truetype(fp,n);x.set_variation_by_name('Bold' if b else 'Regular');return x
im=Image.new('RGB',(1400,940),'#f7f7f1');d=ImageDraw.Draw(im)
d.rounded_rectangle((4,4,1395,935),28,outline='#bacbb0',width=4)
d.text((70,45),'1+1과 대용량, 무엇이 더 쌀까요?',font=font(51,True),fill='#2b4430')
d.text((70,125),'같은 제품을 비교한 가상 예시',font=font(34),fill='#607261')
for x,title,price,vol,unit in [(70,'1+1','18,000원','100mL × 2 = 200mL','100mL당 9,000원'),(735,'대용량','24,000원','300mL × 1 = 300mL','100mL당 8,000원')]:
 d.rounded_rectangle((x,210,x+595,740),22,fill='white',outline='#cbd9c1',width=3)
 d.text((x+35,240),title,font=font(47,True),fill='#456c3f');d.text((x+35,330),price,font=font(57,True),fill='#223d29')
 d.text((x+35,435),vol,font=font(37),fill='#405644');d.line((x+35,525,x+555,525),fill='#d5e0d0',width=3)
 d.text((x+35,570),unit,font=font(40,True),fill='#2f6338')
d.text((70,805),'총액 ÷ 총용량 × 100 = 100mL당 가격',font=font(40,True),fill='#304b35')
im.save(images/'02-단위가격-비교.png')
im=Image.new('RGB',(1080,1000),'#f7f7f1');d=ImageDraw.Draw(im);d.rounded_rectangle((4,4,1075,995),28,outline='#bacbb0',width=4)
d.text((65,45),'쿠폰을 쓰려고 더 담으면?',font=font(48,True),fill='#2b4430')
d.text((65,120),'구매 금액과 쿠폰 조건은 가상 예시입니다',font=font(31),fill='#607261')
for y,label,calc,result in [(235,'필요한 물건만','18,000원','18,000원'),(545,'2만 원 채우기','18,000원 + 3,000원 - 2,000원','19,000원')]:
 d.rounded_rectangle((65,y,1015,y+250),20,fill='white',outline='#d0ddc9',width=3);d.text((100,y+22),label,font=font(38,True),fill='#456c3f');d.text((100,y+88),calc,font=font(35),fill='#485c4a');d.text((100,y+150),'결제 '+result,font=font(47,True),fill='#263f2b')
d.text((65,855),'쿠폰을 써도 총지출은 1,000원 더 많아요',font=font(37,True),fill='#805a35')
im.save(images/'03-쿠폰-총지출.png')
im=Image.new('RGB',(1600,200),'#f4f7ee');d=ImageDraw.Draw(im);d.rounded_rectangle((4,4,1595,175),24,outline='#607f51',width=4);d.text((65,20),'READ NEXT',font=font(26,True),fill='#78966b');d.text((65,60),'함께 보면 좋은 글',font=font(46,True),fill='#304d32');d.text((980,78),'알아두면 좋은 생활 정보 ↓',font=font(31),fill='#456c3f');d.polygon([(105,175),(140,199),(175,175)],fill='#607f51');im.save(images/'04-함께-보면-좋은-글.png')
title='올영세일, 1+1과 대용량 중 뭐가 더 쌀까?'
tags='#올영세일 #올리브영세일 #올영세일기간 #올영세일2026 #올리브영 #올영할인 #올영쿠폰 #올영세일쿠폰 #올영세일기획세트 #올리브영어워즈 #올영어워즈 #올영세일추천 #1플러스1 #원플러스원 #대용량 #기획세트 #단위가격 #가격비교 #할인계산 #쿠폰사용 #쇼핑꿀팁 #화장품구매 #화장품사용기한 #화장품유통기한 #알뜰쇼핑 #생활정보 #뷰티쇼핑 #스킨케어 #올영쇼핑 #합리적소비'
body='''<p style="font-size:16px;">같은 스킨케어 제품을 사려는데 한쪽에는 ‘1+1’, 다른 쪽에는 ‘대용량 특가’가 붙어 있습니다. 둘 중 어느 쪽이 더 저렴할까요?</p>
<p style="font-size:16px;">이번 올영세일은 <strong>2026년 11월 29일부터 12월 5일까지</strong>입니다. 할인 문구에 눈이 가더라도, 결제하기 전에 용량과 쿠폰 조건을 한 번 비교해 보면 좋겠습니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 타이틀 (01-타이틀.png) ]]</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">1+1과 대용량, 같은 양으로 비교하기</h2>
<p style="font-size:16px;">가격표의 총액만 보면 용량이 다른 상품을 비교하기 어렵습니다. 이럴 때는 <strong>100mL당 가격</strong>으로 바꿔 보세요. 아래는 이해를 돕기 위한 가상 예시입니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 1+1과 대용량 단위가격 비교 (02-단위가격-비교.png) ]]</p>
<p style="font-size:16px;">100mL 두 개가 18,000원이면 총 200mL이므로 100mL당 9,000원입니다. 300mL 한 개가 24,000원이면 100mL당 8,000원이에요. 이 예에서는 대용량의 단위가격이 1,000원 낮습니다.</p>
<p style="font-size:16px;">계산은 <strong>결제할 금액 ÷ 총용량 × 100</strong>입니다. 같은 제품이나 성분·용도가 비슷한 제품끼리 비교해야 의미가 있습니다. 용량 단위가 g인 제품도 같은 방식으로 100g당 가격을 구할 수 있어요.</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">기획세트의 증정품도 확인하세요</h2>
<p style="font-size:16px;">본품에 작은 제품을 더 주는 기획세트는 구성에 따라 계산이 달라집니다. 본품과 증정품이 같은 제품이면 용량을 합쳐 비교할 수 있지만, 다른 제품이라면 단순히 합치기보다 내가 실제로 쓸 제품인지 먼저 생각해 보세요.</p>
<p style="font-size:16px;">예를 들어 크림에 클렌저가 붙어 있다면 두 제품은 쓰임이 다릅니다. 둘 다 필요하다면 유용한 구성이고, 클렌저를 쓰지 않는다면 크림 본품의 가격과 용량을 중심으로 비교하는 편이 낫습니다.</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">쿠폰보다 최종 결제 금액</h2>
<p style="font-size:16px;">‘2만 원 이상 구매 시 2천 원 할인’이라는 가상 쿠폰을 예로 들어 볼게요. 18,000원짜리 필요한 물건만 사면 18,000원입니다. 쿠폰을 쓰려고 3,000원짜리를 더 담으면 21,000원에서 2,000원이 빠져 <strong>19,000원</strong>을 냅니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 쿠폰 적용 전후 총지출 비교 (03-쿠폰-총지출.png) ]]</p>
<p style="font-size:16px;">추가 상품도 원래 살 예정이었다면 쿠폰이 도움이 될 수 있습니다. 반대로 필요하지 않은 물건이라면 할인은 받았어도 총지출은 늘어요. 쿠폰별 최소 구매금액·대상 상품·사용기한과 다른 할인과의 중복 여부를 결제 화면에서 확인하세요.</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">대용량을 사기 전에 볼 것</h2>
<p style="font-size:16px;">단위가격이 낮아도 끝까지 쓸 수 있어야 이득입니다. 처음 쓰는 제품이라 피부에 맞는지 모르거나 사용 속도가 느리다면 작은 용량이 더 편할 수 있어요.</p>
<p style="font-size:16px;">살 때는 다음 항목을 살펴보세요.</p>
<p style="font-size:16px;margin:0;">• <strong>사용기한:</strong> 개봉 전 제품에 표시된 날짜</p>
<p style="font-size:16px;margin:0;">• <strong>개봉 후 사용기간:</strong> 개봉 후 사용하도록 안내된 기간</p>
<p style="font-size:16px;margin:0;">• <strong>구성:</strong> 본품·증정품의 종류와 각각의 용량</p>
<p style="font-size:16px;margin:0;">• <strong>조건:</strong> 쿠폰 적용과 배송비를 포함한 결제 금액</p>
<p>&nbsp;</p><p style="font-size:16px;">사용기한과 개봉 후 사용기간은 같은 뜻이 아닙니다. 제품마다 표시가 다를 수 있으니 포장과 안내를 확인하고, 세트 안의 제품도 각각 살펴보세요.</p>
<p style="font-size:16px;">할인율이 크다는 말보다 내가 쓰는 양, 실제로 필요한 구성, 마지막 결제 금액을 함께 보는 것. 세일 기간에도 장바구니를 고르는 기준이 됩니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 함께 보면 좋은 글 (04-함께-보면-좋은-글.png) ]]</p>
<p style="font-size:16px;">올리브영 개인정보 유출, 이런 사고는 어떻게 막을까? (네이버 코딩가이드 · 컴퓨터·IT · 2026.11.27 작성 · 링크 자리)</p>'''
plain=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'\[\[ 이미지:.*?\]\]','',body))).replace('\xa0',' ');plain=re.sub(r'\s+',' ',plain).strip();n=len(re.sub(r'\s','',plain))
memo=f'''<!--
제목: {title}
카테고리: 생활 정보
글자 수: 본문 공백 제외 {n:,}자 / 공백 포함 {len(plain):,}자
검색 설명: 올영세일에서 1+1과 대용량의 단위가격, 기획세트 구성과 쿠폰 적용 후 결제 금액을 비교하는 방법을 알아봅니다.
태그: {tags}
자료 확인: 2026-11-29. 올리브영 공식 행사 일정 https://www.oliveyoung.co.kr/store/planshop/getPlanShopDetail.do?dispCatNo=500000100019BJA ; 행사 https://www.oliveyoung.co.kr/store/planshop/getPlanShopDetail.do?dispCatNo=500000100019BHU ; 화장품 표시 기준 https://www.law.go.kr/flDownload.do?bylClsCd=110201&flSeq=157585847 . 모든 계산은 가상 예시. 쿠폰 조건은 예시이며 실제 행사 혜택이 아님.
이미지 순서: 01 타이틀 1080×1080 / 02 단위가격 비교 1400×940 / 03 쿠폰 총지출 1080×1000 / 04 배너 1600×200
-->
<meta charset="utf-8">
'''
(folder/'index.html').write_text(memo+body,encoding='utf-8')
print(n,len(plain))
