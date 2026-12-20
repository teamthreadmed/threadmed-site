import os,sys
OUT=sys.argv[1]
TEAL='#1F6F6B';TEALL='#CFE5E2';GOLD='#B8762A';GOLDL='#F1E2CB';INK='#22201C';SOFT='#5B564E';FAINT='#8A847A';LINE='#E4DED2';GREY='#BDB7AC';RED='#A4432F';REDL='#F2DAD3'
FONT="font-family='Helvetica Neue,Helvetica,Arial,sans-serif'"
def svg(w,h,body,title):
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img' {FONT}><title>{title}</title><rect width='{w}' height='{h}' fill='#FFFFFF'/>{body}</svg>"
def t(x,y,s,size=14,fill=INK,anchor='start',weight='normal',style=''):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}' {style}>{s}</text>"
def box(x,y,w,h,fill,stroke,rx=10):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
def line(x1,y1,x2,y2,c=LINE,w=1,dash=''):
    d=f" stroke-dasharray='{dash}'" if dash else ''
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{w}'{d}/>"
def save(name,s):
    open(os.path.join(OUT,name),'w').write(s)
def fmt(v):
    if v is None: return 'n/a'
    if v==0: return '0'
    s=f"{abs(v):g}"
    return ('+' if v>0 else '−')+s

# WHI hormone therapy trials, intervention phase, women aged 50 to 59 at enrollment.
# Source: Manson JE et al. JAMA 2013;310:1353-68, Figure 5.
# Each value is the printed difference (hormone minus placebo) per 10,000 person-years,
# converted to events per 1,000 women over 5 years by multiplying by 0.5.
# (difference per 10,000 PY, HR, 95% CI) ; None = not applicable (hysterectomy)
DATA=[
 ('Heart and blood vessels',None,None),
 ('Coronary heart disease',(-11,'0.60','0.35–1.04'),(5,'1.34','0.82–2.19')),
 ('Stroke',(-1,'0.99','0.53–1.85'),(5,'1.51','0.81–2.82')),
 ('Blood clot in the lung',(3,'1.53','0.63–3.75'),(6,'2.05','0.89–4.71')),
 ('Cancer',None,None),
 ('Invasive breast cancer',(-5,'0.82','0.50–1.34'),(6,'1.21','0.81–1.80')),
 ('Colorectal cancer',(-3,'0.71','0.30–1.67'),(-1,'0.79','0.29–2.18')),
 ('Endometrial cancer',None,(0,'1.07','0.33–3.53')),
 ('Bone',None,None),
 ('Hip fracture',(3,'5.01','0.59–42.91'),(-3,'0.17','0.02–1.45')),
 ('Overall',None,None),
 ('Death from any cause',(-11,'0.70','0.46–1.09'),(-10,'0.67','0.43–1.04')),
 ('All major events combined*',(-19,'0.84','0.66–1.07'),(12,'1.12','0.89–1.40')),
]
# Relative risk only: these 50-59 hazard ratios are as listed in the Endocrine Society 2015
# guideline figure legend (Stuenkel 2015, after Santen 2014). Not checked against the WHI
# online supplement, so no absolute numbers are drawn for them.
REL=[('Deep vein thrombosis','1.66 (0.76–3.67)','3.01 (1.36–6.66)'),
     ('All fractures','0.90 (0.72–1.11)','0.82 (0.68–1.00)'),
     ('New diabetes','0.83 (0.67–1.04)','0.85 (0.66–1.09)'),
     ('Lung cancer','1.12 (0.45–2.75)','0.62 (0.30–1.29)')]

W,H=980,940
LBL=28; C1=455; C2=790; HALF=150; U=HALF/10.0   # 10 events per 1,000 = half-width
b=t(28,40,'Hormone therapy started in your 50s: what the WHI trials found',22,INK,weight='bold')
b+=t(28,64,'Women aged 50 to 59: difference in cases per 1,000 women taking hormones for 5 years, compared with placebo',14,SOFT)
# panel headers
for cx,title,sub,col in [(C1,'Estrogen alone','CEE · women after hysterectomy',TEAL),(C2,'Estrogen + progestin','CEE + MPA · women with a uterus',GOLD)]:
    b+=box(cx-HALF-8,86,2*HALF+16,52,'#F7F4EE',LINE,10)
    b+=t(cx,108,title,16,col,'middle','bold')+t(cx,127,sub,12,SOFT,'middle')
    b+=t(cx-HALF,160,'◀ fewer cases',11,TEAL,'start','bold')+t(cx+HALF,160,'more cases ▶',11,RED,'end','bold')
