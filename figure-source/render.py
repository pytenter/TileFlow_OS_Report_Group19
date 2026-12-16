"""Editable vector illustrations for the TileFlow OS report. Run with Python 3 + reportlab."""
from pathlib import Path
from math import hypot
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont

OUT = Path(__file__).resolve().parents[1] / 'diagrams'
OUT.mkdir(exist_ok=True)
regular, bold = 'Helvetica','Helvetica-Bold'
for folder, names in [
    ('/System/Library/Fonts/Supplemental', ('Arial.ttf','Arial Bold.ttf')),
    ('C:/Windows/Fonts', ('arial.ttf','arialbd.ttf')),
    ('/usr/share/fonts/truetype/liberation2', ('LiberationSans-Regular.ttf','LiberationSans-Bold.ttf'))]:
    if all((Path(folder)/n).exists() for n in names):
        regular,bold='FlowText','FlowBold'
        for tag,n in zip((regular,bold),names):
            fm.registerFont(TTFont(tag, str(Path(folder)/n)))
        break

INK='#183449'; W='#FFFFFF'
# Dark title, border, body, header tint.
B=('#235F7D','#5490AC','#EFF7FB','#DAEDF7')
P=('#65538B','#9381B4','#F5F2FA','#E9E2F4')
G=('#2C7259','#65A184','#EFF7F2','#D8EBE1')
Y=('#895C1B','#CC9B45','#FFF8E9','#FFEDBC')
R=('#9C4839','#C67E6B','#FCF1EC','#F8DED4')
S=('#486174','#91A9B7','#F3F6F8','#E4EDF2')
def start(name,h,title):
    global c,H
    H=h
    c=Canvas(str(OUT/(name+'.pdf')),pagesize=(860,H),invariant=1)
    c.setTitle(title); c.setAuthor('TileFlow OS / Group 19')
    c.setLineJoin(1); c.setLineCap(1)
def done():
    c.showPage(); c.save()
def paint(fill,stroke,lw=2):
    if fill:c.setFillColor(HexColor(fill))
    if stroke:c.setStrokeColor(HexColor(stroke))
    c.setLineWidth(lw)
def box(x,y,w,h,fill,stroke=None,r=8,lw=2):
    paint(fill,stroke,lw); c.roundRect(x,H-y-h,w,h,r,stroke=int(bool(stroke)),fill=int(bool(fill)))
def circle(x,y,r,fill,stroke=None,lw=2):
    paint(fill,stroke,lw); c.circle(x,H-y,r,stroke=int(bool(stroke)),fill=int(bool(fill)))
def path(points,col=INK,lw=2,fill=None,dash=False):
    paint(fill,col,lw)
    if dash:c.setDash(6,5)
    p=c.beginPath();p.moveTo(points[0][0],H-points[0][1])
    for x,y in points[1:]:p.lineTo(x,H-y)
    if fill:p.close()
    c.drawPath(p,stroke=int(bool(col)),fill=int(bool(fill)))
    c.setDash()
def arrow(points,col=INK,lw=2.6,dash=False,tip=9):
    a,b=points[-2];x,y=points[-1];d=hypot(x-a,y-b)
    u,v=(x-a)/d,(y-b)/d
    X,Y=x-tip*u,y-tip*v
    path(points[:-1]+[(x-u*(tip-2),y-v*(tip-2))],col,lw,dash=dash)
    path([(x,y),(X-0.51*tip*v,Y+0.51*tip*u),(X+0.51*tip*v,Y-0.51*tip*u)],None,fill=col)
def txt(x,y,t,s=19,co=INK,b=False,a='l',limit=None):
    face=bold if b else regular
    size=fm.stringWidth(t,face,s)
    if limit and size>limit:
        s*=limit/size
        if s<16.8:print('Check small text:',t,round(s,1))
        size=limit
    x-={'l':0,'m':size/2,'r':size}[a]
    assert x>=0 and x+size<=860.5 and 0<y<H, (t,x,size,y)
    c.setFont(face,s);c.setFillColor(HexColor(co));c.drawString(x,H-y,t)
