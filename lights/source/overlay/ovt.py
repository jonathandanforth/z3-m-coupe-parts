import sys; sys.path[:0]=['work/ov','work/w']
from ov import *
CR={'r40L':('40',.36,.26,.2),'r40R':('40',.7,.24,.2),'r38L':('38',.16,.31,.2),'r38R':('38',.63,.31,.2),'r38P':('38',.36,.28,.3),'r51L':('51',.04,.32,.25),'r51R':('51',.72,.32,.25),'r51P':('51',.33,.29,.37),'r40P':('40',.56,.24,.22),'r40H':('40',.52,.08,.2),'r38H':('38',.38,.1,.23),'z51':('51',.2,0,.6),'b52':('52',0,0,1),'b53':('53',0,0,1)}
def cc(n):
    v,x,y,w=CR[n]; p=np.load(f'work/ov/c{v}.npy').copy(); p[6]/=w; p[7]=(p[7]-x*1210)/w; p[8]=(p[8]-y*1210)/w; return p,Image.open(f'work/ov/ph/{n}.jpg').convert('RGB')
if __name__=='__main__':
    G=lamps('taillight',only=['lens','gasket']); print([g[0] for g in G if g[0].endswith('_l')])
    b=Image.new('RGB',(2420,2721))
    for i,n in enumerate(('b52','b53','r38L','r38R','r51L','r40L')):
        p,im=cc(n); W,H=im.size; A=np.asarray(im).copy(); ID,Z,N=render(p,G,W,H); e=edges(ID); 
        C=np.array([(0,255,255)]+[(0,255,0) if 'clear' in g[0] else (0,255,255) if 'gasket' in g[0] else (255,255,255) for g in G],np.uint8); lo=np.maximum(ID,np.maximum(np.roll(ID,1,0),np.roll(ID,1,1))); A[e]=C[lo[e]]; im=Image.fromarray(A); b.paste(im,(i%2*1210,i//2*907))
    b.resize((1815,2041)).save('out/t1.jpg',quality=88)
