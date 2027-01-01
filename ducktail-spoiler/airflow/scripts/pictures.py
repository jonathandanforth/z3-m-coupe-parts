#!/usr/bin/env python3
"""Side-by-side pictures: pictures.py OUT_PREFIX BARE_CASE PLAIN_CASE WIPER_CASE [mean]"""
import sys,os,numpy as np,pyvista as pv
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap as L
from scipy.interpolate import LinearNDInterpolator
V=31.29; T=['No spoiler','Plain ducktail','Wiper cutout ducktail']
SEQ=L.from_list('s',['#0d366b','#2a78d6','#9ec5f4','#f2f1ec']); DIV=L.from_list('d',['#104281','#2a78d6','#9ec5f4','#f0efec','#f3a9a8','#e34948','#8f1f1f'])
out,cases=sys.argv[1],sys.argv[2:5]; mean='mean' in sys.argv[5:]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'text.color':'#0b0b0b','axes.labelcolor':'#52514e','xtick.color':'#52514e','ytick.color':'#52514e'})
def load(c):
    open(c+'/c.foam','w').close(); r=pv.POpenFOAMReader(c+'/c.foam'); r.set_active_time_value(r.time_values[-1]); r.cell_to_point_creation=False
    b=r.read(); return b['internalMesh'],b['boundary']
D=[load(c) for c in cases]; u,p=('UMean','pMean') if mean else ('U','p')
def grid(m,x,ext,h):
    ys=np.arange(ext[0],ext[1],h); zs=np.arange(ext[2],ext[3],h); Y,Z=np.meshgrid(ys,zs)
    g=pv.StructuredGrid(np.full_like(Y,x),Y,Z); s=g.sample(m); ok=s['vtkValidPointMask'].reshape(Y.shape,order='F').astype(bool)
    f=lambda a:np.where(ok if a.ndim==2 else ok[...,None],a,np.nan)
    q=s[u]; return ys,zs,f(np.stack([q[:,i].reshape(Y.shape,order='F') for i in range(3)],-1)),f(s[p].reshape(Y.shape,order='F'))
def side(x,ext,h,name,title,dens=1.6,size=(16,5.6)):
    fig,ax=plt.subplots(1,3,figsize=size,sharey=True,layout='constrained')
    for a,(m,_),t in zip(ax,D,T):
        ys,zs,U,P=grid(m,x,ext,h); sp=np.linalg.norm(U,axis=-1)/V*70; a.set_facecolor('#3a3a38')
        im=a.pcolormesh(ys,zs,sp,cmap=SEQ,vmin=0,vmax=90,shading='gouraud',rasterized=True); a.contour(ys,zs,U[...,1],[0],colors='#eb6834',linewidths=1.6)
        a.streamplot(ys,zs,U[...,1],U[...,2],color='#0b0b0b',linewidth=.6,density=dens,arrowsize=.8); a.set(xlim=ext[:2],ylim=ext[2:],aspect='equal',title=t); a.set_xticks([]); a.set_yticks([])
    fig.colorbar(im,ax=ax,label='Air speed, mph',shrink=.8,pad=.01); fig.suptitle(title,fontsize=14,x=.01,ha='left'); fig.savefig(f'{out}{name}.png',dpi=110); plt.close(fig)
side(.02,(2.3,4.7,.0,1.45),.006,'side-wake','Air behind the car on the centreline, 70 mph. Orange line: inside it, air flows back toward the car',size=(17,4.2))
side(.02,(2.85,3.45,.68,1.08),.0015,'side-tail','Close-up at the rear glass and spoiler, centreline',dens=1.3,size=(17,4.4))
def surf(name,title):
    ims=[]
    for m,b in D:
        pl=pv.Plotter(off_screen=True,window_size=(900,640)); pl.set_background('white')
        for n in ('body','wheelF','wheelR','spoiler'):
            if n in b.keys() and b[n].n_cells:
                s=b[n].copy(); s['Cp']=s.cell_data[p]/(.5*V*V)
                for q in (s,s.reflect((1,0,0),point=(0,0,0))): pl.add_mesh(q,scalars='Cp',cmap=DIV,clim=(-.6,.6),show_scalar_bar=False,lighting=True,ambient=.5,diffuse=.6)
        pl.camera_position=[(2.6,6.1,2.35),(0,2.85,.68),(0,0,1)]; pl.camera.zoom(1.55); pl.show(auto_close=False); ims.append(pl.screenshot(None,return_img=True)); pl.close()
    fig,ax=plt.subplots(1,3,figsize=(17,4.9),layout='constrained')
    for a,i,t in zip(ax,ims,T): a.imshow(i); a.set_title(t); a.axis('off')
    sm=plt.cm.ScalarMappable(plt.Normalize(-.6,.6),DIV); cb=fig.colorbar(sm,ax=ax,shrink=.8,pad=.01,ticks=[-.6,-.3,0,.3,.6]); cb.set_label('Pressure coefficient\nblue pulls on the panel, red pushes')
    fig.suptitle(title,fontsize=14,x=.01,ha='left'); fig.savefig(f'{out}{name}.png',dpi=110); plt.close(fig)
surf('surface-pressure','Air pressure on the tail, 70 mph')
