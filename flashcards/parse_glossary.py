import json,re,sys
lines=open(sys.argv[1]).read().split('\n')
cards=[];cur=None;letter=None
for raw in lines:
    l=raw.replace('\f','')
    if not l.strip(): continue
    s=l.strip()
    if s in('Module 0: Getting Started','0.04 | Glossary: Quantitative Methods'): continue
    if not l[0].isspace():
        if re.fullmatch(r'[A-Z]',s): letter=s; continue
        cur={'t':s,'d':'','l':letter}; cards.append(cur)
    else:
        if cur: cur['d']=(cur['d']+' '+s).strip()
for c in cards: c['d']=re.sub(r'\s+',' ',c['d'])
json.dump(cards,open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(cards))
for c in cards:
    if not c['d'] or len(c['t'])>60 or c['t'][0].islower(): print('!!',c)
