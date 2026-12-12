from PIL import Image,ImageDraw,ImageFont,ImageFilter
import sys
O='/home/claude/sitio/img_orig/';D='/home/claude/sitio/img/'
TXT='ARQ. DAVID RODRÍGUEZ LEVY'
def mark(im,scale):
    W,H=im.size;fs=round(18.4*scale);tr=0.2*fs
    f=ImageFont.truetype('/home/claude/archivo500.ttf',fs)
    ws=[f.getlength(c) for c in TXT];tw=sum(ws)+tr*(len(TXT)-1)
    m=round(41*scale);x1=W-m;x0=x1-tw;by=H-m
    L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
    x=x0
    for c,w in zip(TXT,ws):d.text((x,by),c,font=f,fill=(240,235,228,225),anchor='ls');x+=w+tr
    cy=by-f.getbbox('A')[3]*0+(-0.36*fs);dl=round(25*scale);g=round(15*scale)
    d.line([(x0-g-dl,cy),(x0-g,cy)],fill=(240,235,228,225),width=max(1,round(2*scale)))
    sh=Image.new('RGBA',im.size,(0,0,0,0));sh.putalpha(L.getchannel('A').point(lambda v:int(v*.45)).filter(ImageFilter.GaussianBlur(3*scale)))
    out=im.convert('RGBA');out.alpha_composite(sh);out.alpha_composite(L);return out.convert('RGB')
for n in sys.argv[1:]:
    mark(Image.open(O+n+'.jpg'),1).save(D+n+'.jpg',quality=88)
    mark(Image.open(O+n+'_t.jpg'),720/1672).save(D+n+'_t.jpg',quality=85)