def mid(x,y,t,s=19,co=INK,b=False,limit=None): txt(x,y,t,s,co,b,'m',limit)
def band(x,y,w,h,p,title,style='tab',badge=0):
    box(x,y,w,h,p[2] if style=='tab' else W,p[1],11,2.2)
    tw=badge or fm.stringWidth(title,bold,21)+34
    if style=='tab':
        box(x+1,y+1,tw-12,33,p[0],r=8)
        path([(x+1,y+15),(x+11,y+1),(x+tw-12,y+1),(x+tw,y+18),(x+tw-12,y+35),(x+1,y+35)],None,fill=p[0])
        txt(x+13,y+25,title,21,W,True,limit=tw-30)
    else:
        color=p[0] if style=='dark' else p[3]
        box(x+1,y+1,w-2,32,color,r=9);box(x+1,y+16,w-2,19,color,r=0)
        path([(x+1,y+35),(x+w-1,y+35)],p[1],1.2)
        mid(x+w/2,y+25,title,21,W if style=='dark' else p[0],True,w-14)
def chip(x,y,w,h,p,text,size=18):
    box(x,y,w,h,p[2],p[1],6,1.6)
    mid(x+w/2,y+h/2+size*.34,text,size,p[0],True,w-10)
def icon(x,y,kind,col):
    if kind=='disk':
        paint(W,col,2); c.rect(x-15,H-y-10,30,20,fill=1)
        for k in [10,0,-10]:
            c.ellipse(x-15,H-y-k-5,x+15,H-y-k+5,fill=1)
            if k!=-10:box(x-14,y+k-6,28,6,W,r=0)
    if kind=='image':
        box(x-17,y-14,34,28,W,col,3,2)
        circle(x+8,y-7,3,col)
        path([(x-15,y+8),(x-5,y-4),(x+3,y+4),(x+7,y),(x+15,y+9)],col,2)
    if kind=='ok':
        circle(x,y,14,W,col,2.4);path([(x-8,y),(x-2,y+6),(x+8,y-6)],col,3)
    if kind=='file':
        box(x-11,y-15,22,30,W,col,3,2)
        for o in (-7,0,7):path([(x-6,y+o),(x+6,y+o)],col,1.6)
    if kind=='lock':
        circle(x,y-6,9,W,col,2.4);box(x-13,y-4,26,19,W,col,3,2.5)
        circle(x,y+4,2.5,col);path([(x,y+5),(x,y+10)],col,2)
    if kind=='server':
        for o in (-9,6):
            box(x-16,y+o-5,32,12,W,col,3,2);circle(x-9,y+o+1,2,col)
            path([(x+1,y+o+1),(x+10,y+o+1)],col,2)

def admission():
    start('01-admission',240,'From an upload to queued tiles')
    band(3,3,205,150,B,'Browser','light')
    icon(34,73,'image',B[0]);txt(62,79,'PNG or JPEG',19,INK,True)
    mid(105,112,'Operation + priority',18)
    mid(105,137,'HTTP upload',18,B[0],True)
    band(238,3,358,150,P,'Coordinator','dark')
    icon(267,69,'lock',P[0]);txt(292,75,'Check limits under the mutex',18,INK,True,limit=292)
    chip(250,97,143,39,P,'8-job limit')
    chip(403,97,181,39,P,'Blocks + inodes')
    band(626,3,231,150,G,'Ready queues','light')
    chip(639,51,205,36,Y,'Urgent tiles',19);chip(639,101,205,36,B,'Normal tiles',19)
    arrow([(208,77),(237,77)],B[0])
    box(3,178,854,58,S[2],S[1],9,1.8)
    icon(34,208,'disk',S[0]);txt(62,214,'Disk image',20,INK,True)
    for x,w,label,p in [(197,162,'Write source',B),(400,162,'Mark active',P),(603,218,'Publish manifest',G)]:
        chip(x,189,w,36,p,label,18)
    arrow([(417,153),(417,166),(278,166),(278,188)],P[0])
    for x in (359,562):arrow([(x,207),(x+40,207)],S[0])
    arrow([(741,189),(741,154)],G[0])
    done()

