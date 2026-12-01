# Downloads catalogue banknote images (Wikimedia Commons) listed in urls.json into img/.
import json,os,re,time,urllib.request,io
from PIL import Image
here=os.path.dirname(os.path.abspath(__file__))
urls=json.load(open(os.path.join(here,'urls.json')))
os.makedirs(os.path.join(here,'img'),exist_ok=True)
UA={'User-Agent':'BanknoteAtlas/1.0 (hobby collection app; low volume)'}
ok=fail=0
for key,u in sorted(urls.items()):
  out=os.path.join(here,'img',key+'.jpg')
  if os.path.exists(out): continue
  for attempt in range(5):
    try:
      data=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read()
      im=Image.open(io.BytesIO(data)).convert('RGB')
      low=u.lower()
      if 'everse' in low and 'bverse' in low and im.height>im.width*0.75: im=im.crop((0,0,im.width,im.height//2))
      im.thumbnail((330,330)); im.save(out,'JPEG',quality=78); ok+=1; print('ok',key,flush=True); break
    except Exception as e:
      print('err',key,e,flush=True)
      if '404' in str(e) or 'cannot identify' in str(e): break
      time.sleep(30 if '429' in str(e) else 3)
  else: fail+=1
  time.sleep(1)
print('done ok',ok,'fail',fail)
