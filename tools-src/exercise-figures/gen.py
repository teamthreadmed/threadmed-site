# Draws the original SVG figures for the Exercise as medicine section of education.html.
# Usage: python3 tools-src/exercise-figures/gen.py assets/education/figures
# Every number comes from the abstract (or, for EWGSOP2, the cut-off table) of the source named in the figure footer.
import os,sys
OUT=sys.argv[1]
TEAL='#1F6F6B';TEAL2='#4E9B95';TEALL='#CFE5E2';GOLD='#B8762A';GOLDL='#F1E2CB';INK='#22201C';SOFT='#5B564E';FAINT='#8A847A';LINE='#E4DED2';GREY='#BDB7AC';RED='#A4432F';REDL='#F2D9D2';PAPER='#F7F4EE'
FONT="font-family='Helvetica Neue,Helvetica,Arial,sans-serif'"
def svg(w,h,body,title):
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}' role='img' {FONT}><title>{title}</title><rect width='{w}' height='{h}' fill='#FFFFFF'/>{body}</svg>"
def t(x,y,s,size=14,fill=INK,anchor='start',weight='normal'):
    s=s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    return f"<text x='{x}' y='{y}' font-size='{size}' fill='{fill}' text-anchor='{anchor}' font-weight='{weight}'>{s}</text>"
def head(title,sub):
    return t(28,40,title,22,INK,weight='bold')+t(28,64,sub,14,SOFT)
def foot(src,h):
    lines=src if isinstance(src,list) else [src]
    out='';y=h-14-16*(len(lines)-1)
    for l in lines: out+=t(28,y,l,11,FAINT); y+=16
    return out
