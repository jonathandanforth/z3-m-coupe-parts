import sys;from PIL import Image,ImageDraw,ImageEnhance
def rl(src,out,box,s,g=None,gain=1.):
    im=Image.open(src).convert('RGB').crop(box).resize((int((box[2]-box[0])*s),int((box[3]-box[1])*s)),3)
    if gain!=1:im=im.point(lambda v:min(255,int(255*(v/255)**(1/gain))))
    g=g or (20 if s>=3 else 50 if s>=1.5 else 100);d=ImageDraw.Draw(im,'RGBA')
    for x in range((box[0]+g-1)//g*g,box[2],g):X=(x-box[0])*s;d.line((X,0,X,im.height),fill=(0,255,255,80 if x%(5*g) else 170));d.text((X+1,0),str(x),fill=(255,255,0,255))
    for y in range((box[1]+g-1)//g*g,box[3],g):Y=(y-box[1])*s;d.line((0,Y,im.width,Y),fill=(0,255,255,80 if y%(5*g) else 170));d.text((0,Y),str(y),fill=(255,255,0,255))
    im.save(out)
if __name__=='__main__':rl(sys.argv[1],sys.argv[2],tuple(map(int,sys.argv[3].split(','))),float(sys.argv[4]),None,float(sys.argv[5]) if len(sys.argv)>5 else 1.)
