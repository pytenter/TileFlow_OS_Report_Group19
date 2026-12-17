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
    start('06-recovery',250,'Rebuilding an active job from saved files')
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
    start('07-restore',346,'Restoring a disk snapshot with an independent controller')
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
    start('08-lru',248,'One block of difference in an LRU cache')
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
    start('09-deadlock',410,'Resource ownership and a safe completion order')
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


# Chapter 3. These diagrams explain how to run the demonstrations.
def build_checks():
    start('10-build',522,'From the Linux source tree to a tested executable')
    for x,p,title,body,detail in (
            (3,B,'1   Prepare','Linux and C++17','OpenCV + Python 3'),
            (298,P,'2   Configure','CMake 3.16 or newer','Release build'),
            (593,G,'3   Compile','Two build jobs','build/tileflow')):
        band(x,3,264,128,p,title,'dark' if p==P else 'light')
        mid(x+132,72,body,20,INK,True)
        chip(x+14,86,236,34,p,detail,18)
    for x in (267,562):arrow([(x,80),(x+30,80)],S[0])
    arrow([(725,131),(725,151),(430,151),(430,174)],G[0])
    band(3,175,854,134,P,'4   Run CTest')
    txt(836,201,'Working directory: build/',18,P[0],True,'r')
    for i,(line1,line2) in enumerate([('Disk','transactions'),('Image','operations'),('Scheduling','policies'),('Control','helper'),('Page','replacement')]):
        x=18+166*i
        box(x,225,158,68,W,P[1],7,1.6)
        mid(x+79,252,line1,20,P[0],True)
        mid(x+79,278,line2,19)
    path([(430,309),(430,333)],P[0],2.5)
    circle(430,333,4,P[0])
    for x,p in [(209,Y),(651,G)]:
        arrow([(430,333),(x,333),(x,354)],p[0])
    band(3,355,412,160,Y,'A test fails')
    txt(20,421,'Read the failing test output.',20,INK,True)
    txt(20,451,'Correct the cause and rebuild if needed.',19,limit=378)
    chip(20,466,378,38,Y,'Run CTest again',19)
    band(445,355,412,160,G,'All five pass')
    icon(477,427,'ok',G[0])
    txt(505,433,'Continue in the source directory.',19,INK,True,limit=337)
    chip(462,466,378,38,G,'Launch the service in Section 3.2',19)
    done()

def launch_paths():
    start('11-launch',399,'Disk selection and client connections')
    band(3,3,236,157,B,'Disk path')
    icon(35,74,'disk',B[0]);txt(62,80,'course.img',21,B[0],True)
    txt(18,117,'Does this image',19)
    txt(18,140,'already exist?',19)
    for y,p,answer,title,detail in ((3,G,'No','Create a new image','Initialize the file system and /jobs.'),(93,P,'Yes','Reopen the same image','Keep its journal beside the image.')):
        arrow([(239,81),(266,81),(266,y+33),(329,y+33)],p[0])
        mid(297,y+23,answer,17,p[0],True)
        box(330,y,433,67,p[2],p[1])
        txt(345,y+26,title,20,p[0],True)
        txt(345,y+51,detail,19)
    # Both successful opens converge at the service.
    path([(763,36),(817,36),(817,126),(763,126)],S[0],2.3)
    circle(817,126,3.8,S[0])
    arrow([(817,126),(817,186)],S[0])
    box(3,187,854,65,S[2],S[1],9)
    icon(36,219,'server',S[0])
    txt(66,226,'TileFlow',22,INK,True)
    for x,w,t,p in [(187,163,'4 workers',B),(363,192,'128 px tiles',P),(568,266,'Priority on port 8080',G)]:
        chip(x,200,w,39,p,t,19)
    path([(430,252),(430,270)],S[0],2.5);circle(430,270,3.5,S[0])
    for x,p,title,sub in [(3,B,'Tab 1    Alice or Bob','Submit a job and follow its progress.'),(445,G,'Tab 2    Administrator','Inspect both queues and worker PIDs.')]:
        arrow([(430,270),(x+206,270),(x+206,289)],p[0])
        band(x,290,412,104,p,title,'light')
        mid(x+206,366,sub,19,limit=386)
    done()

