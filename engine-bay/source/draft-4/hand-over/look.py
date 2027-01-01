import sys,os
src=open('/home/user/w/s2/near.py').read().split("if __name__")[0];exec(src)
def L(o,views):
    n=len(views);W=Image.new('RGB',(n*760,1300),'white')
    for i,(e,f,fv) in enumerate(views):
        W.paste(Image.fromarray(shot(e,f,fv,(750,640))),(i*760,0));W.paste(Image.fromarray(shot(e,f,fv,(750,640),models=parts(os.environ.get('AIR','stock'),[],[]),scan=False)),(i*760,650))
    W.save(o)
if __name__=='__main__':
    v=[]
    for a in sys.argv[2:]:
        x=list(map(float,a.split(',')));v.append((tuple(x[:3]),tuple(x[3:6]),x[6]))
    L(sys.argv[1],v)