y=182; top=y-12
rows=''
for name,a,p in DATA:
    if a is None and p is None and name not in ('Endometrial cancer',):
        rows+=t(LBL,y+12,name.upper(),11,FAINT,weight='bold')
        y+=22; continue
    bold='bold' if name.startswith('All major') else 'normal'
    if name.startswith('All major'):
        rows+=line(LBL,y-6,W-28,y-6,LINE,1)
    rows+=t(LBL,y+15,name,14,INK,weight=bold)
    for cx,v in ((C1,a),(C2,p)):
        if v is None:
            rows+=t(cx+8,y+15,'not applicable',11,FAINT,'start',style="font-style='italic'")
            continue
        d=v[0]*0.5
        wpx=abs(d)*U
        col=RED if d>0 else TEAL
        if d>0: rows+=f"<rect x='{cx}' y='{y+2}' width='{wpx:.1f}' height='18' rx='3' fill='{col}'/>"
        elif d<0: rows+=f"<rect x='{cx-wpx:.1f}' y='{y+2}' width='{wpx:.1f}' height='18' rx='3' fill='{col}'/>"
        lx=cx+wpx+6 if d>0 else (cx-wpx-6 if d<0 else cx+8)
        anc='start' if d>=0 else 'end'
        rows+=t(lx,y+16,fmt(d),13,col if d!=0 else SOFT,anc,'bold')
        rows+=t(cx+HALF if d<=0 else cx-HALF,y+16,f"HR {v[1]}",10,FAINT,'end' if d<=0 else 'start')
    y+=30
bot=y+2
# zero lines and gridlines
grid=''
for cx in (C1,C2):
    for k in (-10,-5,5,10):
        x=cx+k*U; grid+=line(x,top,x,bot,LINE,1,'3 4')
        grid+=t(x,bot+16,f"{abs(k)}",10,FAINT,'middle')
    grid+=line(cx,top,cx,bot,INK,1.5)+t(cx,bot+16,'0',10,FAINT,'middle')
b+=grid+rows
y=bot+46
# relative-only strip
b+=box(28,y,W-56,30+26*len(REL),'#FFFFFF',LINE,10)
b+=t(44,y+22,'Also reported for ages 50 to 59 (hazard ratio, 95% CI; below 1 means fewer cases)',13,INK,weight='bold')
yy=y+46
for n,ea,ep in REL:
    b+=t(44,yy,n,13,INK)+t(C1,yy,ea,13,TEAL,'middle')+t(C2,yy,ep,13,GOLD,'middle')
    yy+=26
y=yy+14
# key points
b+=box(28,y,W-56,118,'#F7F4EE',LINE,10)
pts=['How to read it: each bar is the difference between the hormone and placebo groups. Every number here is small.',
     'None of the bars is statistically significant: the WHI was not designed to test age groups. Of the hazard ratios in the box,',
     'only deep vein thrombosis with estrogen + progestin clearly was. The trials used oral CEE 0.625 mg ± MPA 2.5 mg daily;',
     'transdermal estradiol and micronized progesterone were not tested. Hormone therapy is a treatment for symptoms, not for',
     'preventing chronic disease. * Global index: first of heart disease, breast cancer, stroke, lung clot, colorectal or',
     'endometrial cancer, hip fracture or death from other causes.']
b+=t(44,y+24,pts[0],12,INK,weight='bold')
for i,p in enumerate(pts[1:]): b+=t(44,y+44+i*17,p,12,INK)
foot=['Original figure, Thread Medicine. Data: Manson JE et al. JAMA 2013;310:1353–68, Figure 5 (intervention phase, ages 50–59), differences per 10,000 person-years × 0.5.',
      'Hazard ratios in the lower box: as listed in Stuenkel CA et al. Endocrine Society guideline, J Clin Endocrinol Metab 2015;100:3975–4011 (after Santen RJ et al. 2014).',
      'Context: The Menopause Society 2022 Hormone Therapy Position Statement, Menopause 2022;29:767–94.']
fy=H-14-16*(len(foot)-1)
for l in foot: b+=t(28,fy,l,10.5,FAINT); fy+=16
save('mht-risks-benefits-50s.svg',svg(W,H,b,'Risks and benefits of hormone therapy for women aged 50 to 59 in the WHI trials'))
print('y end',y+118,'H',H)