def demo_lanes():
    start('12-demo',288,'Observing a priority decision with two browser tabs')
    for x,w,t in [(160,202,'1   Start'),(389,214,'2   Insert'),(631,226,'3   Observe')]:
        mid(x+w/2,24,t,20,S[0],True)
    for y,p,name,sub in [(39,B,'Bob','Tab 1'),(180,P,'Admin','Tab 2')]:
        box(3,y,131,101,p[3],p[1])
        mid(68,y+44,name,22,p[0],True);mid(68,y+73,sub,18,p[0])
    for x,w,t,u,p,y in [
      (160,202,'Normal sample','108 grayscale tiles',B,39),
      (389,214,'Track the job','Keep it open',B,39),
      (631,226,'Check progress','Saved tiles remain',B,39),
      (160,202,'Check workers','4 busy PIDs',P,180),
      (389,214,'Insert urgent job','30 inversion tiles',Y,180),
      (631,226,'Log first dispatch','Queues, PID and tile',G,180)]:
        box(x,y,w,101,p[2],p[1])
        mid(x+w/2,y+41,t,19,p[0],True,w-12);mid(x+w/2,y+71,u,18,limit=w-10)
    for y in (90,231):
        for x,end in ((362,388),(603,630)):arrow([(x,y),(end,y)])
    arrow([(261,140),(261,179)],B[0],2.4,True)
    mid(581,166,'Normal tiles must still be waiting when the urgent job arrives.',18,Y[0],True,545)
    done()

def benchmark_gate():
    start('13-benchmark',167,'Checks for the scheduling measurements')
    band(3,3,229,158,B,'Test setup','light')
    mid(117,69,'6 policies × 3 trials',19,INK,True)
    mid(117,98,'4 workers on tmpfs',18)
    mid(117,128,'No display delay',18)
    band(264,3,252,158,P,'First dispatch','dark')
    mid(390,75,'After urgent arrival,',18,INK,True)
    mid(390,102,'do both queues have',18,INK,True)
    mid(390,129,'waiting tiles?',20,INK,True)
    arrow([(232,85),(263,85)])
    for y,p,answer,title,sub in ((3,G,'Yes','Include this trial','Compare urgent wait.'),(91,Y,'No','Repeat the batch','Save the run log.')):
        arrow([(516,83),(536,83),(536,y+35),(588,y+35)],p[0])
        mid(562,y+24,answer,17,p[0],True)
        box(589,y,268,70,p[2],p[1])
        txt(602,y+28,title,20,p[0],True)
        txt(602,y+54,sub,18)
    done()

# Chapter 4. All event numbers and measurements refer to the tests in the text.
def state_transfer():
    start('14-state-transfer',163,'Choosing the dashboard response')
    band(3,3,232,156,B,'Browser request','light')
    for y,t in [(73,'Service epoch'),(102,'+'),(131,'Last event number')]:
        mid(119,y,t,19,INK,True)
    arrow([(235,81),(258,81)])
    band(259,3,207,156,P,'Server check','dark')
    for y,t in [(75,'Can the client'),(101,'catch up from'),(127,'saved events?')]:
        mid(362,y,t,19,INK,True)
    for y,p,a,t,u in [(3,G,'Yes','Idle delta','898 bytes'),(91,Y,'No','Full snapshot','6,971 bytes')]:
        arrow([(466,81),(487,81),(487,y+34),(546,y+34)],p[0])
        mid(516,y+23,a,18,p[0],True)
        box(547,y,310,68,p[2],p[1])
        mid(702,y+26,t,20,p[0],True);mid(702,y+52,u,19)
    done()

def access_tests():
    start('15-access',162,'Direct HTTP requests in the access tests')
    for x,t in [(94,'Caller'),(415,'Requested resource'),(742,'Server response')]:
        mid(x,24,t,19,S[0],True)
    for y,p,name,resource,code in [(38,P,'Bob','Alice’s result or tile','404   Not Found'),(104,Y,'No login','Dashboard state','401   Unauthorized')]:
        chip(3,y,182,53,p,name,20)
        arrow([(185,y+26),(225,y+26)],p[0])
        chip(226,y,377,53,B,resource,20)
        arrow([(603,y+26),(638,y+26)],p[0])
        chip(639,y,218,53,p,code,19)
    done()

