from PIL import Image, ImageDraw, ImageFont
import textwrap, os
W,H=2400,1900
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(s,b=True): return ImageFont.truetype(FB if b else FR,s)
img=Image.new("RGB",(W,H),(255,248,238)); d=ImageDraw.Draw(img)
LIL=(123,79,166); DLIL=(74,42,110); PLIL=(239,230,250); INK=(24,22,38); YEL=(255,205,64); TEAL=(0,128,128); RED=(196,42,42); ORG=(232,116,32)
def rr(box,fill,rad=14,outline=None,width=2): d.rounded_rectangle(box,radius=rad,fill=fill,outline=outline,width=width)
def txt(x,y,s,size=22,col=INK,b=True,anchor=None): d.text((x,y),s,font=f(size,b),fill=col,anchor=anchor)
def wrap(x,y,s,width_chars,size=21,col=INK,b=False,lh=None,maxlines=9):
    lh=lh or size+5
    for i,line in enumerate(textwrap.wrap(s,width=width_chars)[:maxlines]):
        txt(x,y+i*lh,line,size,col,b)
    return y+min(maxlines,len(textwrap.wrap(s,width=width_chars)))*lh
# ticker atas
d.rectangle([0,0,W,46],fill=(18,14,34))
txt(24,8,"LIVE TICKER  •  HORMUZ CLAIM UNVERIFIED  •  US PAYROLLS -6,000  •  RBI 6.00%  •  BITCOIN ~$51,100 FRI SNAPSHOT  •  BRENT ~$93  •  GOLD ~$3,735/OZ",24,(255,255,255))
# masthead lilac, tanggal besar kiri
d.rectangle([0,46,W,212],fill=LIL)
for i in range(12): d.ellipse([1500+i*82,58+(i%3)*38,1562+i*82,120+(i%3)*38],fill=(146,103,190))
rr([22,62,650,196],YEL,16)
txt(42,70,"FRIDAY",54,DLIL); txt(330,70,"4 DEC",54,DLIL); txt(42,132,"2026  •  WORLD EDITION",34,DLIL)
txt(700,66,"THE WORLD TODAY",78,(255,255,255)); txt(704,152,"41 verified stories  •  two sources each  •  dates checked",30,(240,230,255),False)
txt(2050,78,"No. 41",44,YEL); txt(2050,132,"LILAC",30,(255,255,255))
# strip angka tengah
d.rectangle([0,212,W,276],fill=(255,255,255)); d.line([0,276,W,276],fill=LIL,width=5)
nums=[("64","Papua+Kendari toll"),("-6,000","US Nov payrolls"),("6.00%","India repo rate"),("~$51,100","Bitcoin Fri"),("23 yrs","Yoon sentence"),("8,700t","N.Korea sub"),("3.2%","OECD 2026 growth"),("$93","Brent snapshot")]
for i,(n,l) in enumerate(nums):
    x=28+i*298; txt(x,218,n,36,RED if i%2==0 else DLIL); txt(x,254,l,18,INK,False)
    if i: d.line([x-14,222,x-14,268],fill=(210,195,230),width=3)
