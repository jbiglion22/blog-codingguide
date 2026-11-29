from pathlib import Path
from PIL import Image
import re, html

root = Path(__file__).resolve().parent.parent
folder = root / '문서/네이버-코딩가이드/20261129_ESP32CAM-키트'
images = folder / 'images'
temp = Path('C:/Users/a/AppData/Local/Temp')
for source, target in [
    ('codex-clipboard-5866243a-ca36-4e69-bf13-decb6c872965.png', '03-상품구성.png'),
    ('codex-clipboard-cd630125-9719-4ae7-916f-6bf4a59db9af.png', '04-카메라화면-예시.png'),
    ('codex-clipboard-30d70e10-7dec-476f-b891-ae3b3870fdbe.png', '05-설명서-예시.png'),
]:
    Image.open(temp / source).convert('RGB').save(images / target)
(images / '03-함께-보면-좋은-글.png').rename(images / '06-함께-보면-좋은-글.png')
path = folder / 'index.html'
s = path.read_text(encoding='utf-8')
s = s.replace('03-함께-보면-좋은-글.png', '06-함께-보면-좋은-글.png')
s = s.replace('03 관련 글 안내 1600×200', '03 제공된 구성 이미지 — 부품 비교 / 04 제공된 화면 — 카메라 예시 / 05 제공된 설명서 예시 — 준비 과정 / 06 관련 글 안내 1600×200')
s = s.replace('상품 링크는 발행할 때 아래 위치에 넣어 주세요.', '가격과 할인은 주문 시점에 다시 확인해 주세요.')
s = s.replace('상품 대표 이미지에는 브레드보드도 보이지만', '<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 상품 구성 이미지 (03-상품구성.png) ]]</p>\n<p style="font-size:16px;">상품 대표 이미지에는 브레드보드도 보이지만').replace('<p style="font-size:16px;"><p style=', '<p style=')
needle = '<p>&nbsp;</p><hr><h2 style="font-size:24px;">구매 전 확인할 점</h2>'
addition = '''<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 상품 설명의 카메라 화면 예시 (04-카메라화면-예시.png) ]]</p>
<p style="font-size:16px;">상품 이미지에는 브라우저에서 카메라 화면을 보고 밝기나 해상도 등을 설정하는 예시가 나옵니다. 화면은 상품 설명에 실린 예시이며, 실제 화면과 사용 가능한 기능은 설치한 프로그램과 환경에 따라 달라질 수 있습니다.</p>
<p>&nbsp;</p><hr><h2 style="font-size:24px;">시작할 때 필요한 준비</h2>
<p style="font-size:16px;">상품 이미지에 실린 설명서 목차에는 USB 직렬 드라이버 설치, 아두이노 IDE와 ESP32 설정, 예제 코드 실행 과정이 나옵니다. 사진에 보이는 케이블은 USB 단자와 여러 가닥의 연결선으로 이루어져 있어 보드에 맞게 연결해야 합니다.</p>
<p style="font-size:16px;">먼저 판매자가 제공하는 설명서와 예제의 다운로드 방법, 컴퓨터 운영체제 지원 여부를 확인하세요. 어린이가 처음 다룰 때는 보호자나 선생님과 함께 연결하는 것이 좋습니다.</p>
<p style="font-size:16px;color:#e60000;font-weight:bold;">[[ 이미지: 상품 설명서 예시 (05-설명서-예시.png) ]]</p>
'''
s = s.replace(needle, addition + needle)
body = s.split('-->', 1)[1]
plain = re.sub(r'\[\[ 이미지:.*?\]\]', '', body)
plain = html.unescape(re.sub(r'<[^>]+>', ' ', plain)).replace('\xa0', ' ')
plain = re.sub(r'\s+', ' ', plain).strip()
count = len(re.sub(r'\s', '', plain))
s = re.sub(r'글자 수: 본문 공백 제외 \d+자 / 공백 포함 \d+자', f'글자 수: 본문 공백 제외 {count}자 / 공백 포함 {len(plain)}자', s)
path.write_text(s, encoding='utf-8')
print(count, len(plain))