def retries():
    start('16-retries',139,'Job 1: two worker exits, two successful retries')
    for x,t in [(81,'Job 1'),(260,'Worker exit'),(420,'Requeue'),(612,'Dispatch'),(797,'Saved')]:
        mid(x,22,t,19,S[0],True)
    for y,label,fail,q,run,save in [(32,'Tile 6',20,21,'92  (attempt 42)',98),(89,'Tile 7',24,25,'94  (attempt 43)',99)]:
        for x,w,p,t in [(3,157,B,label),(192,136,R,str(fail)),(360,120,Y,str(q)),(512,200,P,run),(744,113,G,str(save))]:
            chip(x,y,w,45,p,t,19)
            if x>3:arrow([(x-32,y+22),(x-1,y+22)],S[0])
    done()

def disk_limits():
    start('19-disk-limits',190,'Two ways a job can run out of disk space')
    for x,w,p,title,sub in [(3,243,B,'Save all tiles','All writes succeed?'),(329,247,P,'Save final PNG','Final write succeeds?'),(660,197,G,'Publish','Allow download')]:
        box(x,3,w,72,p[2],p[1])
        mid(x+w/2,32,title,20,p[0],True)
        mid(x+w/2,59,sub,18)
    for x,u in [(246,328),(576,659)]:
        arrow([(x,46),(u,46)],G[0])
        mid((x+u)/2,34,'Yes',18,G[0],True)
    for x,desc in [(124,'8 of 16 tiles saved'),(452,'12 of 12 tiles saved')]:
        arrow([(x,75),(x,109)],R[0]);txt(x+11,98,'No',17,R[0],True)
        chip(x-121,110,242,57,R,desc,19)
    arrow([(124,167),(124,185),(758,185),(758,168)],R[0])
    box(660,110,197,57,R[2],R[1])
    mid(758,133,'Failed',19,R[0],True)
    mid(758,156,'No download',18)
    arrow([(573,138),(659,138)],R[0])
    done()

def fifo_faults():
    start('21-fifo',138,'The final five references in the FIFO experiment')
    refs=[1,2,3,4,1,2,5,1,2,3,4,5]
    mid(125,22,'Step 7       Queue     Faults',18,S[0],True)
    for j,n in enumerate(refs[7:]):
        mid(321+j*100,22,'Read '+str(n),18,S[0],True)
    mid(811,22,'Faults',19,S[0],True)
    for capacity,y in [(3,33),(4,89)]:
        queue=[];faults=0
        for i,n in enumerate(refs):
            hit=n in queue
            if not hit:
                faults+=1
                if len(queue)==capacity:queue.pop(0)
                queue.append(n)
            if i==6:
                p=B if capacity==3 else P
                box(3,y,247,44,p[2],p[1])
                mid(47,y+28,str(capacity)+' frames',18,p[0],True)
                mid(135,y+28,', '.join(map(str,queue)),18,INK)
                mid(218,y+28,str(faults),20,p[0],True)
            if i>=7:
                x=280+(i-7)*100
                arrow([(x-(29 if i==7 else 18),y+22),(x-1,y+22)],S[0],2,tip=6)
                chip(x,y,82,44,G if hit else Y,'Hit' if hit else 'Fault',18)
        arrow([(762,y+22),(778,y+22)],S[0],2,tip=6)
        chip(779,y,78,44,B if capacity==3 else P,str(faults),20)
    done()

def evidence_checks():
    start('22-evidence',287,'Comparing the three integration outputs with serial processing')
    band(3,3,183,186,B,'Input','light')
    icon(94,78,'image',B[0])
    mid(94,125,'Same image',19,INK,True)
    mid(94,154,'and filter',19,INK,True)
    for y,p,title,sub in [(3,P,'Serial reference','Filter the whole image.'),(106,G,'Parallel output','Filter tiles and reassemble.')]:
        arrow([(186,96),(209,96),(209,y+41),(234,y+41)],p[0])
        box(235,y,273,83,p[2],p[1])
        mid(371,y+32,title,20,p[0],True)
        mid(371,y+61,sub,18)
        arrow([(508,y+41),(549,y+41)],p[0])
    band(550,3,307,186,G,'Compare decoded PNGs','dark')
    mid(703,73,'Check dimensions and',19)
    mid(703,101,'every channel value.',19)
    chip(565,123,277,47,G,'0 differing pixels',20)
    arrow([(703,189),(703,216)],S[0])
    box(3,217,854,66,S[2],S[1])
    mid(430,244,'Both paths use the same filter. A shared error could pass this check.',19,INK,True)
    mid(430,270,'Also test known inputs and verify that an altered output is detected.',18)
    done()