# HERO tengah-kiri: Hormuz CLAIM
rr([20,292,1560,724],(255,255,255),18,LIL,4)
d.rectangle([20,292,1560,348],fill=RED)
txt(42,302,"05  IRAN · HORMUZ",30,(255,255,255)); txt(1120,300,"CLAIM — NOT VERIFIED",30,YEL)
txt(42,360,"IRGC CLAIMS THREE",52,INK); txt(42,416,"TANKERS HIT MINES",52,INK); txt(42,472,"AND BURNED OVERNIGHT",44,RED)
wrap(42,528,"IRGC claimed Friday three tankers struck mines overnight in the Strait of Hormuz and caught fire — two north of Khasab, one near Musandam. No ship names or casualties were given; the claim is not independently verified. Distinct from a similar claim on 1 Dec and a one-tanker claim on 3 Dec.",62,22,INK,False,27,5)
txt(42,688,"AP · Arab News  |  Status: CLAIM",22,DLIL)
# hero scene: sea, tankers, mines, flames
sx,sy=900,360; rr([sx,sy,1536,700],(173,216,235),14)
d.rectangle([sx,sy+210,1536,700],fill=(24,105,150))
for i in range(9): d.arc([sx+20+i*68,sy+225+(i%3)*28,sx+90+i*68,sy+265+(i%3)*28],0,180,fill=(170,225,245),width=4)
txt(sx+22,sy+14,"STRAIT OF HORMUZ",26,DLIL); txt(sx+22,sy+48,"Khasab ↑   Musandam →",21,INK,False)
for i,(tx,ty) in enumerate([(sx+55,sy+150),(sx+255,sy+185),(sx+450,sy+140)]):
    d.polygon([(tx,ty+70),(tx+150,ty+70),(tx+128,ty+98),(tx+22,ty+98)],fill=(35,35,55))
    d.rectangle([tx+18,ty+42,tx+132,ty+70],fill=(220,90,40)); d.rectangle([tx+112,ty+12,tx+140,ty+42],fill=(245,245,245))
    for j in range(4): d.polygon([(tx+35+j*24,ty+42),(tx+47+j*24,ty+2-j*4),(tx+60+j*24,ty+42)],fill=YEL if j%2 else ORG)
    d.ellipse([tx+58,ty+112,tx+92,ty+146],fill=(20,20,30)); 
    for a in range(8):
        import math; d.line([tx+75,ty+129,tx+75+24*math.cos(a*0.785),ty+129+24*math.sin(a*0.785)],fill=(20,20,30),width=5)
