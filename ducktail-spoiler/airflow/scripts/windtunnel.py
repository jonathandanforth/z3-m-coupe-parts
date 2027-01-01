#!/usr/bin/env python3
"""Virtual wind tunnel for the M Coupe bodies. Same setup for every body. See README.md.
  windtunnel.py prep  CASE BODY CELL [MODEL]   write a case (CELL = base cell in m; the surface cell is CELL/32)
  windtunnel.py mesh  CASE                     build the mesh
  windtunnel.py solve CASE ITERATIONS [FROM]   run or continue the solver (FROM = case to start the air from)
  windtunnel.py force CASE [LAST_N]            averaged coefficients
BODY is bare, plain or wiper."""
import sys,os,subprocess,json,re
os.environ.setdefault('WM_PROJECT_DIR','/usr/share/openfoam')
import numpy as np, trimesh
from scipy.spatial import cKDTree
CAR=os.environ.get('CAR_DIR',os.path.join(os.path.dirname(os.path.abspath(__file__)),'car/'))
FILES=dict(bare='m-coupe-no-spoiler.stl',plain='m-coupe-plain-ducktail.stl',wiper='m-coupe-wiper-cutout-ducktail.stl')
SPOIL=dict(plain='spoiler-only-plain.stl',wiper='spoiler-only-wiper-cutout.stl')
V=31.29; NU=1.5e-5; RHO=1.2; AREA=1.77; WB=2.459          # 70 mph, m2/s, kg/m3, m2, m
WHEELS=dict(wheelF=(.711,.225,0.,.317,.305),wheelR=(.746,.245,WB,.314,.303))  # x centre, width, y, radius, hub height
GROUND=.005                                                  # floor sits 5 mm up the tyre so the contact edge can be meshed
HDR='FoamFile{version 2.0;format ascii;class %s;object %s;}\n'
def w(p,cls,s):
    os.makedirs(os.path.dirname(p),exist_ok=True); s=HDR%(cls,os.path.basename(p))+s
    if 'fvSchemes' not in p:   # OpenFOAM needs a space before '(' and '{', except in quoted patterns and names like grad(U)
        s=''.join(q if i%2 else re.sub(r'(?<=[\w])(?<!grad)([({])',r' \1',q) for i,q in enumerate(re.split(r'("[^"]*")',s)))
    else: s=s.replace('{',' {')
    open(p,'w').write(s)
def stl(path,regions):
    with open(path,'w') as f:
        for n,T in regions.items():
            N=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); N/=np.linalg.norm(N,axis=1)[:,None]+1e-30
            f.write(f'solid {n}\n')
            for t,q in zip(T,N): f.write('facet normal %g %g %g\nouter loop\n'%tuple(q)+''.join('vertex %.7g %.7g %.7g\n'%tuple(v) for v in t)+'endloop\nendfacet\n')
            f.write(f'endsolid {n}\n')