def halo():
    start('02-tile-border',200,'An interior tile with a two-pixel blur border')
    for x,w,p,t in [(3,253,B,'Select a tile'),(285,290,P,'Read its neighbors'),(604,253,G,'Return the core')]:
        band(x,3,w,194,p,t,'dark' if p==P else 'light')
    for i in range(3):
        for j in range(3):
            hot=i==1 and j==1
            box(18+37*i,60+37*j,33,33,B[0] if hot else B[3],B[1],2,1.2)
    txt(141,93,'128 × 128',19,B[0],True)
    txt(141,118,'pixels',19)
    txt(141,150,'Interior tile',18)
    box(301,55,121,121,Y[3],Y[1],3)
    box(314,68,95,95,B[3],B[1],2)
    mid(361,122,'Core',20,B[0],True)
    txt(436,86,'132 × 132',20,P[0],True)
    txt(436,111,'input patch',18)
    txt(436,145,'2 extra pixels',18,Y[0],True)
    txt(436,167,'on each side',18)
    box(622,66,100,100,G[3],G[1],3)
    for i in range(5):
        for j in range(5):
            box(637+i*14,81+j*14,12,12,G[0] if i==2 and j==2 else W,G[1],1,0.8)
    txt(736,84,'5 × 5 blur',19,G[0],True)
    txt(736,116,'Keep only',18)
    txt(736,140,'128 × 128',19,INK,True)
    txt(736,164,'pixels',18)
    for x in (256,575):arrow([(x,115),(x+28,115)])
    done()

def dispatch():
    start('03-dispatch',213,'Priority at the next free worker')
    band(3,3,221,158,B,'Waiting tiles','light')
    for y,p,t in [(51,Y,'9 urgent'),(105,B,'59 normal')]:
        chip(15,y,197,42,p,t,20)
    band(266,3,300,158,P,'Priority scheduler','dark')
    mid(416,72,'A worker becomes free.',19)
    mid(416,102,'Choose the oldest',19)
    mid(416,130,'urgent tile first.',20,P[0],True)
    band(608,3,249,158,G,'New assignment','light')
    icon(641,77,'server',G[0]);txt(669,83,'PID 3821401',20,INK,True)
    chip(624,103,217,44,G,'Job 2, tile 0',20)
    arrow([(212,72),(265,72)],Y[0],3)
    arrow([(566,80),(607,80)],G[0],3)
    box(3,173,854,36,S[2],S[1],7,1.5)
    txt(17,198,'141 ms to dispatch',19,B[0],True)
    path([(213,179),(213,203)],S[1],1.5)
    txt(230,198,'The other workers continue processing their current tiles.',18,INK,limit=612)
    done()

def retry():
    start('04-worker-exit',212,'One tile across a worker exit')
    band(3,3,243,151,B,'Worker exits')
    txt(17,73,'Read any final reply.',19)
    txt(17,103,'Did the coordinator',19)
    txt(17,128,'commit the tile?',19,INK,True)
    box(322,3,535,60,G[2],G[1])
    icon(350,33,'ok',G[0]);txt(380,39,'Keep the saved tile.',19,G[0],True)
    txt(572,39,'Clear its assignment.',19)
    box(322,82,535,72,Y[2],Y[1])
    txt(337,110,'Unfinished attempt',19,Y[0],True)
    txt(337,137,'If the job is active, requeue at the original priority.',18,limit=506)
    arrow([(246,65),(262,65),(262,33),(321,33)],G[0])
    arrow([(246,100),(262,100),(262,120),(321,120)],Y[0])
    mid(290,23,'Yes',17,G[0],True);mid(289,109,'No',17,Y[0],True)
    box(3,169,854,40,P[2],P[1],7,1.6)
    txt(16,196,'Job 2, tile 4',19,P[0],True)
    txt(181,196,'Attempt 9 failed',19)
    arrow([(335,189),(381,189)],P[0])
    txt(398,196,'Retry (attempt 14)',19)
    arrow([(575,189),(621,189)],P[0])
    txt(641,196,'One saved result',19,G[0],True)
    done()