# V7: read the actual records used for each diagram.
import csv,json,statistics
EVIDENCE=OUT.parent/'evidence'
OBS=json.loads((EVIDENCE/'observations.json').read_text())

def addresses():
    s=OBS['layout']
    assert (s['blocks'],s['inode_start'],s['bitmap_start'],s['data_start'])==(4096,1,129,130)
    assert s['inode']==4 and s['file_blocks']==97 and s['checked_physical_pointers']==list(range(133,145))+list(range(146,166))
    start('05-addresses',559,'How /jobs/1/source reaches its first 97 data blocks')
    for x,w,p,t,u in [(3,191,S,'Superblock','Block 0'),(204,212,B,'Inode table','Blocks 1–128'),(426,150,Y,'Bitmap','Block 129'),(586,271,G,'Data region','Blocks 130–4,095')]:
        band(x,3,w,91,p,t,'light')
        mid(x+w/2,71,u,19,INK,True)
    arrow([(309,94),(309,116),(129,116),(129,142)],B[0])
    band(3,143,252,278,B,'Inode 4','dark')
    mid(129,208,'/jobs/1/source',21,B[0],True)
    mid(129,236,'395,968 bytes',19)
    chip(15,255,228,42,B,'12 direct pointers',19)
    chip(15,310,228,42,P,'Single indirect',19)
    chip(15,365,228,42,S,'Double indirect: idle',18)
    band(313,275,221,119,P,'Index block','light')
    mid(423,341,'85 addresses',20,P[0],True)
    mid(423,371,'1,024 slots',18)
    arrow([(243,331),(312,331)],P[0])
    band(592,143,265,130,G,'First 12 blocks','dark')
    mid(724,217,'133 through 144',20,G[0],True)
    mid(724,249,'File blocks 0–11',19)
    band(592,300,265,121,G,'Next 85 blocks','dark')
    mid(724,368,'146, 147, 148, …',20,G[0],True)
    mid(724,398,'File blocks 12–96',19)
    arrow([(243,276),(282,276),(282,211),(591,211)],B[0])
    mid(433,194,'Direct lookup',19,B[0],True)
    arrow([(534,348),(591,348)],P[0])
    box(3,464,854,90,Y[2],Y[1])
    mid(430,499,'Allocation check in bitmap block 129',21,Y[0],True)
    mid(430,533,'Bit 133 = 1       Bit 144 = 1       Bit 146 = 1       Bit 165 = 1',20,INK,True)
    arrow([(724,421),(724,463)],Y[0],2.3,True)
    done()

def trace_timing():
    e=OBS['events']
    t=[r['elapsed_ms'] for r in e]
    assert t==[1195,1205,1205,7414,8160]
    start('17-timing',432,'Job 1, tile 6: the wait before the second dispatch')
    band(3,3,854,252,S,'Event order')
    txt(839,29,'Milliseconds from the first logged event',18,S[0],True,'r')
    for j,(x,p,title,subtitle) in enumerate([(90,B,'Dispatch','Attempt 8'),(259,R,'Exit','PID 2569392'),(430,Y,'Requeue','Normal priority'),(601,P,'Dispatch','Attempt 42'),(770,G,'Commit','One result')]):
        r=e[j]
        if j:arrow([(x-150,110),(x-24,110)],S[0],2.5)
        mid(x,69,f"{t[j]:,} ms",21,p[0],True)
        circle(x,110,22,p[0]);mid(x,117,str(r['seq']),20,W,True)
        mid(x,161,title,20,p[0],True)
        mid(x,189,subtitle,18,INK)
    mid(430,232,'Events 20 and 21 share a timestamp. The event numbers give their order.',18,S[0],True)
    band(3,275,854,153,P,'Elapsed time')
    txt(838,301,'6,965 ms from dispatch to commit',18,P[0],True,'r')
    parts=[(t[1]-t[0],R),(t[3]-t[2],Y),(t[4]-t[3],G)]
    startx=23
    for n,p in parts:
        w=814*n/(t[-1]-t[0])
        box(startx,329,w,32,p[1],r=0)
        startx+=w
    for x,p,title in [(23,R,'To exit   10 ms'),(260,Y,'Queued   6,209 ms'),(558,G,'To commit   746 ms')]:
        box(x,385,16,16,p[1],r=3)
        txt(x+24,400,title,19,p[0],True)
    done()

