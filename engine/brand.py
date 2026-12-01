import math, cairo
import render3 as r
def bg(cr,W,H):
    g=cairo.RadialGradient(W/2,H*0.45,50,W/2,H/2,max(W,H)*0.75)
    g.add_color_stop_rgb(0,*r.BG_IN); g.add_color_stop_rgb(1,*r.BG_OUT); cr.set_source(g); cr.paint()
# profile picture 1080x1080
S=cairo.ImageSurface(cairo.FORMAT_RGB24,1080,1080); cr=cairo.Context(S); bg(cr,1080,1080)
for (x,y,rr,ph) in [(250,300,38,1),(840,260,30,2),(860,780,42,3),(230,800,26,4),(170,560,20,5),(920,520,22,6)]:
    r.gas(cr,x,y,rr,"happy",0.3,ph)
r.hero(cr,540,560,300,"happy",0.0)
S.write_to_png("brand/cellsplained_profile.png")
# youtube banner 2560x1440, safe area 1546x423 centered
W,H=2560,1440; S=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); cr=cairo.Context(S); bg(cr,W,H)
import random
for i in range(40):
    R=random.Random(i); x=R.uniform(0,W); y=R.uniform(0,H)
    if abs(x-W/2)<820 and abs(y-H/2)<260: continue
    r.gas(cr,x,y,R.uniform(18,46),R.choice(["happy","chill","shock"]),R.uniform(0,6),R.uniform(0,6),R.uniform(.4,.9))
r.hero(cr,W/2-600,H/2,130,"happy",0.0)
r.stext(cr,"CELLSPLAINED",W/2+90,H/2+10,140,r.YEL,(0.02,0.02,0.08),22)
r.stext(cr,"Your body's weirdest moments, explained",W/2+90,H/2+100,54,r.WHITE,sw=0,bold=False)
S.write_to_png("brand/cellsplained_youtube_banner.png")