def recovery():
    start('05-recovery',250,'Rebuilding an active job from saved files')
    band(3,3,237,173,B,'Open image')
    icon(33,70,'disk',B[0]);txt(58,76,'Check journal',19,INK,True)
    txt(17,108,'Replay a valid,',19)
    txt(17,133,'committed record',19)
    txt(17,158,'when present.',19)
    band(280,3,225,173,P,'Inspect job')
    icon(311,70,'file',P[0]);txt(335,76,'Read manifest',19,INK,True)
    txt(295,108,'Which files are',19)
    txt(295,134,'already on disk?',19)
    arrow([(240,92),(279,92)],P[0])
    for y,p,t,act in [(3,G,'Final PNG','Mark complete'),(65,B,'All tiles','Assemble image'),(127,Y,'Tiles missing','Retry missing tiles')]:
        box(553,y,304,49,p[2],p[1],7,1.8)
        txt(565,y+31,t,18,p[0],True,limit=115)
        path([(684,y+9),(684,y+40)],p[1],1.5)
        txt(694,y+31,act,18,limit=155)
    path([(505,90),(528,90)],INK,2.5);circle(528,90,3.6,INK)
    for y in (27,90,152): arrow([(528,90),(528,y),(552,y)],INK,2.5)
    box(3,191,854,55,R[2],R[1],8,1.8)
    arrow([(121,176),(121,196)],R[0],2.3,True,8)
    txt(18,226,'Stop recovery',19,R[0],True)
    path([(161,201),(161,236)],R[1],1.5)
    txt(178,226,'A journal for another image or a checksum mismatch makes replay unsafe.',18,limit=659)
    done()

def restore():
    start('06-restore',346,'Restoring a disk snapshot with an independent controller')
    band(3,3,244,116,B,'Administrator')
    txt(16,68,'Compare job lists.',19)
    txt(16,96,'Confirm the snapshot.',19)
    band(326,3,531,116,P,'Python controller')
    txt(568,28,'Local Unix socket',18,P[0],True)
    icon(358,77,'server',P[0]);txt(387,70,'Stop the TileFlow service through systemd.',19)
    txt(387,96,'Take exclusive access to the disk image.',19)
    arrow([(247,73),(325,73)],B[0])
    mid(286,61,'Caddy',18,B[0],True)
    arrow([(595,119),(595,137),(136,137),(136,156)],P[0])
    for x,p,title,line1,line2,ic in [
            (3,B,'1   Preserve','Back up the current','disk before replacing it.','disk'),
            (296,Y,'2   Validate','Check the selected','copy in a staging area.','file'),
            (589,G,'3   Replace','Swap in the verified','image and restart.','ok')]:
        band(x,157,268,119,p,title,'light')
        icon(x+31,233,ic,p[0])
        txt(x+56,225,line1,18,limit=204);txt(x+56,250,line2,18,limit=204)
    for x in (271,564):arrow([(x,230),(x+24,230)])
    arrow([(723,276),(723,296)],G[0])
    box(3,297,854,46,G[2],G[1],8)
    txt(17,327,'Health check',20,G[0],True)
    path([(165,305),(165,335)],G[1],1.5)
    txt(182,327,'Confirm the service responds. Unfinished jobs can then resume.',19)
    done()