def prep(case,body,cell,model='kOmegaSST'):
    cell=float(cell); os.makedirs(case+'/constant/triSurface',exist_ok=True)
    m=trimesh.load(CAR+FILES[body]); T=m.triangles/1000.; lab=np.full(len(T),'body',object)
    for n,(xc,wd,y,R,h) in WHEELS.items():
        r=np.hypot(T[:,:,1]-y,T[:,:,2]-h); lab[((r<R+.0015)&(abs(abs(T[:,:,0])-xc)<wd/2+.0015)).all(1)]=n
    if body in SPOIL:
        s=trimesh.load(CAR+SPOIL[body]); k=cKDTree(s.sample(600000)/1000.)
        P=np.concatenate([T,T.mean(1)[:,None]],1); d=k.query(P.reshape(-1,3))[0].reshape(-1,4); lab[(d<.0025).all(1)]='spoiler'
    reg={n:T[lab==n] for n in ('body','wheelF','wheelR','spoiler') if (lab==n).any()}
    print(case,{n:len(t) for n,t in reg.items()}); stl(case+'/constant/triSurface/car.stl',reg)
    stl(case+'/constant/triSurface/zone.stl',{'zone':trimesh.load(CAR+SPOIL['plain']).triangles/1000.})   # same fine zone in every case
    w(case+'/system/surfaceFeatureExtractDict','dictionary','car.stl{extractionMethod extractFromSurface;extractFromSurfaceCoeffs{includedAngle 145;}subsetFeatures{nonManifoldEdges yes;openEdges yes;}writeObj no;}')
    X,Y0,Y1,Z=6.4,-9.6,20.8,6.4; n=[round(X/cell),round((Y1-Y0)/cell),round((Z)/cell)]
    v=[(0,Y0,GROUND),(X,Y0,GROUND),(X,Y1,GROUND),(0,Y1,GROUND)]; v+=[(a,b,Z+GROUND) for a,b,_ in v]
    w(case+'/system/blockMeshDict','dictionary','convertToMeters 1;vertices('+' '.join('(%g %g %g)'%q for q in v)+f');blocks(hex(0 1 2 3 4 5 6 7)({n[0]} {n[1]} {n[2]})simpleGrading(1 1 1));edges();'
      'boundary(inlet{type patch;faces((0 1 5 4));}outlet{type patch;faces((3 7 6 2));}ground{type wall;faces((0 3 2 1));}top{type patch;faces((4 5 6 7));}side{type patch;faces((1 2 6 5));}centre{type symmetryPlane;faces((0 4 7 3));});')
    boxes=dict(far=((-1,-3,-1),(2.4,13,2.6),2),near=((-1,-1.4,-1),(1.4,7.5,1.75),3),wake=((-1,2.4,-1),(1.05,4.7,1.4),4),tail=((-1,2.72,.6),(.9,3.5,1.32),5))
    regs=''.join(f'{k}{{type {"wall" if k!="none" else ""};}}' for k in ())
    w(case+'/system/snappyHexMeshDict','dictionary','castellatedMesh true;snap true;addLayers true;geometry{car.stl{type triSurfaceMesh;name car;regions{'+''.join(f'{r}{{name {r};}}' for r in reg)+'}}zone.stl{type triSurfaceMesh;name zone;}'
      +''.join(f'{k}{{type searchableBox;min ({a[0]} {a[1]} {a[2]});max ({b[0]} {b[1]} {b[2]});}}' for k,(a,b,_) in boxes.items())+'}\n'
      'castellatedMeshControls{maxLocalCells 20000000;maxGlobalCells 20000000;minRefinementCells 10;maxLoadUnbalance 0.1;nCellsBetweenLevels 3;features({file "car.eMesh";level 5;});'
      'refinementSurfaces{car{level (4 5);regions{'+('spoiler{level (6 6);}' if 'spoiler' in reg else '')+'}patchInfo{type wall;}}}resolveFeatureAngle 30;'
      'refinementRegions{'+''.join(f'{k}{{mode inside;levels((1E15 {l}));}}' for k,(_,_,l) in boxes.items())+'zone{mode distance;levels((0.03 6));}}locationInMesh (3.0123 -5.0217 3.0341);allowFreeStandingZoneFaces true;}\n'
      'snapControls{nSmoothPatch 3;tolerance 2.0;nSolveIter 50;nRelaxIter 5;nFeatureSnapIter 10;implicitFeatureSnap false;explicitFeatureSnap true;multiRegionFeatureSnap false;}\n'
      'addLayersControls{relativeSizes true;layers{"(body|spoiler|wheelF|wheelR)"{nSurfaceLayers 3;}}expansionRatio 1.25;finalLayerThickness 0.4;minThickness 0.1;nGrow 0;featureAngle 130;slipFeatureAngle 30;nRelaxIter 3;nSmoothSurfaceNormals 1;nSmoothNormals 3;nSmoothThickness 10;maxFaceThicknessRatio 0.5;maxThicknessToMedialRatio 0.3;minMedialAxisAngle 90;nBufferCellsNoExtrude 0;nLayerIter 30;}\n'
      'meshQualityControls{maxNonOrtho 65;maxBoundarySkewness 20;maxInternalSkewness 4;maxConcave 80;minVol 1e-14;minTetQuality 1e-15;minArea -1;minTwist 0.02;minDeterminant 0.001;minFaceWeight 0.05;minVolRatio 0.01;minTriangleTwist -1;nSmoothScale 4;errorReduction 0.75;relaxed{maxNonOrtho 70;}}\ndebug 0;mergeTolerance 1e-6;')
    ke=model!='kOmegaSST'; k0=.06; om=k0/(20*NU); walls='"(body|spoiler)"'
    I=f'inlet{{type fixedValue;value $internalField;}}"(top|side)"{{type slip;}}centre{{type symmetryPlane;}}'
    rot=''.join(f'{n}{{type rotatingWallVelocity;origin (0 {y} {h});axis (1 0 0);omega {V/h};value uniform (0 0 0);}}' for n,(_,_,y,R,h) in WHEELS.items())
    out='outlet{type inletOutlet;inletValue $internalField;value $internalField;}'
    f=lambda n,dim,i,b: w(f'{case}/0/{n}','volVectorField' if n=='U' else 'volScalarField',f'dimensions {dim};internalField uniform {i};boundaryField{{{b}}}')
    f('U','[0 1 -1 0 0 0 0]',f'(0 {V} 0)',I+f'outlet{{type inletOutlet;inletValue uniform (0 0 0);value $internalField;}}ground{{type fixedValue;value uniform (0 {V} 0);}}{walls}{{type noSlip;}}'+rot)
    allw='"(body|spoiler|wheelF|wheelR|ground)"'
    f('p','[0 2 -2 0 0 0 0]',0,'inlet{type zeroGradient;}"(top|side)"{type slip;}centre{type symmetryPlane;}outlet{type fixedValue;value uniform 0;}'+allw+'{type zeroGradient;}')
    f('k','[0 2 -2 0 0 0 0]',k0,I+out+allw+'{type kqRWallFunction;value $internalField;}')
    f('omega','[0 0 -1 0 0 0 0]',om,I+out+allw+'{type omegaWallFunction;blended true;value $internalField;}') if not ke else f('epsilon','[0 2 -3 0 0 0 0]',.09*k0*om,I+out+allw+'{type epsilonWallFunction;value $internalField;}')
    f('nut','[0 2 -1 0 0 0 0]',20*NU,'"(inlet|outlet)"{type calculated;value $internalField;}"(top|side)"{type slip;}centre{type symmetryPlane;}'+allw+'{type nutkWallFunction;value uniform 0;}')
    w(case+'/constant/transportProperties','dictionary',f'transportModel Newtonian;nu {NU};')
    w(case+'/constant/turbulenceProperties','dictionary',f'simulationType RAS;RAS{{RASModel {model};turbulence on;printCoeffs off;}}')
    w(case+'/system/fvSchemes','dictionary','ddtSchemes{default steadyState;}gradSchemes{default cellLimited Gauss linear 1;grad(p) Gauss linear;}divSchemes{default none;div(phi,U) bounded Gauss linearUpwind grad(U);div(phi,k) bounded Gauss upwind;div(phi,omega) bounded Gauss upwind;div(phi,epsilon) bounded Gauss upwind;div((nuEff*dev2(T(grad(U))))) Gauss linear;}laplacianSchemes{default Gauss linear limited 0.5;}interpolationSchemes{default linear;}snGradSchemes{default limited 0.5;}wallDist{method meshWave;}')
    w(case+'/system/fvSolution','dictionary','solvers{"(p|Phi)"{solver GAMG;smoother GaussSeidel;tolerance 1e-8;relTol 0.05;}"(U|k|omega|epsilon)"{solver smoothSolver;smoother GaussSeidel;tolerance 1e-9;relTol 0.1;nSweeps 1;}}SIMPLE{nNonOrthogonalCorrectors 0;consistent yes;pRefCell 0;pRefValue 0;}potentialFlow{nNonOrthogonalCorrectors 5;}relaxationFactors{fields{p 0.9;}equations{U 0.8;"(k|omega|epsilon)" 0.7;}}cache{grad(U);}')
    json.dump(dict(body=body,cell=cell,model=model),open(case+'/case.json','w')); control(case,10)
