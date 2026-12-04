import json,os,re
M={'hap':'yay','sad':'hug','tir':'nap','anx':'calm','ang':'vent','exc':'hype','lon':'alone','bor':'game'}
W=re.compile(r'\w+').findall
def N(s):return[x for x in W(s)if x!='I'and x[0].isupper()]
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(I)[0]
d=json.load(open(f'{I}/{f}',encoding='utf8'))
g=d['message']
m={x.lower()for x in W(g)if len(x)>2}
r=[];c=''
for h in d['history']:
 u=h[6:]
 if h[0]=='u'and any(len(x)>2 and x.lower()in m for x in W(u)):r+=[x for x in N(u)if x not in r]
 elif h[0]=='c':c=h[11:]
p=' '.join([d['name'],M[d['mood'][:3]]]+r)
if W(p.lower())==W(c.lower()):p+=' again'
e=list(dict.fromkeys(N(g)))
json.dump({'reply':p,'remember':e},open(f'{O}/{f[:-2]}out','w'))