def cache():
    start('07-lru',248,'One block of difference in an LRU cache')
    box(3,3,854,52,S[2],S[1])
    txt(17,36,'Read order',20,B[0],True)
    chip(153,11,54,36,B,'A',19);arrow([(209,29),(241,29)])
    chip(243,11,372,36,P,'16 other distinct blocks, B through Q',18)
    arrow([(617,29),(649,29)]);chip(651,11,54,36,B,'A',19)
    txt(723,36,'Read again',18,INK,True)
    for i,(y,p,title,head,tail,seq) in enumerate([
         (70,Y,'16 slots','A was evicted','Miss on A','QPONMLKJIHGFEDCB'),
         (164,G,'17 slots','A is still present','Hit on A','QPONMLKJIHGFEDCBA')]):
        box(3,y,854,80,p[2],p[1],9)
        txt(15,y+33,title,20,p[0],True)
        txt(15,y+60,'After Q',17)
        for k,code in enumerate(seq):
            x=113+31*k
            box(x,y+13,27,32,B[0] if code=='A' else W,B[0] if code=='A' else p[1],4,1.4)
            mid(x+13.5,y+36,code,18,W if code=='A' else INK,True)
        txt(113,y+68,'Most recent',17,S[0])
        txt(113+31*len(seq)-4,y+68,'Least recent',17,S[0],a='r')
        arrow([(651,y+39),(683,y+39)],p[0],2.4)
        txt(697,y+32,head,18,INK,limit=152)
        txt(697,y+60,tail,20,p[0],True)
    done()

def deadlock():
    start('08-deadlock',410,'Resource ownership and a safe completion order')
    band(3,3,359,342,B,'Circular wait','light')
    # Clockwise cycle. Ownership runs resource -> thread, request runs thread -> resource.
    pts=[(105,94),(258,94),(318,184),(258,274),(105,274),(47,184)]
    for i,(x,y) in enumerate(pts):
        a,b=pts[(i+1)%6]
        d=hypot(a-x,b-y);u,v=(a-x)/d,(b-y)/d
        gap=29 if i%2==0 else 28
        end=29 if i%2==0 else 31
        arrow([(x+gap*u,y+gap*v),(a-end*u,b-end*v)],B[0] if i%2==0 else R[0],3,i%2==1,11)
    for i,(x,y) in enumerate(pts):
        if i%2==0:
            box(x-24,y-24,48,48,B[3],B[0],5,2.5)
            mid(x,y+7,'ABC'[i//2],22,B[0],True)
        else:
            circle(x,y,26,P[3],P[0],2.5);mid(x,y+7,'T'+str((i+1)//2),21,P[0],True)
    mid(182,179,'No resource',20,R[0],True)
    mid(182,204,'is free.',20,R[0],True)
    arrow([(20,325),(61,325)],B[0],2.5);txt(69,331,'Held by',18)
    arrow([(172,325),(213,325)],R[0],2.5,True);txt(221,331,'Requests',18)
    band(380,3,477,145,P,'Detect and recover')
    txt(395,68,'T3 withdraws its request for A and releases C.',19,limit=447)
    chip(395,87,125,42,P,'T2 gets C',18)
    chip(550,87,125,42,P,'T1 gets B',18)
    chip(705,87,137,42,P,'T3 retries',18)
    arrow([(520,108),(549,108)],P[0]);arrow([(675,108),(704,108)],P[0])
    band(380,165,477,180,G,'Avoid with the banker')
    txt(395,228,'Before T3 holds C, test each grant in a copy.',19,limit=447)
    chip(395,244,142,38,Y,'Give C to T3',18)
    chip(395,293,142,38,G,'Give C to T2',18)
    arrow([(537,263),(565,263)],Y[0]);arrow([(537,312),(565,312)],G[0])
    txt(576,269,'Unsafe. Defer the request.',18,Y[0],True)
    txt(576,318,'Safe. T2 can finish first.',18,G[0],True)
    box(3,361,854,46,S[2],S[1],8,1.8)
    txt(18,391,'Completion order in both examples',20,INK,True)
    for x,t in [(461,'T2'),(615,'T1'),(769,'T3')]:
        chip(x,368,68,32,G,t,19)
        if t!='T3':arrow([(x+69,384),(x+153,384)],G[0])
    done()

if __name__ == '__main__':
    admission(); halo(); dispatch(); retry()
    recovery(); restore(); cache(); deadlock()