def control(case,end):
    fo=lambda n,p:f'{n}{{type forces;libs("libforces.so");patches({p});rho rhoInf;rhoInf {RHO};CofR (0 0 0);writeControl timeStep;writeInterval 1;log no;}}'
    sp='spoiler' if json.load(open(case+'/case.json'))['body']!='bare' else ''
    av='avg{type fieldAverage;libs("libfieldFunctionObjects.so");writeControl writeTime;timeStart %d;restartOnRestart true;fields(U{mean on;prime2Mean off;base time;}p{mean on;prime2Mean off;base time;}k{mean on;prime2Mean off;base time;});}'%int(os.environ.get('AVG_FROM',400))
    w(case+'/system/controlDict','dictionary',f'application simpleFoam;startFrom latestTime;startTime 0;stopAt endTime;endTime {end};deltaT 1;writeControl timeStep;writeInterval {os.environ.get("WRITE",200)};purgeWrite 1;writeFormat binary;writePrecision 8;timeFormat general;timePrecision 6;runTimeModifiable true;functions{{'+fo('all','body wheelF wheelR '+sp)+(fo('spoil',sp) if sp else '')+fo('wheels','wheelF wheelR')+av+'}')
def run(case,cmd,log,mode='w'):
    r=subprocess.call(cmd,cwd=case,shell=True,stdout=open(f'{case}/{log}.log',mode),stderr=subprocess.STDOUT)
    if r: sys.exit(f'{case}: {log} failed, see {case}/{log}.log')
