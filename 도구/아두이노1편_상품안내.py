from pathlib import Path
import html, re, shutil

root = Path(__file__).resolve().parent.parent
folder = root / '문서/네이버-코딩가이드/20261119_14개/20261119_아두이노-기초-01'
path = folder / 'index.html'
text = path.read_text(encoding='utf-8')
shutil.copy2(root / '자료실/네이버브랜드커넥터/ideaspark-ESP32CAM-상품사진.jpg', folder / 'images/07-ESP32-카메라-키트.jpg')
text += '''\n<p>&nbsp;</p>
<hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;">
<h2 style="font-size:24px;margin:40px 0 12px;">카메라 만들기에 관심이 있다면</h2>
<p style="font-size:16px;">카메라와 센서를 연결하는 만들기에 관심이 있다면 <b>ideaspark ESP32 카메라 키트</b>도 살펴볼 수 있어요. 카메라와 인체 감지·소리 센서를 이용한 프로젝트에 활용할 수 있는 키트입니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: ESP32 카메라 키트 (07-ESP32-카메라-키트.jpg) ]]</p>
<p style="font-size:16px;">이 키트는 이 연재에서 사용하는 <b>아두이노 우노와 다른 ESP32 보드</b>입니다. 연재를 그대로 따라 할 준비물을 찾고 있다면 우노 보드와 필요한 부품을 준비해 주세요. 키트의 실제 구성은 구매 전에 상품 페이지에서 확인해 주세요.</p>
<p style="font-size:16px;"><a href="https://naver.me/xzHRC3Jo">▶ ideaspark ESP32 카메라 키트 살펴보기</a></p>
<p style="font-size:16px;">이 링크를 통해 구매가 이루어지면 네이버 브랜드커넥터를 통해 일정 수수료를 받을 수 있습니다.</p>\n'''
body = text.split('-->', 1)[1]
plain = html.unescape(re.sub(r'<[^>]+>', ' ', re.sub(r'\[\[ 이미지:.*?\]\]', '', body))).replace('\xa0', ' ')
plain = re.sub(r'\s+', ' ', plain).strip()
count = len(re.sub(r'\s', '', plain))
text = re.sub(r'글자 수: 본문 공백 포함 .*?\n', f'글자 수: 본문 공백 제외 {count:,}자 / 공백 포함 {len(plain):,}자 (이미지 표시 제외)\n', text, count=1)
text = text.replace('06-연재-로드맵.png (ChatGPT, 4:5, 모험 지도, 두이 \'같이 가 보자!\')', '06-연재-로드맵.png (ChatGPT, 4:5, 모험 지도, 두이 \'같이 가 보자!\')\n07-ESP32-카메라-키트.jpg (사용자 제공 상품 사진; 브랜드커넥터 상품 안내)')
path.write_text(text, encoding='utf-8')
print(count, len(plain))
