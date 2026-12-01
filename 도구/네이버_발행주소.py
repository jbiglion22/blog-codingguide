import urllib.request,json,urllib.parse,sys,re
out=[]
for p in range(1,30):
    u=f"https://blog.naver.com/PostTitleListAsync.naver?blogId=codingguide&viewdate=&currentPage={p}&categoryNo=0&parentCategoryNo=0&countPerPage=30"
    t=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})).read().decode('utf-8')
    items=re.findall(r'"logNo":"(\d+)","title":"([^"]*)".*?"addDate":"([^"]*)"',t)
    if not items: break
    for a,b,c in items: out.append([a,urllib.parse.unquote_plus(b),c])
    if len(items)<30: break
json.dump(out,open(sys.argv[1],"w",encoding="utf-8"),ensure_ascii=False,indent=0)
print(len(out))
