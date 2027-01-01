import sys; sys.path[:0]=['work/ov','work/w']
from crops import *
C=pickle.load(open('hb4.pkl','rb'))[0]
skip=('wires','cable','plug','label','lens','cover_roof','reflector','bulb_low','bulb_high','turn_bulb','level','_glass','filament')
def run(out,crease=.35):
    G=lamps('headlight',skip=skip); R=[]
    for c,f,s in ((C[:9],'hl/1.png','l'),(C[9:18],'hl/2.png','r')):
        im=Image.open(f).convert('RGB'); P=[g for g in G if g[0].endswith('_'+s)]; ID,Z,N=render(c,P,*im.size); e=edges(ID,Z,N,crease); A=np.asarray(im).copy(); A=(A*.85).astype(np.uint8)
        col=lambda n:(255,255,0) if 'seal' in n else (0,255,0) if 'adjust' in n or 'pivot' in n else (255,80,255) if 'clip' in n else (0,255,255) if 'housing' in n else (255,255,255) if 'cover' in n else (255,140,0)
        CC=np.array([(0,255,255)]+[col(g[0]) for g in P],np.uint8); lo=np.maximum(ID,np.maximum(np.roll(ID,1,0),np.roll(ID,1,1))); e|=np.roll(e,1,0); A[e]=CC[lo[e]]; R.append(Image.fromarray(A))
    b=Image.new('RGB',(2048,1848)); b.paste(R[0],(0,0)); b.paste(R[1],(0,926)); b.save(out,quality=90)
if __name__=='__main__': run(sys.argv[1] if len(sys.argv)>1 else 'out/hb0.jpg')
