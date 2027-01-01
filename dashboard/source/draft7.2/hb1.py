import trimesh,manifold3d as M,numpy as np,glob,os,csv,sys
def L(p):
    t=trimesh.load(p); t.merge_vertices(); return M.Manifold(M.Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
BOX='ac_control_unit ac_control_unit_tray evaporator_core evaporator_cover evaporator_lines evaporator_pipes evaporator_sensor evaporator_sensor_grommet expansion_valve expansion_valve_rings expansion_valve_screws flap_motor flap_motor_lever heater_core heater_core_cover heater_core_gasket heater_core_screws heater_flap_levers heater_housing heater_pipes sensor_plug_clip'.split()
D={}
for f in sorted(glob.glob('n8/*.stl')):
    try: D[os.path.basename(f)[:-4]]=L(f)
    except Exception: print('skip',f)
if __name__=='__main__':
    h=D['heater_housing']; print('near the housing now')
    for n,m in D.items():
        g=h.min_gap(m,12)
        if n!='heater_housing' and g<12: print(' ',n,round(g,1),round((h^m).volume()/1000,2),np.round(m.bounding_box()).astype(int).tolist(),'BOX' if n in BOX else '')
    s=(0,-14,20); B={n:D[n].translate(s) for n in BOX if n in D}; print('missing',[n for n in BOX if n not in D])
    O={n:m for n,m in D.items() if n not in B}
    for r,k in(('engine-bay/stl/','eb'),('interior/stl/','int')):
        for f in glob.glob(r+'*.stl'):
            b=trimesh.load(f).bounds
            if (b[0]<[190,880,790]).all() and (b[1]>[-340,540,460]).all():
                try: O[k+'/'+os.path.basename(f)[:-4]]=L(f).translate((0,0,-10 if k=='eb' else 0))
                except Exception as e: print(f,e)
    print('after the move'); 
    O={n:m for n,m in O.items() if n[:3] not in('eb/') or any(k in n for k in('firewall','blower','seal','heater-hose','ac-suc','ac-liq','plate'))}; print(len(O))
    bb=lambda m:np.array(m.bounding_box())
    for a,x in B.items():
        for n,m in O.items():
            p,q,r_=bb(x),bb(m),bb(D[a])
            if ((p[:3]>q[3:]).any() or (q[:3]>p[3:]).any()) and ((r_[:3]>q[3:]).any() or (q[:3]>r_[3:]).any()): continue
            v=(x^m).volume()/1000; v0=(D[a]^m).volume()/1000
            if v>.05 or v0>.05: print(' ',a,n,'before',round(v0,2),'after',round(v,2),np.round((x^m).bounding_box()).tolist() if v>0 else '')