def release():
    records=list(csv.DictReader((EVIDENCE/'recycle.csv').read_text().splitlines()))
    assert [int(r['free_blocks']) for r in records]==[3964,3806,3964,3806,3806,3964]
    start('18-reuse',247,'What changes when the first file is added to an empty directory')
    for x,w,p,title,text in [(3,266,B,'File contents','156 payload blocks'),(298,264,P,'Indirect index','1 block for 144 pointers'),(591,266,Y,'Directory entry','1 directory block')]:
        band(x,3,w,92,p,title,'light')
        mid(x+w/2,72,text,19,INK,True,w-14)
        path([(x+w/2,95),(x+w/2,117),(430,117)],S[0],2.3)
    arrow([(430,117),(430,143)],S[0])
    box(3,144,854,99,G[2],G[1])
    mid(430,181,'158 blocks returned when the last file is removed',22,G[0],True)
    mid(430,217,'The file inode is free again. The directory itself still exists.',19,INK)
    done()

def policy_panel():
    rows=list(csv.DictReader((EVIDENCE/'trials.csv').read_text().splitlines()))
    names=['Priority','FIFO','SJF','SRTF','RR','MLFQ']
    metrics=['high_dispatch_wait_ms','normal_turnaround_ms','secondary_turnaround_ms','average_turnaround_ms']
    start('20-policies',554,'Six policies, three measured runs each')
    band(3,3,337,545,B,'A    Urgent wait (ms)','dark')
    band(355,3,502,545,P,'B    Turnaround (ms)','dark')
    mid(171,67,'Median to first dispatch',18,B[0],True)
    for x,p,label in [(374,B,'Large normal'),(556,G,'Small normal'),(731,P,'Mean')]:
        box(x,52,15,15,p[1],r=2);txt(x+22,66,label,18,p[0],True)
    for x,w,maximum,ticks in [(99,206,400,[0,100,200,300,400]),(383,413,650,[0,150,300,450,600])]:
        for n in ticks:
            z=x+n*w/maximum
            path([(z,111),(z,527)],S[1] if not n else S[3],1.5)
            mid(z,101,str(n),17,S[0])
    for i,name in enumerate(names):
        group=[r for r in rows if r['policy']==name.lower()]
        assert len(group)==3
        wait,large,small,mean=[statistics.median(float(r[k]) for r in group) for k in metrics]
        y=146+i*68
        if i:
            for a,b in [(16,327),(366,846)]:path([(a,y-34),(b,y-34)],S[3],1)
        txt(89,y+6,name,19,INK,True,'r',81)
        w=wait*206/400
        box(99,y-11,w,22,Y[1],r=0)
        txt(105+w,y+6,str(int(wait)),18,Y[0],True)
        for j,(val,p) in enumerate([(large,B),(small,G),(mean,P)]):
            yy=y+(j-1)*20
            w=val*413/650
            box(383,yy-7,w,14,p[1],r=0)
            txt(389+w,yy+6,('%d'%val if j!=2 else '%.1f'%val),17,p[0],True)
    done()

if __name__ == '__main__':
    admission(); halo(); dispatch(); retry()
    recovery(); restore(); cache(); deadlock()
    build_checks(); launch_paths(); demo_lanes(); benchmark_gate()
    state_transfer(); access_tests(); retries(); disk_limits(); fifo_faults(); evidence_checks()
    addresses(); trace_timing(); release(); policy_panel()