txt(sx+22,sy+312,"3 claimed tankers  •  mines alleged",20,(255,255,255))
# 13 kartu tengah: hero=05 + 12 kartu grid 3x4
cards=[
("01","INDONESIA · PAPUA","PAPUA TOLL: 64 TOTAL","Police said Friday 62 died in Papua plus 2 in Kendari (64 in the series), 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest was 1–2 Dec.","Reuters · AP | OFFICIAL",RED),
("02","RUSSIA · NUCLEAR","SAROV BLAST KILLS FIVE","Five staff died at the Sarov nuclear-weapons research centre Thu night 3 Dec, disclosed Friday. Conventional ammo exploded; radiation normal, no public threat.","Reuters · AP | OFFICIAL",ORG),
("03","UKRAINE · WAR","EXPLOSIVES PLANT HIT","Ukraine said it struck the Sverdlov explosives plant in Dzerzhinsk overnight to Friday; Arsenal No.53 also targeted, two industrial sites damaged — governor.","Reuters · Ukraine General Staff | REPORTED",TEAL),
("04","GAZA · AID","GAZA: 'DISASTER ZONES'","Gaza winter emergency committee Friday urged relocation to higher ground. 22,500 tents flooded/damaged was announced Thu; a 5-year-old drowned Wed.","Anadolu · ANTARA | REPORTED",LIL),
("06","RUSSIA · UK/FRANCE","TRANSCRIPT ROW GROWS","UK ambassador Nigel Casey went to Russia's MFA Friday, calling the Burnham–Macron transcript fake; France summoned a senior Russian official in Paris.","Reuters · AP | CONFIRMED",DLIL),
("07","UNITED STATES · JOBS","US PAYROLLS FALL 6,000","November payrolls fell 6,000 vs +90,000 expected (Fri release); jobless rate 4.1%→4.0% as labour force shrank. October revised to +144,000.","Reuters · BLS | OFFICIAL",RED),
("08","INDIA · RATES","RBI RAISES TO 6.00%","RBI Friday raised repo rate 50bp, 5.50%→6.00%, MPC vote 5–1. October retail inflation 6.09%, above 6% ceiling; stance 'calibrated tightening'.","RBI · Reuters | OFFICIAL",ORG),
("09","MARKETS · CRYPTO","BITCOIN TESTS $50,000","Bitcoin tested $50,000 Friday, near $51,100, lowest since Aug 2024 (CoinDesk). US spot BTC ETFs lost $715.6m Thursday. Friday snapshot, not close.","CoinDesk · Reuters | TODAY",TEAL),
("10","TECH · OPENAI","OPENAI ~$50BN, FLAT","WSJ reported Friday annualised revenue to November ~$50bn, flat ~2 months, ~20% below Q4 internal target; Nvidia fell ~4% in early trade.","WSJ · Investopedia | REPORTED",LIL),
("11","SOUTH KOREA · COURTS","YOON CUT TO 23 YEARS","Seoul appeals court Friday cut Yoon Suk Yeol 30→23 years over drones to North Korea as 2024 martial-law pretext; Kim 23 years, Yeo 10 years.","Reuters · Yonhap | CONFIRMED",DLIL),
("12","NORTH KOREA · SUBMARINE","NUCLEAR SUB NEARS END","South Korean military intelligence disclosed Friday: exterior of North Korea's first nuclear-powered sub, called 8,700 tons, in final construction stage.","Reuters · Yonhap | REPORTED",RED),
("13","SAUDI ARABIA · HOUTHI","MISSILE INTERCEPTED","Saudi air defence intercepted a Houthi cruise missile toward the Riyadh region Friday, second straight night. Debris injuring four was Thursday.","Al Jazeera · Gulf News/SPA | REPORTED",ORG),
]
for idx,(num,cat,head,body,src,col) in enumerate(cards):
    cx=20+(idx%3)*520; cy=740+(idx//3)*208
    rr([cx,cy,cx+500,cy+194],(255,255,255),12,col,3); d.rectangle([cx,cy,cx+500,cy+38],fill=col)
    txt(cx+14,cy+5,f"{num}  {cat}",21,(255,255,255))
    # mini scene icon right of headline
    d.ellipse([cx+430,cy+48,cx+482,cy+100],fill=PLIL,outline=col,width=3); txt(cx+456,cy+60,num,24,col,True,"ma")
    wrap(cx+14,cy+44,head,26,25,INK,True,29,1)
    wrap(cx+14,cy+78,body,47,18,INK,False,22,4)
    txt(cx+14,cy+170,src,17,DLIL)
# kolom kanan ALSO 14-41
rr([1580,292,2380,1568],PLIL,16,LIL,4); d.rectangle([1580,292,2380,340],fill=DLIL)
txt(1602,300,"ALSO TODAY  14–41",30,(255,255,255)); txt(2050,304,"28 more stories",22,YEL,False)
also=[
"OECD lifts global growth to 3.2% in 2026, 3.3% in 2027–28, published Fri — OECD · Reuters",
"EU anti-subsidy duties Fri: China tyres 23.89–24.01%, light thermal paper 28.8–70.5%, 5 yrs — Reuters · MLex",
"Mercosur leaders meet Montevideo Fri amid Milei–Lula tension, trade debate — Reuters · CNA",
"Abby Choi's ex-husband + 2 ex-in-laws guilty Fri in Hong Kong, life jail — AP · BBC",
"Ethiopia parliament Fri approves proclamation: amended constitution effective 8 Dec — Abay Times/Fana · EBC",
"France + UK lead Paris talks Fri, ~40 nations, Russia 'shadow fleet' sanctions — Reuters · Le Monde",
"Estonia FM Tsahkna, interview out Fri: would close Baltic to Russia if EU/NATO attacked — RND · DW",
"Kyiv mayor Fri: day of mourning; city sometimes 700MW of 1,600MW needed — Reuters · SRN",
"Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi, official training accident — SANA · MEE",
"Trump Fri: does not expect Putin at G20 Florida 14–15 Dec; Russia sends senior official — AP · NY Post",
"John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m fine, outcome unconfirmed — Reuters · AP",
"Japan weighs 5-yr defence budget ~¥70tn / $439bn vs current ¥43tn plan; not final — Reuters · Traders Union",
"France Fri to back EU authorisation of Tesla assisted driving, vote 15 Dec — Reuters · CryptoBriefing",
"Six EU public banks plan defence infrastructure funds ≥€500m, two funds possible 2027 — Reuters · Euronext",
"Tesla starts sending assisted-driving upgrade to some China models Fri; ready 2–6 wks — Reuters · CarNewsChina",
"Kioxia files draft US listing registration Fri; buyback up to 25%, ¥2.2tn — Reuters · Morningstar",
"AirAsia Fri: mandatory carbon surcharge RM2–RM15, intl flights from 15 Jan — Reuters · AFP",
"Sensex closes Fri +429.57 / 0.52% at 83,796.94; Nifty +50.40 to 25,698.90 — BusinessLine · TradeBrains",
"Europe opens weaker Fri: STOXX 600 -0.25% to 654.91 at 08:00 GMT after 6 rises — Reuters · Sharecast",
"Brent ~$93, gold ~$3,735/oz Fri snapshot amid US–Iran tension, safe haven — Moneycontrol · BusinessLine",
"Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292 — BBC · F1i",
"Real Madrid Fri extend captain Fede Valverde contract to 30 June 2031 — Real Madrid · Reuters",
"Andhra chase 204/5 beat Punjab 203/8 by 5 wkts, first Syed Mushtaq Ali final Fri — IANS · UniqueScores",
"BCCI Fri: KL Rahul replaces Shreyas Iyer as India ODI vice-captain vs Sri Lanka 13–27 Dec — Reuters · ESPNcricinfo",
"Captain Amarinder Singh quits BJP, returns to Congress Fri after 5 years — BusinessLine · Devdiscourse",
"Esther Wanja Muthoni back in Kenya Fri with baby after Saudi lashing verdict overturned 28 Nov — People Daily · PS Sing'Oei",
"M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Islands, depth 10km — USGS · Earth Alerts",
"Baroda beat Vidarbha by 7 wkts Fri, 167/3 chasing 162; face Andhra in Sunday final — Hollywoodbets · TechWordNews",
]
y=350
for i,s in enumerate(also):
    txt(1598,y,f"{14+i}",19,RED); wrap(1642,y,s,62,18,INK,False,21,2); y+=43
    if i<27: d.line([1598,y-3,2362,y-3],fill=(205,190,228),width=1)
# DATECHECK kiri bawah
rr([20,1584,760,1878],(18,24,52),16); txt(42,1598,"DATE CHECK — NOT FRIDAY NEWS",28,YEL)
dc=["• González returned to Venezuela Thu 3 Dec","• Kyiv mall attack killing four = Thu 3 Dec","• Hormuz one-tanker claim = Thu 3 Dec; similar 3-claim = 1 Dec","• Gaza 22,500 tents announced Thu; child drowned Wed 2 Dec","• Houthi debris injuring four in Riyadh = Thu 3 Dec","• Sarov blast Thu night, disclosed Friday"]
for i,s in enumerate(dc): txt(42,1644+i*36,s,21,(255,255,255),False)
# tengah bawah: how to read
rr([780,1584,1560,1878],(255,255,255),16,LIL,3); txt(802,1598,"HOW TO READ THIS PAGE",28,DLIL)
wrap(802,1642,"CLAIM = alleged, not independently verified. OFFICIAL = authority data. REPORTED = sourced reporting. Numbers keep their meaning: -6,000 is November payroll change; ~$51,100 is a Friday Bitcoin snapshot, not a close; 64 is the Papua+Kendari series total.",66,21,INK,False,27,6)
txt(802,1836,"Sources on every story  •  41 stories  •  Friday 4 Dec 2026",20,RED)
# peta kanan bawah
rr([1580,1584,2380,1878],(190,226,238),16,TEAL,3); txt(1602,1596,"WORLD MAP — WHERE IT HAPPENED",26,DLIL)
# continent blobs
for box in [(1640,1680,1840,1790),(1880,1650,2080,1760),(2100,1700,2320,1840),(1960,1790,2140,1860)]:
    d.ellipse(box,fill=(146,196,150),outline=TEAL,width=3)
pins=[(1760,1720,"07 US"),(1980,1690,"03 UA"),(2050,1760,"05 Hormuz"),(2180,1720,"08 India"),(2280,1800,"01 Papua"),(2130,1825,"11 Seoul"),(1920,1810,"04 Gaza")]
for x,yy,label in pins:
    d.ellipse([x-11,yy-11,x+11,yy+11],fill=RED,outline=(255,255,255),width=3); txt(x+15,yy-12,label,19,INK)
txt(1602,1846,"Pins = main-story locations  •  lilac edition",19,DLIL,False)
txt(42,1870,"",10,INK)
out=os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")
img.save(out); print(out,img.size)
