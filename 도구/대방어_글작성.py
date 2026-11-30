from pathlib import Path
from PIL import Image
import html,re
root=Path(__file__).resolve().parent.parent
folder=root/'문서/네이버-코딩가이드/20261129_08개/20261129_겨울-대방어'
Image.open(r'C:/Users/a/.codex/generated_images/01a223f5-7e08-7d92-9852-fea5b75179f5/exec-3e10a480-c080-4a27-b533-53b6f1a61cc6.png').resize((1080,1080),Image.Resampling.LANCZOS).save(folder/'images/01-타이틀.png')
title='대방어 제철, 방어와 무엇이 다를까?'
tags='#대방어 #방어 #대방어제철 #방어제철 #대방어회 #방어회 #대방어차이 #방어대방어 #겨울방어 #겨울제철음식 #겨울제철생선 #제철생선 #제철회 #방어부위 #대방어부위 #방어뱃살 #방어등살 #방어먹는법 #방어포장 #회보관 #회냉장보관 #겨울먹거리 #겨울별미 #수산물 #생선회 #방어크기 #대방어크기 #방어회주문 #제철음식 #해산물'
body='''<p style="font-size:16px;">겨울이 오면 횟집 앞에 ‘대방어’라는 글자가 눈에 띕니다. 방어와 대방어는 다른 생선일까요? 같은 방어인데 왜 겨울에 특히 많이 찾는지도 궁금해집니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 타이틀 (01-타이틀.png) ]]</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">대방어는 큰 방어입니다</h2>
<p style="font-size:16px;">방어와 대방어는 서로 다른 종류가 아닙니다. <strong>크게 자란 방어</strong>를 대방어라고 불러요. 같은 방어라도 크기에 따라 살의 두께나 맛이 달라질 수 있습니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 방어와 대방어 비교 (02-방어와-대방어.png) ]]</p>
<p style="font-size:16px;">몇 kg부터 대방어인지는 자료와 판매처마다 다릅니다. 해양수산부의 예전 안내는 4kg을 기준으로 소개하지만, 서울대 해양저서생태학연구실은 6kg 이상으로 설명합니다. 숫자 하나가 어디서나 똑같이 쓰이는 것은 아니에요.</p>
<p style="font-size:16px;">주문할 때 크기가 궁금하다면 ‘대방어’라는 이름만 보기보다 <strong>방어 한 마리의 무게가 어느 정도인지</strong> 물어보면 됩니다. 회 한 접시의 무게와 생선 한 마리의 무게도 서로 다릅니다.</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">왜 겨울에 많이 찾을까요?</h2>
<p style="font-size:16px;">방어는 계절에 따라 바다를 이동하는 물고기입니다. 겨울이 가까워지면 살에 지방이 올라 고소한 맛을 즐기기 좋아져요. 해양수산부도 겨울 방어를 인기 있는 생선으로 소개합니다.</p>
<p style="font-size:16px;">다만 지방이 많을수록 누구에게나 맛있는 것은 아닙니다. 같은 크기라도 자란 환경과 상태, 부위에 따라 맛이 다르고, 담백한 회를 좋아하는 사람과 기름진 맛을 좋아하는 사람의 선택도 달라요.</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">등살과 뱃살, 맛이 달라요</h2>
<p style="font-size:16px;">방어 한 마리에서도 어느 부분을 먹느냐에 따라 느낌이 달라집니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 방어 등과 배 위치 (03-방어-부위.png) ]]</p>
<p style="font-size:16px;margin:0;">• <strong>등 쪽 살:</strong> 비교적 담백한 맛을 즐기기 좋습니다.</p>
<p style="font-size:16px;margin:0;">• <strong>배 쪽 살:</strong> 상대적으로 기름진 맛이 느껴질 수 있습니다.</p>
<p>&nbsp;</p><p style="font-size:16px;">부위 이름이나 한 접시에 담기는 구성은 가게마다 다릅니다. 처음이라면 여러 부위를 함께 주문해 비교해 보세요. 담백한 쪽부터 먹고 기름진 쪽을 맛보면 차이를 느끼기 쉽습니다.</p>
<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">포장할 때와 먹을 때</h2>
<p style="font-size:16px;">회는 먹을 만큼 구입하고, 포장 뒤에는 오래 들고 다니지 말고 빠르게 냉장 보관하세요. 식품의약품안전처는 냉장식품을 <strong>5℃ 이하</strong>에서 보관하도록 안내합니다. 포장한 가게의 보관·섭취 안내도 함께 따르세요.</p>
<p style="font-size:16px;">겨울이라고 식중독 걱정이 없어지는 것은 아닙니다. 손을 씻고, 날생선과 다른 음식이 닿지 않도록 주의해요. 면역력이 약하거나 임신 중이라면 날음식 섭취에 주의하고 필요한 경우 의료진과 상의하세요.</p>
<p style="font-size:16px;">올겨울 방어를 주문한다면 크기와 함께 어떤 부위가 나오는지도 물어보세요. 한 접시 안에서 담백한 맛과 고소한 맛을 비교하는 재미가 있습니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 함께 보면 좋은 글 (04-함께-보면-좋은-글.png) ]]</p>
<p style="font-size:16px;">성심당 딸기시루 총정리, 가격·중량·사는 법과 웨이팅 (네이버 코딩가이드 · 여행·취미·문화 · 2026.11.26 작성 · 링크 자리)</p>'''
plain=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'\[\[ 이미지:.*?\]\]','',body))).replace('\xa0',' ');plain=re.sub(r'\s+',' ',plain).strip();n=len(re.sub(r'\s','',plain))
memo=f'''<!--
제목: {title}
카테고리: 여행·취미·문화
글자 수: 본문 공백 제외 {n:,}자 / 공백 포함 {len(plain):,}자
검색 설명: 겨울 대방어와 방어의 차이, 크기 기준, 등살과 뱃살의 특징, 포장 후 보관할 점을 알아봅니다.
태그: {tags}
자료 확인: 2026-11-29. 해양수산부 https://www.mof.go.kr/doc/ko/selectDoc.do?bbsSeq=27&docSeq=21148&menuSeq=929 ; 서울대 https://benthos.snu.ac.kr/our-data/our-benthos?bbsidx=12529&md=v ; 국립수산과학원 https://nifs.go.kr/contents/actionContentsCons0088.do ; 식약처 https://www.youtube.com/watch?v=rSXkYwrnX74 ; 뉴스 계기 https://news.bbsi.co.kr/news/articleView.html?idxno=4121571
이미지 순서: 01 타이틀 1080×1080 / 02 방어 크기 비교 1400×720 / 03 등·배 위치 1080×850 / 04 관련 글 배너 1600×200
-->
<meta charset="utf-8">
'''
(folder/'index.html').write_text(memo+body,encoding='utf-8')
print(n,len(plain))
