import os,re,shutil,json,csv,sys
from PIL import Image,ImageDraw,ImageFont
g=sys.argv[1]; sheet={'2':'work/sheet.json','3':'work/sheet3.json','6':'work/sheet6.json','9':'work/sheet9.json','10':'work/sheet10.json','11':'work/sheet11.json'}[g]
items=json.load(open(sheet))['items']
src=f"output/grade {g}"; dst=f"G{g}"
shutil.rmtree(dst,ignore_errors=True)
INK=(60,50,106); BG=(242,242,242)
def txt(t,path):
    S=1024; im=Image.new('RGB',(S,S),BG); d=ImageDraw.Draw(im)
    size=300 if len(t)<=4 else 200 if len(t)<=7 else 120 if len(t)<=14 else 90
    while True:
        f=ImageFont.load_default(size=size); lines=[];cur=''
        for w in t.split():
            if d.textlength((cur+' '+w).strip(),font=f)>S-120 and cur: lines.append(cur);cur=w
            else: cur=(cur+' '+w).strip()
        lines.append(cur)
        if max(d.textlength(l,font=f) for l in lines)<=S-100 or size<40: break
        size-=10
    lh=int(size*1.25); y=(S-lh*len(lines))//2
    for l in lines: d.text(((S-d.textlength(l,font=f))/2,y),l,fill=INK,font=f); y+=lh
    im.save(path,'WEBP',quality=92)
rows=[];miss=[]
for iid,it in items.items():
    fam=iid.split('-')[1]; qf=it['Question picture']
    m=re.match(r"q(\d+)\.webp",qf)
    if not m: miss.append((iid,'no q')); continue
    q=m.group(1)
    qp=f"{src}/{fam if fam!='CON' else 'CON_'}/{qf}"
    if not os.path.exists(qp): miss.append((iid,'missing scene',qp)); continue
    folder=f"{dst}/WE + APP1" if iid.endswith('APP1') else f"{dst}/{fam.replace('CON','CON_')}"
    os.makedirs(folder,exist_ok=True)
    shutil.copy(qp,f"{folder}/G{g}-Q{q}.webp")
    cnt=0; key=str(it['Correct']).strip().upper()[:1]; opts=[]
    for L in 'ABCD':
        ap=it.get(f'{L} picture'); t=str(it.get(f'{L} answer text (English)') or '').strip()
        if ap and os.path.exists(f"{src}/{fam if fam!='CON' else 'CON_'}/{ap}"): opts.append((L,('f',f"{src}/{fam if fam!='CON' else 'CON_'}/{ap}")))
        elif ap: miss.append((iid,'missing answer',ap))
        elif t: opts.append((L,('t',t)))
    for j,(L,(k,v)) in enumerate(opts,1):
        out=f"{folder}/G{g}-Q{q}-opt{j}.webp"
        if k=='f': shutil.copy(v,out)
        else: txt(v,out)
        if L==key: kk=j
    rows.append((fam,f"G{g}-Q{q}",f"opt{kk}" if opts else '?'))
    if not any(L==key for L,_ in opts): miss.append((iid,'key not in opts',key))
for fam in {i.split('-')[1] for i in items}:
    for we in (f"{src}/WE/G{g}-{fam}-WE.webp",f"{src}/{fam if fam!='CON' else 'CON_'}/G{g}-{fam}-WE.webp"):
        if os.path.exists(we):
            os.makedirs(f"{dst}/WE + APP1",exist_ok=True); shutil.copy(we,f"{dst}/WE + APP1/G{g}-{fam}-WE.webp"); break
    else: miss.append((fam,'no WE'))
with open(f"{dst}/G{g}-correct-answers.csv","w",newline='') as f:
    w=csv.writer(f); w.writerow(['tab','question','correct']); w.writerows(rows)
print(g,len(rows),'miss:',miss)
