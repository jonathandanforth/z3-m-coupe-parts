#!/usr/bin/env python3
"""chart.py OUT.png  LABEL=PREFIX:SKIP ...   change from no spoiler, in pounds at 70 mph, one row per setup"""
import sys,numpy as np; from windtunnel import series,RHO,V,AREA
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
K=.5*RHO*V*V*AREA/4.448; rows=[]
for a in sys.argv[2:]:
    l,r=a.split('='); p,s=r.split(':'); R={}
    for b in('bare','plain','wiper'):
        it,C=series(f'{p}_{b}'); C=C[it>int(s)] if it[-1]>int(s)+300 else C[it>400]; B=np.array([x.mean(0) for x in np.array_split(C,max(2,len(C)//100))]); R[b]=(C.mean(0),B.std(0,ddof=1)/len(B)**.5)
    rows.append((l.replace('|',chr(10)),{b:((R[b][0]-R['bare'][0])*K,2*np.hypot(R[b][1],R['bare'][1])*K) for b in('plain','wiper')}))
plt.rcParams.update({'font.size':11,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#0b0b0b'})
fig,ax=plt.subplots(1,3,figsize=(13,5),sharey=True,sharex=True,layout='constrained')
for a,j,t in zip(ax,(0,2,3),('Drag','Front lift','Rear lift')):
    a.axvline(0,color='#52514e',lw=1)
    for i,(l,d) in enumerate(rows):
        for b,o,c,n in(('plain',-.2,'#2a78d6','Plain ducktail'),('wiper',.2,'#eb6834','Wiper cutout ducktail')):
            m,e=d[b]; a.errorbar(m[j],i+o,xerr=e[j],fmt='o',ms=8,color=c,elinewidth=2,label=n if i==0 else None); a.text(m[j],i+o-.1,f'{m[j]+0:+.1f}'.replace('-0.0','0.0').replace('+0.0','0.0'),ha='center',va='bottom',fontsize=9)
    a.set_title(t,loc='left',fontsize=12); a.xaxis.set_major_locator(plt.MultipleLocator(5)); a.set_xlabel('Change from no spoiler, pounds'); a.grid(axis='x',color='#e1e0d9',lw=.8); a.set_axisbelow(True); [a.spines[s].set_visible(False) for s in('top','right','left')]; a.tick_params(length=0)
ax[0].set_yticks(range(len(rows)),[r[0] for r in rows]); ax[0].set_ylim(len(rows)-.5,-.6)
fig.legend(*ax[0].get_legend_handles_labels(),loc='outside lower center',ncol=2,frameon=False)
fig.suptitle(f'What the ducktail changes at 70 mph, in three versions of the test',fontsize=14,x=.01,ha='left'); fig.savefig(sys.argv[1],dpi=120)
for l,d in rows: print(l,{b:(d[b][0].round(1).tolist(),d[b][1].round(1).tolist()) for b in d})