def mesh(case):
    for c in ('blockMesh','surfaceFeatureExtract','snappyHexMesh -overwrite','checkMesh'): run(case,c,c.split()[0])
    t=open(case+'/checkMesh.log').read(); print(case,re.search(r'cells: +\d+',t)[0],re.search(r'Max: .*average.*|non-orthogonality Max.*',t)[0],t.count('***'),'mesh warnings')
def solve(case,n,src=None):
    t=max([int(d) for d in os.listdir(case) if d.isdigit()]); control(case,t+int(n))
    if t==0:
        if src: run(case,f'mapFields {os.path.abspath(src)} -sourceTime latestTime -consistent','map')
        else: run(case,'potentialFoam -initialiseUBCs','potential')
        subprocess.call('rm -f 0/phi 0/*Mean* 0/Phi',cwd=case,shell=True)
    run(case,'simpleFoam','solve','a')
def series(case,name='all'):
    F={};M={}
    for t in sorted(os.listdir(f'{case}/postProcessing/{name}'),key=float):
        d=f'{case}/postProcessing/{name}/{t}/'
        # a restart from the same step writes a second file beside the first (force_1000.dat); newer files win
        for f in sorted(os.listdir(d),key=lambda f:os.path.getmtime(d+f)):
            D=F if f.startswith('force') else M
            for l in open(d+f):
                if l[0]!='#': q=[float(x) for x in re.sub('[()]',' ',l).split()]; D[q[0]]=q[1:4]
    it=np.array(sorted(F)); F=np.array([F[i] for i in it]); M=np.array([M[i] for i in it]); c=2/(.5*RHO*V*V*AREA)   # x2: half car
    cr=M[:,0]/WB; return it,np.c_[F[:,1],F[:,2],F[:,2]-cr,cr]*c                      # Cd, Cl, Cl front, Cl rear
def force(case,last=300):
    for n in ('all','spoil','wheels'):
        if os.path.isdir(f'{case}/postProcessing/{n}'):
            it,C=series(case,n); C=C[-int(last):]; h=len(C)//2
            print(f'{case:12s}{n:7s} it {int(it[-1])} Cd {C[:,0].mean():.4f} Cl {C[:,1].mean():+.4f} front {C[:,2].mean():+.4f} rear {C[:,3].mean():+.4f} | sd',C.std(0).round(4),'drift',(C[h:].mean(0)-C[:h].mean(0)).round(4))
if __name__=='__main__': globals()[sys.argv[1]](*sys.argv[2:])
