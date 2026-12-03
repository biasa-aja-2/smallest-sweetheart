import json,os,re
M={'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}
W=re.compile(r'[^\W_]+')
def ws(s):return W.findall(s)
def nm(w):return w!='I' and w[0].isupper()
g=os.environ.get;I=g('MAKEFUN_INPUT_DIR','/input');O=g('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f.endswith('.in'):
  c=json.load(open(os.path.join(I,f),encoding='utf-8'))
  n,m,h,g=c['name'],c['mood'],c['history'],c['message']
  mw=set(w.lower() for w in ws(g) if len(w)>2)
  b=[]
  for x in h:
   if x.startswith('user: ') and any(len(w)>2 and w.lower() in mw for w in ws(x[6:])):b.append(x[6:])
  r=[]
  for x in b:
   for w in ws(x):
    if nm(w) and w not in r:r.append(w)
  ml=M[m].split()
  p=f"{n}, {ml[0]}!"
  if r:p+=" I remember "+" and ".join(r)+"."
  if len(p)>400:p=f"{n}, {ml[0]}! "+" ".join(r)
  z=[x[11:] for x in h if x.startswith('companion: ')]
  if z and [w.lower() for w in ws(p)]==[w.lower() for w in ws(z[-1])]:p+=" "+ml[1]
  s=[]
  for w in ws(g):
   if nm(w) and w not in s:s.append(w)
  e=[]
  if s:
   u='met'
   for w in s:
    t=u+' '+w
    if len(t)>100:e.append(u);u='met '+w
    else:u=t
   e.append(u)
  open(os.path.join(O,f[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps({'reply':p,'remember':e},ensure_ascii=False)+'\n')
