import os,sys
OUT=sys.argv[1]
TEAL='#1F6F6B';TEAL2='#4E9B95';TEALL='#CFE5E2';GOLD='#B8762A';GOLDL='#F1E2CB';INK='#22201C';SOFT='#5B564E';FAINT='#8A847A';LINE='#E4DED2';GREY='#BDB7AC';RED='#A4432F'
FONT="font-family='Helvetica Neue,Helvetica,Arial,sans-serif'"
def svg(w,h,body,title):
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img' {FONT}><title>{title}</title><rect width='{w}' height='{h}' fill='#FFFFFF'/>{body}</svg>"
def t(x,y,s,size=14,fill=INK,anchor='start',weight='normal',style=''):
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}' {style}>{s}</text>"
def head(title,sub,w):
    return t(28,40,title,22,INK,weight='bold')+t(28,64,sub,14,SOFT)
def foot(src,h,w):
    lines=src if isinstance(src,list) else [src]
    out='';y=h-14-16*(len(lines)-1)
    for l in lines: out+=t(28,y,l,11,FAINT); y+=16
    return out
def box(x,y,w,h,fill,stroke,rx=10):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
def arrow(x1,y1,x2,y2,c=INK,dash=False,w=2):
    d=" stroke-dasharray='6 5'" if dash else ''
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{w}'{d} marker-end='url(#ah{c[1:]})'/>"
def markers(*cols):
    return "<defs>"+''.join(f"<marker id='ah{c[1:]}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='{c}'/></marker>" for c in cols)+"</defs>"
def save(name,s):
    open(os.path.join(OUT,name),'w').write(s)

# 1 Central energy regulation
W,H=960,640
b=markers(INK,TEAL,GOLD,RED)
b+=head('How the brain regulates stored energy','Signals from fat and gut converge on the hypothalamus, which sets hunger and energy use',W)
# hypothalamus box
b+=box(300,110,360,250,'#F7F4EE',LINE,14)+t(480,135,'HYPOTHALAMUS',13,SOFT,'middle','bold')
b+=box(320,150,150,62,TEALL,TEAL)+t(395,176,'POMC neurons',14,INK,'middle','bold')+t(395,196,'(arcuate nucleus)',11,SOFT,'middle')
b+=box(490,150,150,62,GOLDL,GOLD)+t(565,176,'AgRP / NPY neurons',14,INK,'middle','bold')+t(565,196,'(arcuate nucleus)',11,SOFT,'middle')
b+=box(390,268,180,70,'#FFFFFF',INK)+t(480,296,'MC4R neurons',15,INK,'middle','bold')+t(480,316,'(paraventricular nucleus)',11,SOFT,'middle')
b+=arrow(395,212,450,266,TEAL)+t(372,246,'α-MSH',12,TEAL,'middle','bold')+t(372,260,'activates',11,TEAL,'middle')
b+=arrow(565,212,510,266,RED)+t(592,246,'AgRP',12,RED,'middle','bold')+t(592,260,'blocks',11,RED,'middle')
# outputs
b+=arrow(480,340,480,398,INK)
b+=box(330,400,300,64,'#FFFFFF',INK)+t(480,426,'MC4R ON: less hunger,',14,INK,'middle','bold')+t(480,446,'more energy expenditure',14,INK,'middle','bold')
# left inputs: fat
b+=box(40,120,200,80,TEALL,TEAL)+t(140,150,'Fat tissue',15,INK,'middle','bold')+t(140,172,'leptin (long-term store)',12,SOFT,'middle')
b+=arrow(240,160,318,178,TEAL)+t(272,150,'+',16,TEAL,'middle','bold')
b+=box(40,230,200,80,TEALL,TEAL)+t(140,260,'Pancreas',15,INK,'middle','bold')+t(140,282,'insulin',12,SOFT,'middle')
b+=arrow(240,268,318,200,TEAL)
# gut inputs right
b+=box(720,110,210,80,GOLDL,GOLD)+t(825,140,'Stomach (fasting)',15,INK,'middle','bold')+t(825,162,'ghrelin: hunger',12,SOFT,'middle')
b+=arrow(720,150,642,176,GOLD)+t(683,150,'+',16,GOLD,'middle','bold')
b+=box(720,220,210,90,TEALL,TEAL)+t(825,248,'Gut after meals',15,INK,'middle','bold')+t(825,270,'GLP-1, PYY, CCK: fullness',12,SOFT,'middle')+t(825,288,'via vagus and brainstem',11,SOFT,'middle')
b+=arrow(720,250,642,200,RED)+t(690,232,'−',18,RED,'middle','bold')
b+=arrow(720,280,472,190,TEAL,dash=True)
# reward
b+=box(40,350,200,70,'#FFFFFF',LINE)+t(140,378,'Reward, stress, sleep,',12,SOFT,'middle')+t(140,396,'food environment',12,SOFT,'middle')
b+=arrow(240,385,328,420,FAINT,dash=True)
# clinical hooks
b+=box(40,490,880,92,'#F7F4EE',LINE)
b+=t(60,516,'Where this shows up in clinic',13,TEAL,weight='bold')
b+=t(60,538,'• Loss of leptin, POMC or MC4R function causes severe early-onset obesity; MC4R variants are the most common single-gene cause.',12,INK)
b+=t(60,556,'• Setmelanotide (an MC4R agonist) treats POMC, PCSK1 and LEPR deficiency and Bardet–Biedl syndrome; metreleptin treats leptin deficiency.',12,INK)
b+=t(60,574,'• GLP-1 and GIP-based medicines act on these same gut-brain signals. After diet-induced weight loss, leptin falls and ghrelin rises.',12,INK)
b+=foot('Original schematic, Thread Medicine. After Schwartz MW et al. Obesity pathogenesis: an Endocrine Society scientific statement. Endocr Rev 2017;38:267–96.',H,W)
save('energy-regulation-circuit.svg',svg(W,H,b,'Central energy regulation circuit'))

# 2 Metabolic adaptation, Biggest Loser
W,H=960,540
b=head('The body slows down after large weight loss','"The Biggest Loser" contestants (n = 14): change from baseline at end of competition and 6 years later',W)
def panel(x0,title,vals,labels,unit,maxv,color,notes):
    s=t(x0,110,title,15,INK,weight='bold')
    base=140; scale=280/maxv; bw=90
    s+=f"<line x1='{x0}' y1='{base}' x2='{x0+330}' y2='{base}' stroke='{INK}' stroke-width='1.5'/>"
    for i,(v,l,c,n) in enumerate(zip(vals,labels,color,notes)):
        x=x0+30+i*150; h=abs(v)*scale
        s+=f"<rect x='{x}' y='{base}' width='{bw}' height='{h:.1f}' fill='{c}' rx='3'/>"
        s+=t(x+bw/2,base+h+22,f"−{abs(v):g} {unit}",15,INK,'middle','bold')
        s+=t(x+bw/2,base-10,l,12,SOFT,'middle')
        if n: s+=t(x+bw/2,base+h+40,n,11,SOFT,'middle')
    return s
b+=panel(40,'Body weight',[58.3,17.3],['End (30 wk)','6 years'],'kg',60,[TEAL,TEAL2],['','41.0 kg regained'])
b+=panel(500,'Resting metabolic rate',[610,704],['End (30 wk)','6 years'],'kcal/d',740,[GOLD,GOLD],['','still lower'])
b+=box(40,450,880,44,'#F7F4EE',LINE)+t(60,477,'At 6 years most weight had returned, yet resting energy use was 704 kcal/day below baseline, about 499 kcal/day lower than body size predicts.',12,INK)
b+=foot('Original figure, Thread Medicine. Data: Fothergill E et al. Persistent metabolic adaptation 6 years after "The Biggest Loser" competition. Obesity 2016;24:1612–19.',H,W)
save('metabolic-adaptation-biggest-loser.svg',svg(W,H,b,'Metabolic adaptation after weight loss'))

# 3 Efficacy ladder
rows=[('Intensive lifestyle','Look AHEAD, 1 y',8.6,0.7,None),
('Phentermine–topiramate 15/92 mg','CONQUER, 56 wk',9.8,1.2,None),
('Semaglutide 2.4 mg','STEP 1, 68 wk',14.9,2.4,None),
('Tirzepatide 15 mg','SURMOUNT-1, 72 wk',20.9,3.1,None),
('Retatrutide 12 mg (phase 3)','TRIUMPH-1, 80 wk',25.0,3.9,None),
('Sleeve gastrectomy','PCORnet cohort, 1 y (5 y)',25.2,None,18.8),
('Roux-en-Y gastric bypass','PCORnet cohort, 1 y (5 y)',31.2,None,25.5)]
W,H=960,600
b=head('How much weight do treatments take off?','Mean % body weight lost in each trial or cohort. Grey = placebo or control. Not head-to-head.',W)
x0=330; sc=17; y=110
b+=t(x0,100,'0',11,FAINT,'middle')
for v in (10,20,30): b+=f"<line x1='{x0+v*sc}' y1='104' x2='{x0+v*sc}' y2='{110+len(rows)*58}' stroke='{LINE}'/>"+t(x0+v*sc,100,f'{v}%',11,FAINT,'middle')
for name,src,v,pl,v5 in rows:
    surg=pl is None
    c=GOLD if surg else TEAL
    b+=t(x0-14,y+20,name,14,INK,'end','bold')+t(x0-14,y+37,src,11,SOFT,'end')
    b+=f"<rect x='{x0}' y='{y+6}' width='{v*sc:.1f}' height='22' fill='{c}' rx='3'/>"+t(x0+v*sc+8,y+22,f'{v:.1f}%',13,INK,weight='bold')
    if pl is not None: b+=f"<rect x='{x0}' y='{y+31}' width='{max(pl*sc,2):.1f}' height='9' fill='{GREY}' rx='2'/>"+t(x0+pl*sc+6,y+40,f'{pl:g}%',10,FAINT)
    if v5: b+=f"<line x1='{x0+v5*sc:.1f}' y1='{y+2}' x2='{x0+v5*sc:.1f}' y2='{y+32}' stroke='{INK}' stroke-width='2.5'/>"+t(x0+v5*sc,y+44,f'5 y: {v5:g}%',10,INK,'middle')
    y+=58
b+=foot(['Original figure, Thread Medicine. Look AHEAD Diabetes Care 2007;30:1374; CONQUER Lancet 2011;377:1341; STEP 1 NEJM 2021;384:989; SURMOUNT-1 NEJM 2022;387:205;','TRIUMPH-1 NEJM 2026;395:1781; Arterburn D et al. Ann Intern Med 2018;169:741. Populations, durations and analyses differ between studies.'],H,W)
save('treatment-efficacy-ladder.svg',svg(W,H,b,'Weight loss by treatment'))

# 4 Regain after stopping
W,H=960,520
b=head('Stop the medicine, and the weight comes back','Mean % change in body weight from the start of treatment',W)
def chart(x0,title,sub,xs,series,xmax,ylo,xlabel,stopx,labels,legend):
    pw,ph=380,250; y0=130
    def X(v): return x0+v/xmax*pw
    def Y(v): return y0+(-v)/(-ylo)*ph
    s=t(x0,96,title,15,INK,weight='bold')+t(x0+pw,96,sub,11,SOFT,'end')
    lx=x0
    for name,c in legend:
        s+=f"<rect x='{lx}' y='106' width='14' height='4' fill='{c}'/>"+t(lx+20,112,name,11,SOFT); lx+=20+len(name)*6.3+18
    for g in range(0,int(-ylo)+1,5):
        s+=f"<line x1='{x0}' y1='{Y(-g):.1f}' x2='{x0+pw}' y2='{Y(-g):.1f}' stroke='{LINE}'/>"+t(x0-8,Y(-g)+4,f'{-g if g else 0}%',10,FAINT,'end')
    s+=f"<line x1='{X(stopx):.1f}' y1='{y0}' x2='{X(stopx):.1f}' y2='{y0+ph}' stroke='{FAINT}' stroke-dasharray='4 4'/>"
    for xv in xs: s+=t(X(xv),y0+ph+18,f'wk {xv}',10,FAINT,'middle')
    s+=t(x0+pw/2,y0+ph+36,xlabel,11,SOFT,'middle')
    for name,pts,c in series:
        d=' '.join(f"{'M' if i==0 else 'L'}{X(a):.1f},{Y(v):.1f}" for i,(a,v) in enumerate(pts))
        s+=f"<path d='{d}' fill='none' stroke='{c}' stroke-width='3'/>"
        for a,v in pts: s+=f"<circle cx='{X(a):.1f}' cy='{Y(v):.1f}' r='4.5' fill='{c}'/>"
    for xv,yv,txt,c,anc,dx,dy in labels: s+=t(X(xv)+dx,Y(yv)+dy,txt,12,c,anc,'bold')
    return s
b+=chart(80,'Semaglutide 2.4 mg','STEP 1 extension (n = 327)',[0,68,120],[('p',[(0,0),(68,-2.0),(120,-0.1)],GREY),('s',[(0,0),(68,-17.3),(120,-5.6)],TEAL)],120,-30,'all treatment stopped at week 68',68,
 [(68,-17.3,'−17.3%',TEAL,'start',10,18),(120,-5.6,'−5.6%',TEAL,'end',-14,-10),(120,-0.1,'−0.1%',FAINT,'end',-10,-8)],[('semaglutide, then stopped',TEAL),('placebo',GREY)])
b+=chart(530,'Tirzepatide 10–15 mg','SURMOUNT-4 (n = 670)',[0,36,88],[('o',[(0,0),(36,-20.9),(88,-9.9)],GOLD),('k',[(0,0),(36,-20.9),(88,-25.3)],TEAL)],88,-30,'all on tirzepatide to week 36, then randomized',36,
 [(36,-20.9,'−20.9%',INK,'end',-10,4),(88,-9.9,'−9.9%',GOLD,'end',-10,-10),(88,-25.3,'−25.3%',TEAL,'end',-10,22)],[('kept taking it',TEAL),('switched to placebo',GOLD)])
b+=box(40,438,880,34,'#F7F4EE',LINE)+t(60,460,'A year after stopping semaglutide, two-thirds of the lost weight had returned, and blood pressure, lipids and glucose drifted back with it.',12,INK)
b+=foot('Original figure, Thread Medicine; lines join measured time points only. Wilding JPH et al. Diabetes Obes Metab 2022;24:1553. Aronne LJ et al. JAMA 2024;331:38.',H,W)
save('regain-after-stopping.svg',svg(W,H,b,'Weight regain after stopping obesity medicine'))

# 5 Staging
W,H=960,590
b=head('Staging obesity by health, not BMI alone','Edmonton Obesity Staging System (2009) and the Lancet Commission definition (2025)',W)
stages=[('0','No obesity-related risk factors, symptoms or functional limits'),
('1','Subclinical risk factors (borderline BP, prediabetes, raised liver enzymes); mild symptoms'),
('2','Established disease: hypertension, type 2 diabetes, sleep apnea, osteoarthritis, PCOS, reflux'),
('3','End-organ damage: heart attack, heart failure, diabetes complications; significant limitations'),
('4','Severe, potentially end-stage disability from obesity-related disease')]
cols=['#E6F1EF','#CFE5E2','#F1E2CB','#E7C9A0','#D7A979']
for i,(n,d) in enumerate(stages):
    y=110+i*62; w=520
    b+=box(40,y,w,52,cols[i],LINE,8)+t(62,y+33,n,24,INK,weight='bold')
    words=d; 
    if len(d)>62:
        k=d.rfind(' ',0,62); b+=t(100,y+23,d[:k],12,INK)+t(100,y+40,d[k+1:],12,INK)
    else: b+=t(100,y+31,d,12,INK)
b+=t(40,103,'EOSS stage',12,SOFT,weight='bold')
# Lancet side
b+=t(600,103,'Lancet Commission',12,SOFT,weight='bold')
b+=box(600,110,320,64,'#FFFFFF',INK)+t(760,134,'Confirm excess adiposity',13,INK,'middle','bold')+t(760,152,'BMI plus waist or direct fat measure',11,SOFT,'middle')+t(760,166,'(BMI over 40 alone is enough)',11,SOFT,'middle')
b+=arrow(700,174,680,226,INK)+arrow(820,174,840,226,INK)
b+=box(600,230,150,120,TEALL,TEAL)+t(675,256,'Preclinical',14,INK,'middle','bold')+t(675,276,'obesity',14,INK,'middle','bold')+t(675,300,'organs and daily',11,SOFT,'middle')+t(675,315,'function preserved;',11,SOFT,'middle')+t(675,330,'risk rising',11,SOFT,'middle')
b+=box(770,230,150,120,GOLDL,GOLD)+t(845,256,'Clinical',14,INK,'middle','bold')+t(845,276,'obesity',14,INK,'middle','bold')+t(845,300,'organ dysfunction or',11,SOFT,'middle')+t(845,315,'limits in daily',11,SOFT,'middle')+t(845,330,'activities from fat',11,SOFT,'middle')
b+=t(675,374,'counsel, monitor,',11,TEAL,'middle')+t(675,388,'reduce risk',11,TEAL,'middle')
b+=t(845,374,'treat as an active',11,GOLD,'middle')+t(845,388,'chronic disease',11,GOLD,'middle')
b+=f"<path d='M570,128 L585,128 L585,224 L570,224' fill='none' stroke='{TEAL}' stroke-width='2'/>"+f"<path d='M570,236 L585,236 L585,410 L570,410' fill='none' stroke='{GOLD}' stroke-width='2'/>"
b+=box(40,430,880,100,'#F7F4EE',LINE)
b+=t(60,456,'Why it matters',13,TEAL,weight='bold')
b+=t(60,478,'• Two people with the same BMI can sit at stage 0 and stage 3. EOSS stage predicts mortality independently of BMI.',12,INK)
b+=t(60,496,'• The Commission calls BMI a screening tool, not a diagnosis, and asks clinicians to look for organ dysfunction before labelling illness.',12,INK)
b+=t(60,514,'• The brackets between the two systems are an approximate match, drawn for teaching; the systems were not designed to map one-to-one.',12,INK)
b+=foot(['Original figure, Thread Medicine. Sharma AM, Kushner RF. A proposed clinical staging system for obesity. Int J Obes 2009;33:289–95.','Rubino F et al. Definition and diagnostic criteria of clinical obesity. Lancet Diabetes Endocrinol 2025;13:221–62.'],H,W)
save('obesity-staging-eoss-lancet.svg',svg(W,H,b,'Obesity staging'))

# 6 Complications map
W,H=960,660
b=head('One disease, many organs','Conditions caused or worsened by excess adiposity, with trial evidence that treating obesity helps',W)
cx,cy=480,330
nodes=[(-1,'Type 2 diabetes','DPP lifestyle: 58% fewer cases',190,140),
(1,'Heart attack and stroke','SELECT: MACE HR 0.80 on semaglutide',770,140),
(-1,'Fatty liver (MASLD/MASH)','ESSENCE: MASH resolved 63% vs 34%',140,260),
(1,'Sleep apnea','SURMOUNT-OSA: AHI −25 to −29 vs −5/h',820,260),
(-1,'Knee osteoarthritis','TRIUMPH-4: less pain on retatrutide',140,400),
(1,'Heart failure, kidney disease',"",820,400),
(-1,'PCOS, infertility, low testosterone','',190,520),
(1,'13 cancers (IARC)','incl. endometrial, colorectal, breast',770,520),
(0,'Reflux, depression, stigma','',480,560)]
for side,name,ev,x,y in nodes:
    w=260; bx=x-w/2
    b+=f"<line x1='{cx}' y1='{cy}' x2='{x}' y2='{y}' stroke='{TEAL2}' stroke-width='1.5'/>"
    hgt=56 if ev else 40
    b+=box(bx,y-hgt/2,w,hgt,'#FFFFFF',TEAL2,8)
    if ev: b+=t(x,y-4,name,13,INK,'middle','bold')+t(x,y+15,ev,11,GOLD,'middle')
    else: b+=t(x,y+5,name,13,INK,'middle','bold')
b+=f"<circle cx='{cx}' cy='{cy}' r='78' fill='{TEAL}'/>"+t(cx,cy-6,'Excess',17,'#FFFFFF','middle','bold')+t(cx,cy+16,'adiposity',17,'#FFFFFF','middle','bold')
b+=foot(['Original figure, Thread Medicine. DPP NEJM 2002;346:393. SELECT NEJM 2023;389:2221. ESSENCE NEJM 2025;392:2089. SURMOUNT-OSA NEJM 2024;391:1193.','TRIUMPH-4 (Schnitzer TJ et al.) NEJM 2026. Lauby-Secretan B et al. Body fatness and cancer: IARC. NEJM 2016;375:794.'],H,W)
save('obesity-complications-map.svg',svg(W,H,b,'Obesity complications map'))

# 7 Body composition
W,H=960,500
b=head('What is lost: fat versus lean mass','SURMOUNT-1 DXA substudy, 72 weeks (tirzepatide n = 124, placebo n = 36)',W)
x0=60
b+=t(x0,110,'Change from baseline',15,INK,weight='bold')
items=[('Body weight',21.3,5.3),('Fat mass',33.9,8.2),('Lean mass',10.9,2.6)]
y=130
for name,tv,pv in items:
    b+=t(x0,y+18,name,13,INK,weight='bold')
    b+=f"<rect x='{x0+110}' y='{y+4}' width='{tv*8:.1f}' height='18' fill='{TEAL}' rx='3'/>"+t(x0+118+tv*8,y+18,f'−{tv:g}%',12,INK,weight='bold')
    b+=f"<rect x='{x0+110}' y='{y+26}' width='{pv*8:.1f}' height='10' fill='{GREY}' rx='2'/>"+t(x0+116+pv*8,y+35,f'−{pv:g}%',10,FAINT)
    y+=62
b+=f"<rect x='{x0+110}' y='{y+4}' width='14' height='10' fill='{TEAL}'/>"+t(x0+130,y+13,'tirzepatide',11,SOFT)+f"<rect x='{x0+220}' y='{y+4}' width='14' height='10' fill='{GREY}'/>"+t(x0+240,y+13,'placebo',11,SOFT)
# stacked composition bar
x1=560
b+=t(x1,110,'Of every 10 kg lost',15,INK,weight='bold')
b+=f"<rect x='{x1}' y='130' width='{0.75*340}' height='60' fill='{GOLD}'/>"+f"<rect x='{x1+0.75*340}' y='130' width='{0.25*340}' height='60' fill='{TEAL}'/>"
b+=t(x1+0.375*340,166,'≈ 7.5 kg fat',14,'#FFFFFF','middle','bold')+t(x1+0.875*340,166,'≈ 2.5 kg lean',12,'#FFFFFF','middle','bold')
b+=t(x1,214,'About 75% fat and 25% lean, the same split on',12,SOFT)+t(x1,230,'placebo and similar to diet-induced weight loss.',12,SOFT)
b+=box(40,350,880,104,'#F7F4EE',LINE)
b+=t(60,376,'What to do about it',13,TEAL,weight='bold')
b+=t(60,398,'• DXA "lean mass" includes water, organs and muscle, so not all of it is muscle, and a quarter lean is about what any weight loss costs.',12,INK)
b+=t(60,416,'• The risk is real for older adults, people with sarcopenia, and anyone losing weight fast: check strength and function, not just the scale.',12,INK)
b+=t(60,434,'• Keep protein adequate at every meal and do resistance training at least twice a week while losing weight.',12,INK)
b+=foot('Original figure, Thread Medicine. Data: Look M et al. Body composition changes during weight reduction with tirzepatide in SURMOUNT-1. Diabetes Obes Metab 2025;27:2720–29.',H,W)
save('body-composition-incretins.svg',svg(W,H,b,'Body composition during incretin weight loss'))
print('ok')

# 8 Weight-loss thresholds and benefits
W,H=960,680
b=head('How much weight loss does what?','Percent of body weight lost (x-axis) and the benefit seen at that level in trials and cohorts',W)
x0=300; sc=20; top=104
for v in (0,5,10,15,20,25,30):
    b+=f"<line x1='{x0+v*sc}' y1='{top}' x2='{x0+v*sc}' y2='540' stroke='{LINE}'/>"+t(x0+v*sc,top-6,f'{v}%',11,FAINT,'middle')
rows=[('Prevent type 2 diabetes','DPP, NEJM 2002',[(7,'≈7% loss: 58% fewer new cases',TEAL)],5),
('Glucose, BP, lipids','Look AHEAD, Diabetes Care 2011',[(5,'5–10%: A1c, BP, TG, HDL better',TEAL),(10,'10–15%: bigger gains',TEAL2)],5),
('Knee osteoarthritis','IDEA, JAMA 2013',[(11.4,'11.4%: less pain, better function',TEAL)],10),
('Sleep apnea','Peppard JAMA 2000; SURMOUNT-OSA',[(10,'10%: AHI −26%',TEAL),(20,'≈20%: AHI about halved',TEAL2)],10),
('Fatty liver (MASH)','Vilar-Gomez, Gastroenterology 2015',[(5,'≥5%: 58% resolve',TEAL),(10,'≥10%: 90% resolve, 45% less fibrosis',TEAL2)],5),
('Type 2 diabetes remission','DiRECT, Lancet 2018 (kg lost)',[(5,'5–10 kg: 34%',TEAL),(10,'10–15 kg: 57%',TEAL2),(15,'≥15 kg: 86%',GOLD)],5),
('Surgery-level loss','PCORnet JAMA Surg 2020; SOS 2013',[(25,'bypass: 86% remission by 5 y · SOS: deaths −29%',GOLD)],22)]
y=top+12
for name,src,pts,start in rows:
    b+=t(x0-14,y+18,name,14,INK,'end','bold')+t(x0-14,y+35,src,10.5,SOFT,'end')
    b+=f"<rect x='{x0+start*sc}' y='{y+6}' width='{(30-start)*sc}' height='8' fill='{TEALL}' rx='4'/>"
    for i,(v,lab,c) in enumerate(pts):
        b+=f"<circle cx='{x0+v*sc}' cy='{y+10}' r='7' fill='{c}'/>"
        anc='end' if v>=20 else 'start'
        dx=-10 if anc=='end' else -4
        b+=t(x0+v*sc+dx,y+32+i*0,lab,11.5,c if c!=TEAL2 else TEAL,anc,'bold') if len(pts)==1 else ''
    if len(pts)>1:
        b+=t(x0+pts[0][0]*sc-4,y+32,'   ·   '.join(l for _,l,_ in pts),11.5,TEAL,'start','bold')
    y+=60
b+=box(40,546,880,48,'#F7F4EE',LINE)+t(60,566,'Benefits start at 5% and keep growing. Blood pressure and glucose respond early; remission of diabetes, sleep apnea and MASH needs 10–15% or more.',12,INK)+t(60,584,'DiRECT counted kilograms; with a mean start weight near 100 kg, kilograms and percent are roughly the same there.',11,SOFT)
b+=foot(['Original figure, Thread Medicine. DPP NEJM 2002;346:393. Wing RR Diabetes Care 2011;34:1481. Messier SP JAMA 2013;310:1263. Peppard PE JAMA 2000;284:3015.','Malhotra A NEJM 2024;391:1193. Vilar-Gomez E Gastroenterology 2015;149:367. Lean MEJ Lancet 2018;391:541. McTigue KM JAMA Surg 2020;155:e200087.','Sjöström L J Intern Med 2013;273:219.'],H,W)
save('weight-loss-benefit-thresholds.svg',svg(W,H,b,'Weight loss thresholds and benefits'))

# 9 Incretin family
W,H=960,700
b=head('The incretin family and what comes next','Mean % weight loss in the main obesity trial (treatment-policy estimate) and US status, December 2026',W)
cols=[(40,'Class'),(250,'Medicine'),(460,'How taken'),(580,'Weight loss'),(790,'Status')]
for x,c in cols: b+=t(x,104,c.upper(),11,SOFT,weight='bold')
b+=f"<line x1='40' y1='112' x2='920' y2='112' stroke='{INK}'/>"
data=[('GLP-1 receptor agonist','Semaglutide (Wegovy)','weekly injection',14.9,'STEP 1, 68 wk','Approved 2021',TEAL),
('','Oral semaglutide 25 mg (Wegovy pill)','daily pill',13.6,'OASIS 4, 64 wk','Approved Dec 2025',TEAL),
('','Orforglipron (Foundayo), non-peptide','daily pill',11.2,'ATTAIN-1, 72 wk','Approved Apr 2026',TEAL),
('GIP + GLP-1 dual agonist','Tirzepatide (Zepbound)','weekly injection',20.9,'SURMOUNT-1, 72 wk','Approved 2023',TEAL),
('Amylin + GLP-1','Cagrilintide + semaglutide (CagriSema, Glemway)','weekly injection',20.4,'REDEFINE 1, 68 wk','Approved Dec 17, 2026',GOLD),
('GLP-1 agonist + GIP blocker','Maridebart cafraglutide (MariTide)','monthly injection',16.2,'phase 2, 52 wk (12.3–16.2%)','Phase 3 (MARITIME)',GREY),
('GIP + GLP-1 + glucagon','Retatrutide','weekly injection',25.0,'TRIUMPH-1, 80 wk','Phase 3 done; filing 2027',GREY)]
y=120; prev=None
for cls,med,route,v,tr,st,c in data:
    if cls:
        if prev is not None: b+=f"<line x1='40' y1='{y}' x2='920' y2='{y}' stroke='{LINE}'/>"
        b+=t(40,y+28,cls,13,INK,weight='bold')
    words=med.split(' (')
    b+=t(250,y+24,words[0],13,INK,weight='bold')
    if len(words)>1: b+=t(250,y+41,'('+words[1],11,SOFT)
    b+=t(460,y+28,route,12,SOFT)
    b+=f"<rect x='580' y='{y+14}' width='{v*6:.1f}' height='14' fill='{c if c!=GREY else TEAL2}' rx='3'/>"+t(586+v*6,y+26,f'{v:.1f}%',12,INK,weight='bold')+t(580,y+44,tr,10,SOFT)
    stc={'Approved':TEAL}.get(st.split()[0],GOLD)
    b+=t(790,y+28,st,11,TEAL if st.startswith('Approved') else RED,weight='bold')
    y+=58; prev=cls
b+=box(40,y+14,880,92,'#F7F4EE',LINE)
b+=t(60,y+38,'How they differ',13,TEAL,weight='bold')
b+=t(60,y+60,'• GLP-1 slows the stomach and quiets hunger in the brain. Adding GIP (tirzepatide) or amylin (cagrilintide) adds more fullness and weight loss.',12,INK)
b+=t(60,y+78,'• MariTide blocks the GIP receptor rather than activating it, yet also adds weight loss; its long half-life allows monthly dosing.',12,INK)
b+=t(60,y+96,'• Retatrutide adds glucagon, which raises energy use and clears liver fat. Trials differ in length and population, so compare with care.',12,INK)
b+=foot(['Original figure, Thread Medicine. Wilding NEJM 2021;384:989. Wharton NEJM 2025;393:1077 and 393:1796. Jastreboff NEJM 2022;387:205. Garvey NEJM 2025;393:635.','Jastreboff NEJM 2025;393:843 (MariTide). Jastreboff NEJM 2026;395:1781 (retatrutide). Status: FDA and company announcements; Glemway approved December 17, 2026.'],H,W)
save('incretin-family.svg',svg(W,H,b,'Incretin-based obesity medicines'))