def box(x,y,w,h,fill,stroke,rx=10):
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' stroke='{stroke}' stroke-width='1.5'/>"
def arrow(x1,y1,x2,y2,c=INK,w=2):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{c}' stroke-width='{w}' marker-end='url(#ah{c[1:]})'/>"
def markers(*cols):
    return "<defs>"+''.join(f"<marker id='ah{c[1:]}' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,0 L10,5 L0,10 z' fill='{c}'/></marker>" for c in cols)+"</defs>"
def lines(x,y,arr,size=12,fill=INK,anchor='start',gap=17,weight='normal'):
    return ''.join(t(x,y+i*gap,s,size,fill,anchor,weight) for i,s in enumerate(arr))
def save(name,s):
    open(os.path.join(OUT,name),'w').write(s)

# 1 Benefits map
W,H=960,650
b=head('What regular exercise does','Selected effects from trials and meta-analyses. Each tile names its source.')
tiles=[
 ('Longer life','−53%','deaths at ~10,900 vs ~3,550',['steps/day; 15 cohorts, 47,471 adults'],'Paluch 2022',TEAL,TEALL),
 ('Fitness','−13%','deaths per 1-MET higher fitness',['33 studies, 102,980 adults'],'Kodama 2009',TEAL,TEALL),
 ('Diabetes prevention','−58%','new diabetes with lifestyle',['~7% weight loss + 150 min/wk','vs placebo, 2.8 years'],'DPP 2002',TEAL,TEALL),
 ('Visceral fat','−6.1%','VAT with exercise, even with',['no weight loss (diet: −1.1%)'],'Verheggen 2016',GOLD,GOLDL),
 ('Muscle','+1.1 kg','lean mass with resistance training',['adults 50+, 49 studies;','more volume, more gain'],'Peterson 2011',GOLD,GOLDL),
 ('Falls','−23%','rate of falls, any exercise;',['−34% balance + resistance','(age 60+, 108 RCTs)'],'Sherrington 2019',GOLD,GOLDL),
 ('Fractures from falls','−27%','people with fall fractures',['low-certainty evidence'],'Sherrington 2019',GOLD,GOLDL),
 ('Feel, sleep, function','Better','mood, sleep, physical function,',['cognition: strong evidence','behind US guidelines'],'PAG 2018',TEAL,TEALL)]
for i,(name,big,cap,extra,src,c,cl) in enumerate(tiles):
    col=i%4;row=i//4;x=28+col*228;y=92+row*232
    b+=box(x,y,212,212,cl,c,12)
    b+=t(x+16,y+30,name,15,INK,weight='bold')
    b+=t(x+16,y+86,big,40,c,weight='bold')
    b+=t(x+16,y+116,cap,12,INK)+lines(x+16,y+133,extra,12,SOFT)
    b+=t(x+16,y+196,src,11,FAINT)
b+=foot(['Original figure, Thread Medicine. Paluch AE Lancet Public Health 2022;7:e219. Kodama S JAMA 2009;301:2024. Knowler WC NEJM 2002;346:393.','Verheggen RJ Obes Rev 2016;17:664. Peterson MD Med Sci Sports Exerc 2011;43:249. Sherrington C Cochrane 2019;CD012424. Piercy KL JAMA 2018;320:2020.','Steps and fitness data are observational: they show association, not proof of cause.'],H)
save('exercise-benefits-map.svg',svg(W,H,b,'Benefits of regular exercise'))

# 2 Steps and fitness
W,H=960,560
b=head('Steps and fitness predict survival','Left: hazard of death by daily steps. Right: low fitness compared with classic risk factors.')
# left panel: steps HR bars
x0=60;base=420;sc=260
b+=t(x0,104,'Daily steps (quartile median)',15,INK,weight='bold')+t(x0,122,'Hazard ratio for death vs fewest steps',11,SOFT)
b+=f"<line x1='{x0}' y1='{base}' x2='{x0+380}' y2='{base}' stroke='{INK}' stroke-width='1.5'/>"
b+=f"<line x1='{x0}' y1='{base-sc}' x2='{x0+380}' y2='{base-sc}' stroke='{LINE}' stroke-dasharray='4 4'/>"+t(x0+380,base-sc-6,'1.0 = reference',10,FAINT,'end')
for i,(steps,hr) in enumerate([('3,553',1.0),('5,801',0.60),('7,842',0.55),('10,901',0.47)]):
    x=x0+18+i*92;h=hr*sc;c=GREY if i==0 else TEAL
    b+=f"<rect x='{x}' y='{base-h:.1f}' width='64' height='{h:.1f}' fill='{c}' rx='3'/>"
    b+=t(x+32,base-h-8,f'{hr:.2f}',14,INK,'middle','bold')+t(x+32,base+20,steps,12,SOFT,'middle')
b+=t(x0+190,base+40,'Benefit levels off at 6,000–8,000 steps (age 60+)',11,SOFT,'middle')+t(x0+190,base+55,'and 8,000–10,000 steps (under 60)',11,SOFT,'middle')
# right panel: fitness vs risk factors
x1=540
b+=t(x1,104,'Treadmill fitness (122,007 adults)',15,INK,weight='bold')+t(x1,122,'Adjusted hazard ratio for death',11,SOFT)
rows=[('Low vs elite fitness',5.04,RED),('Below vs above average fitness',1.41,GOLD),('Smoking',1.41,GREY),('Diabetes',1.40,GREY),('Coronary disease',1.29,GREY)]
y=150;s2=62
for name,hr,c in rows:
    b+=t(x1,y+14,name,12,INK,weight='bold')
    b+=f"<rect x='{x1}' y='{y+22}' width='{hr*s2:.1f}' height='18' fill='{c}' rx='3'/>"+t(x1+hr*s2+8,y+36,f'{hr:.2f}',13,INK,weight='bold')
    y+=52
b+=box(x1,y+6,380,46,PAPER,LINE)+lines(x1+14,y+25,['No upper limit of benefit was seen: the fittest','had the lowest risk, including adults over 70.'],12,INK)
b+=foot(['Original figure, Thread Medicine. Paluch AE et al. Daily steps and all-cause mortality: meta-analysis of 15 cohorts. Lancet Public Health 2022;7:e219–28.','Mandsager K et al. Cardiorespiratory fitness and long-term mortality. JAMA Netw Open 2018;1:e183605. Observational associations.'],H)
save('steps-fitness-mortality.svg',svg(W,H,b,'Daily steps, fitness and mortality'))

# 3 Body composition basics
W,H=960,615
b=head('Body composition: what the scale cannot see','Weight is fat, lean tissue and bone. Where fat sits matters as much as how much there is.')
# stacked bar: DXA three compartments (illustrative)
x0=40;y0=110;bh=300
b+=t(x0,100,'DXA splits weight into 3 parts',14,INK,weight='bold')
parts=[('Fat mass',0.36,GOLD),('Lean soft tissue',0.60,TEAL),('Bone mineral',0.04,INK)]
yy=y0+10
for name,f,c in parts:
    h=f*bh
    b+=f"<rect x='{x0}' y='{yy:.1f}' width='90' height='{h:.1f}' fill='{c}'/>"
    b+=t(x0+104,yy+h/2+4,name,13,INK,weight='bold')
    yy+=h
b+=lines(x0+104,yy-80,['= muscle + organs +','water, not muscle alone'],11,SOFT,gap=15)
b+=t(x0,yy+24,'Proportions illustrative',11,FAINT)
# fat depots
x1=330
b+=t(x1,100,'Where fat is stored',14,INK,weight='bold')
dep=[('Subcutaneous','under the skin; hips, thighs, belly','lower risk; can act as a safe store',TEALL,TEAL),
     ('Visceral (VAT)','around gut organs, inside the abdomen','drives insulin resistance, lipids, inflammation',GOLDL,GOLD),
     ('Ectopic','liver, muscle, heart, pancreas','fatty liver, diabetes, atherosclerosis',REDL,RED)]
y=116
for n,where,risk,cl,c in dep:
    b+=box(x1,y,280,92,cl,c)+t(x1+14,y+26,n,14,INK,weight='bold')+t(x1+14,y+48,where,11,SOFT)+t(x1+14,y+68,risk,11,INK)
    y+=104
# same BMI
x2=650
b+=t(x2,100,'Same BMI, different body',14,INK,weight='bold')
def person(cx,fat,label,sub):
    s=f"<circle cx='{cx}' cy='150' r='18' fill='{GREY}'/>"
    w=72+fat*36
    s+=f"<rect x='{cx-w/2}' y='172' width='{w}' height='120' rx='{w/3:.0f}' fill='{GOLDL}' stroke='{GOLD}' stroke-width='1.5'/>"
    m=34+(1-fat)*24
    s+=f"<rect x='{cx-m/2}' y='182' width='{m}' height='100' rx='{m/3:.0f}' fill='{TEAL}' opacity='.85'/>"
    s+=f"<rect x='{cx-14}' y='292' width='10' height='60' fill='{GREY}'/><rect x='{cx+4}' y='292' width='10' height='60' fill='{GREY}'/>"
    s+=t(cx,376,label,13,INK,'middle','bold')+t(cx,394,sub,11,SOFT,'middle')
    return s
b+=person(720,0.2,'More muscle','BMI 28')+person(860,1.0,'More fat, less muscle','BMI 28')
b+=t(x2,416,'Gold = fat, teal = lean (schematic)',11,FAINT)
# indices
b+=box(40,452,880,92,PAPER,LINE)
b+=t(60,478,'Numbers worth knowing on a DXA report',13,TEAL,weight='bold')
b+=t(60,500,'• Fat mass index (FMI) = fat kg ÷ height m². Better than BMI for adiposity.     • VAT mass or area: visceral fat estimate.',12,INK)
b+=t(60,520,'• Appendicular lean mass index (ALMI) = arm + leg lean kg ÷ height m²; low is below 7.0 (men) or 5.5 kg/m² (women) on EWGSOP2.',12,INK)
b+=foot(['Original schematic, Thread Medicine. Neeland IJ et al. Visceral and ectopic fat: a position statement. Lancet Diabetes Endocrinol 2019;7:715.','ALMI cut-offs: Cruz-Jentoft AJ et al. EWGSOP2. Age Ageing 2019;48:16.'],H)
save('body-composition-basics.svg',svg(W,H,b,'Body composition basics'))

# 4 Sarcopenia EWGSOP2
W,H=960,575
b=markers(INK)
b+=head('Sarcopenia: find, assess, confirm, grade','EWGSOP2 pathway (2019). Low strength comes first; low muscle mass confirms it.')
steps=[('FIND','Case-finding',['Clinical suspicion, or','SARC-F score ≥ 4'],PAPER,FAINT),
       ('ASSESS','Low strength = probable',['Grip < 27 kg (men)','Grip < 16 kg (women)','or 5 chair rises > 15 s'],GOLDL,GOLD),
       ('CONFIRM','Low muscle = sarcopenia',['ASM < 20 kg (m) / < 15 kg (w)','or ASM/ht² < 7.0 (m)','or < 5.5 kg/m² (w), by DXA'],TEALL,TEAL),
       ('SEVERITY','Low performance = severe',['Gait speed ≤ 0.8 m/s','SPPB ≤ 8; TUG ≥ 20 s','400 m walk ≥ 6 min or not done'],REDL,RED)]
for i,(tag,title,body,cl,c) in enumerate(steps):
    x=28+i*230
    b+=box(x,100,206,200,cl,c,12)
    b+=t(x+16,128,tag,12,c,weight='bold')+t(x+16,152,title,14,INK,weight='bold')
    b+=lines(x+16,184,body,12,INK,gap=20)
    if i<3: b+=arrow(x+208,200,x+228,200,INK)
b+=box(28,326,904,150,PAPER,LINE)
b+=t(48,352,'In clinic',13,TEAL,weight='bold')
b+=lines(48,376,['• Strength falls faster than mass with age, which is why grip and chair rises come before the scan.',
 '• DXA lean mass includes water: fluid shifts, heart failure or kidney disease can inflate it. Use the same scanner each time.',
 '• Rapid weight loss (including on GLP-1 medicines) after 60, low protein, inactivity and illness are the main drivers to look for.',
 '• Treatment is progressive resistance training plus enough protein (1.0–1.2 g/kg/day, more if ill). No drug is approved for sarcopenia.'],12,INK,gap=22)
b+=foot(['Original figure, Thread Medicine. Cut-offs from Cruz-Jentoft AJ et al. Sarcopenia: revised European consensus (EWGSOP2). Age Ageing 2019;48:16–31.','Protein: Bauer J et al. PROT-AGE. J Am Med Dir Assoc 2013;14:542.','ASM = appendicular skeletal muscle mass; SPPB = Short Physical Performance Battery; TUG = Timed Up and Go.'],H)
save('sarcopenia-ewgsop2.svg',svg(W,H,b,'Sarcopenia diagnosis pathway'))

# 5 Visceral fat
W,H=960,560
b=head('Visceral fat: the depot that matters most','Visceral and ectopic fat predict heart and metabolic disease beyond BMI.')
# cross-section schematic
cx,cy=190,270
b+=f"<ellipse cx='{cx}' cy='{cy}' rx='150' ry='110' fill='{GOLDL}' stroke='{GOLD}' stroke-width='2'/>"
b+=f"<ellipse cx='{cx}' cy='{cy}' rx='118' ry='82' fill='#E9DCC8' stroke='{RED}' stroke-width='2'/>"
b+=f"<ellipse cx='{cx}' cy='{cy}' rx='118' ry='82' fill='{GOLD}' opacity='.35'/>"
for dx,dy,r in [(-50,-20,22),(10,-35,20),(55,0,24),(-20,25,20),(30,40,18)]:
    b+=f"<circle cx='{cx+dx}' cy='{cy+dy}' r='{r}' fill='#FFFFFF' stroke='{SOFT}' stroke-width='1'/>"
b+=f"<ellipse cx='{cx}' cy='{cy+70}' rx='26' ry='16' fill='{GREY}'/>"
b+=t(cx,140,'Abdomen in cross-section',13,INK,'middle','bold')
b+=t(cx,400,'Outer ring: subcutaneous fat',12,GOLD,'middle','bold')+t(cx,418,'Inside the wall, around organs: visceral fat',12,RED,'middle','bold')
# measure column
x1=380
b+=t(x1,104,'How to measure it',15,INK,weight='bold')
meas=[('CT or MRI','reference standard; research use'),('DXA VAT','estimate on a body-composition scan'),
      ('Waist circumference','> 102 cm men, > 88 cm women (ATP III)'),('Waist-to-height ratio','0.5 or more = central adiposity (NICE)')]
y=120
for n,d in meas:
    b+=box(x1,y,260,52,PAPER,LINE)+t(x1+12,y+22,n,13,INK,weight='bold')+t(x1+12,y+40,d,11,SOFT); y+=62
# lowering
x2=670
b+=t(x2,104,'What lowers it',15,INK,weight='bold')
b+=t(x2,128,'117 studies, 4,815 people',11,SOFT)
sc=22;base=150
for i,(lab,v,c) in enumerate([('Exercise, no weight loss',6.1,TEAL),('Diet, no weight loss',1.1,GREY)]):
    y=base+i*60
    b+=t(x2,y+14,lab,12,INK,weight='bold')+f"<rect x='{x2}' y='{y+22}' width='{v*sc:.1f}' height='20' fill='{c}' rx='3'/>"+t(x2+v*sc+8,y+37,f'−{v}% VAT',13,INK,weight='bold')
b+=lines(x2,300,['With diet, VAT falls in step with','weight (R² 0.74). With exercise the','link is looser (R² 0.45): VAT can fall','while the scale barely moves.'],12,INK,gap=18)
b+=box(380,410,550,64,PAPER,LINE)+lines(396,434,['Clinical point: judge exercise by waist, fitness and VAT, not by weight alone.','GLP-1 medicines and surgery also lower visceral and liver fat.'],12,INK,gap=20)
b+=foot(['Original figure, Thread Medicine. Neeland IJ et al. Lancet Diabetes Endocrinol 2019;7:715. Ross R et al. Waist circumference as a vital sign. Nat Rev Endocrinol 2020;16:177.','Verheggen RJ et al. Exercise versus hypocaloric diet and VAT: meta-analysis. Obes Rev 2016;17:664. NCEP ATP III 2002. NICE obesity guideline update 2022.'],H)
save('visceral-fat.svg',svg(W,H,b,'Visceral fat'))

# 6 Exercise prescription
W,H=960,500
b=head('The exercise prescription','US Physical Activity Guidelines (2018) and protein for older adults (PROT-AGE)')
cards=[('Aerobic','150–300 min/wk moderate',['or 75–150 min/wk vigorous','Brisk walk: can talk,','not sing','Any amount counts'],TEAL,TEALL),
       ('Strength','2 or more days/wk',['All major muscle groups','Add load over time','Matters most after 60','and during weight loss'],GOLD,GOLDL),
       ('Balance','Older adults',['Part of a mixed program','Tai chi, single-leg stands','Cuts falls by about','a quarter'],TEAL,TEALL),
       ('Protein','1.0–1.2 g/kg/day (65+)',['1.2 g/kg or more if active','1.2–1.5 g/kg if ill','Less if eGFR under 30','and not on dialysis'],GOLD,GOLDL)]
for i,(n,big,body,c,cl) in enumerate(cards):
    x=28+i*230
    b+=box(x,96,206,220,cl,c,12)+t(x+16,126,n,16,c,weight='bold')+t(x+16,154,big,13,INK,weight='bold')+lines(x+16,186,body,12,INK,gap=22)
b+=box(28,340,904,90,PAPER,LINE)
b+=t(48,366,'Move more, sit less',13,TEAL,weight='bold')
b+=lines(48,390,['The least active gain the most from small increases. Start below the target and build: a 10-minute walk after meals,',
 'two short strength sessions a week, then add time and load. Check grip strength, chair rises and waist, not just weight.'],12,INK,gap=20)
b+=foot(['Original figure, Thread Medicine. Piercy KL et al. The Physical Activity Guidelines for Americans. JAMA 2018;320:2020–28.','Bauer J et al. Optimal dietary protein intake in older people: PROT-AGE position paper. J Am Med Dir Assoc 2013;14:542–59.'],H)
save('exercise-prescription.svg',svg(W,H,b,'Exercise prescription'))
