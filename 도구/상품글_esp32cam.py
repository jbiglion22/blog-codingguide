from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import shutil, re, html

root = Path(__file__).resolve().parent.parent
folder = root / '문서/네이버-코딩가이드/20261129_ESP32CAM-키트'
images = folder / 'images'
images.mkdir(parents=True, exist_ok=True)
shutil.copy2(root / '자료실/네이버브랜드커넥터/ideaspark-ESP32CAM-상품사진.jpg', images / '02-상품사진.jpg')
font = 'C:/Windows/Fonts/NotoSansKR-VF.ttf'
def ft(size, bold=False):
    f = ImageFont.truetype(font, size)
    f.set_variation_by_name('Bold' if bold else 'Regular')
    return f
im = Image.new('RGB', (1600, 200), '#eef6f6')
d = ImageDraw.Draw(im)
d.rounded_rectangle((4, 4, 1595, 176), radius=26, outline='#186c78', width=4)
d.text((70, 24), 'READ NEXT', font=ft(27, True), fill='#277d87')
d.text((70, 60), '함께 보면 좋은 글', font=ft(48, True), fill='#173f49')
d.text((1000, 80), '아래 글도 이어서 읽어 보세요 ↓', font=ft(29), fill='#173f49')
d.polygon([(110,176),(145,199),(180,176)], fill='#186c78')
im.save(images / '03-함께-보면-좋은-글.png')
title = 'ESP32 카메라 키트, 아두이노로 무엇을 만들까?'
tags = '#ESP32 #ESP32CAM #ESP32카메라 #아두이노 #아두이노키트 #아두이노카메라 #카메라모듈 #카메라키트 #ESP32키트 #ideaspark #아이디어스파크 #코딩키트 #코딩교육 #메이커 #메이커교육 #센서 #인체감지센서 #PIR센서 #소리센서 #마이크로SD #와이파이카메라 #사물인터넷 #IoT #아두이노IDE #전자회로 #브레드보드 #점퍼선 #DIY카메라 #코딩입문 #아두이노프로젝트'
body = '''<p style="font-size:16px;">작은 보드에 카메라를 연결하고, 센서로 주변의 움직임을 감지한다면 무엇을 만들 수 있을까요? 카메라와 센서를 함께 살펴보고 싶은 분들을 위해 ideaspark ESP32 카메라 키트를 소개합니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 타이틀 (01-타이틀.png) ]]</p>
<p style="font-size:16px;">이 글은 네이버 브랜드커넥터 상품을 소개하며, 링크를 통해 구매가 발생하면 일정 수수료를 받을 수 있습니다.</p>
<p>&nbsp;</p><hr><h2 style="font-size:24px;">어떤 키트인가요?</h2>
<p style="font-size:16px;">카메라 모듈을 연결하는 ESP32 계열 보드와 센서가 함께 소개된 키트입니다. 아두이노 IDE로 프로그램을 작성하는 방식에 관심이 있고, 사진 촬영이나 센서를 이용한 만들기를 해 보고 싶은 분에게 어울립니다.</p>
<p style="font-size:16px;">ESP32는 아두이노 우노와 다른 종류의 보드입니다. 아두이노 IDE를 사용할 수 있다는 뜻이지, 우노와 핀 배치나 모든 코드가 같다는 뜻은 아니에요. 보드에 맞는 설정과 예제를 확인해야 합니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 보관함 속 상품 사진 (02-상품사진.jpg) ]]</p>
<p>&nbsp;</p><hr><h2 style="font-size:24px;">사진에서 보이는 부품</h2>
<p style="font-size:16px;">제공된 상품 사진에는 다음 부품이 보입니다.</p>
<p style="font-size:16px;margin:0;">• <strong>ESP32 카메라 보드와 카메라 모듈:</strong> 촬영 실습의 중심이 되는 부품</p>
<p style="font-size:16px;margin:0;">• <strong>인체 감지 센서:</strong> 주변 움직임을 감지하는 실습에 쓰는 부품</p>
<p style="font-size:16px;margin:0;">• <strong>소리 감지 센서:</strong> 주변 소리의 변화를 감지하는 실습에 쓰는 부품</p>
<p style="font-size:16px;margin:0;">• <strong>microSD 카드와 연결선:</strong> 저장 및 부품 연결에 사용하는 부품</p>
<p>&nbsp;</p><p style="font-size:16px;">상품 대표 이미지에는 브레드보드도 보이지만 보관함 사진과 구성이 다릅니다. 실제 배송 구성은 주문 전에 판매 페이지나 판매자에게 확인해 주세요.</p>
<p>&nbsp;</p><hr><h2 style="font-size:24px;">어떤 것을 만들어 볼 수 있을까요?</h2>
<p style="font-size:16px;">예를 들어 인체 감지 센서가 움직임을 감지하면 카메라가 사진을 찍고, 이를 메모리 카드에 저장하는 프로젝트를 생각해 볼 수 있습니다. 센서와 보드를 연결하고 그 동작을 알려 주는 프로그램이 필요해요.</p>
<p style="font-size:16px;">와이파이를 이용해 카메라 화면을 확인하는 프로젝트로도 확장할 수 있습니다. 기능이 완성된 상태로 바로 작동하는 제품이라기보다, 직접 연결하고 코드를 올리며 배우는 실습용 키트로 생각하면 좋겠습니다. 실제 동작과 필요한 설정은 제공되는 예제와 환경에 따라 달라집니다.</p>
<p>&nbsp;</p><hr><h2 style="font-size:24px;">구매 전 확인할 점</h2>
<p style="font-size:16px;">처음 준비한다면 아래 항목을 먼저 살펴보세요.</p>
<p style="font-size:16px;margin:0;">• 사진 속 보드와 센서, 브레드보드가 모두 포함되는지</p>
<p style="font-size:16px;margin:0;">• 컴퓨터에 연결하고 코드를 올리는 케이블과 방법이 안내되는지</p>
<p style="font-size:16px;margin:0;">• 예제 코드와 설명서의 제공 여부 및 언어</p>
<p style="font-size:16px;margin:0;">• 배송비와 최종 결제 금액</p>
<p>&nbsp;</p><p style="font-size:16px;">상품 상세 화면의 일부 사양에는 서로 맞지 않아 보이는 표기가 있습니다. 메모리와 운영체제 등 상세 사양은 판매자에게 확인한 뒤 선택해 주세요.</p>
<p style="font-size:16px;">상품 화면에서 확인한 가격은 72,180원으로 표시되어 있었으며, 할인과 가격은 바뀔 수 있습니다. 상품 링크는 발행할 때 아래 위치에 넣어 주세요.</p>
<p style="font-size:16px;">▶ ideaspark ESP32 카메라 키트 상품 보기 (브랜드커넥터 링크 자리)</p>
<p style="font-size:16px;">카메라와 센서를 연결해 보는 데 관심이 있다면 살펴볼 만한 구성입니다. 촬영 기능을 사용할 때는 주변 사람의 사생활을 존중해 주세요.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 함께 보면 좋은 글 (03-함께-보면-좋은-글.png) ]]</p>
<p style="font-size:16px;">아두이노 키트 고르는 법, 처음엔 무엇을 살까? (네이버 코딩가이드 · 아두이노·라즈베리파이 · 2026.11.23 작성 · 링크 자리)</p>'''
plain = re.sub(r'\[\[ 이미지:.*?\]\]', '', body)
plain = html.unescape(re.sub(r'<[^>]+>', ' ', plain)).replace('\xa0', ' ')
plain = re.sub(r'\s+', ' ', plain).strip()
nonspace = len(re.sub(r'\s', '', plain))
memo = f'''<!--
제목: {title}
분류: 아두이노·라즈베리파이
글자 수: 본문 공백 제외 {nonspace}자 / 공백 포함 {len(plain)}자
검색 설명: ESP32 카메라 키트의 구성과 만들 수 있는 프로젝트, 구매 전에 확인할 사항을 살펴봅니다.
태그: {tags}
상품 링크: https://naver.me/xzHRC3Jo
상품 화면 확인: 2026-11-29, 판매가 80,200원, 할인가 72,180원, 수수료 5%; 변동 가능.
출처: 사용자 제공 상품 화면 및 사진; https://www.grelly.com/itm/esp32-cam-arduino-kits-monitor-snapshot-face-detection-recognitiontutorial-174250437477 (동일 계열 판매 설명; 실제 구성 재확인 필요).
이미지 순서: 01 타이틀 / 02 제공된 상품 사진 — 실제 부품 모습 / 03 관련 글 안내 1600×200
-->
<meta charset="utf-8">
'''
(folder / 'index.html').write_text(memo + body, encoding='utf-8')
print(folder, nonspace, len(plain))
