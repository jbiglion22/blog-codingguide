from pathlib import Path
import re,html
root=Path(__file__).resolve().parent.parent
p=root/'문서/네이버-코딩가이드/20261129_08개/20261129_올영세일-가격비교/index.html'
s=p.read_text(encoding='utf-8')
section='<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">기획세트의 증정품도 확인하세요</h2>'
insert='''<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">할인율이 높으면 더 저렴할까요?</h2>
<p style="font-size:16px;">할인율만으로는 알 수 없습니다. 가격표에 적힌 할인 전 가격이 서로 다를 수 있기 때문이에요. 같은 용량의 두 제품을 비교하는 가상 예시를 보겠습니다.</p>
<p style="font-size:16px;margin:0;">• A: 40,000원에서 50% 할인 → <strong>20,000원</strong></p>
<p style="font-size:16px;margin:0;">• B: 25,000원에서 30% 할인 → <strong>17,500원</strong></p>
<p>&nbsp;</p><p style="font-size:16px;">할인율은 A가 높지만 실제 가격은 B가 2,500원 낮습니다. 제품이 다르면 성분과 사용감도 함께 살펴보고, 같은 제품의 용량이 다르다면 단위가격으로 비교해 보세요.</p>
'''
s=s.replace(section,insert+section)
marker='<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">대용량을 사기 전에 볼 것</h2>'
shipping='''<p>&nbsp;</p><hr style="border:none;border-top:1px solid #cfcfcf;margin:8px 0;"><h2 style="font-size:24px;margin:40px 0 12px;">배송비까지 더하면 달라져요</h2>
<p style="font-size:16px;">온라인 가격을 볼 때는 상품값에 배송비를 더하고 적용할 할인을 뺀 금액을 확인하세요. 가상으로 같은 상품이 온라인 15,000원에 배송비 3,000원, 매장에서는 17,000원이라면 온라인 총액은 <strong>18,000원</strong>입니다. 이 경우 매장 가격이 1,000원 낮아요.</p>
<p style="font-size:16px;">무료배송 조건을 채우려고 다른 물건을 추가할 때도 전체 결제금액을 비교해 보세요. 다만 매장에 가는 교통비와 시간, 온라인 쿠폰 적용 여부는 사람마다 다르므로 함께 고려해야 합니다. 위 금액과 배송 조건은 설명을 위한 예시입니다.</p>
'''
s=s.replace(marker,shipping+marker)
s=s.replace('처음 쓰는 제품이라 피부에 맞는지 모르거나 사용 속도가 느리다면 작은 용량이 더 편할 수 있어요.</p>','처음 쓰는 제품이라 피부에 맞는지 모르거나 사용 속도가 느리다면 작은 용량이 더 편할 수 있어요.</p>\n<p style="font-size:16px;">예를 들어 100mL 제품을 한 달에 20mL씩 쓴다면 한 통은 약 5개월, 1+1로 받은 두 통은 약 10개월이 걸립니다. 두 번째 제품을 열기 전까지의 사용기한과 개봉 후 사용기간을 각각 확인하세요. 사용량이 달라지면 걸리는 시간도 달라집니다.</p>')
s=s.replace('검색 설명: 올영세일에서 1+1과 대용량의 단위가격, 기획세트 구성과 쿠폰 적용 후 결제 금액을 비교하는 방법을 알아봅니다.','검색 설명: 올영세일에서 할인율·단위가격·배송비·쿠폰과 실제 사용량을 비교하는 방법을 알아봅니다.')
body=s.split('-->',1)[1]; plain=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'\[\[ 이미지:.*?\]\]','',body))).replace('\xa0',' ');plain=re.sub(r'\s+',' ',plain).strip();n=len(re.sub(r'\s','',plain));s=re.sub(r'글자 수: 본문 공백 제외 .*?\n',f'글자 수: 본문 공백 제외 {n:,}자 / 공백 포함 {len(plain):,}자\n',s,count=1);p.write_text(s,encoding='utf-8');print(n,len(plain))
