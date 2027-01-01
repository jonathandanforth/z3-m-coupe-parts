SRC=open('work/w/build/plate134.py').read(); i=SRC.index("say('writing')"); exec(compile(SRC[:i],'plate','exec'))
import faulthandler; faulthandler.enable()
say('faces',len(s.faces()) if hasattr(s,'faces') else '?'); 
say('one',export_step(s,'work/w/c13/tmpnew/plate_only.step'))
r=import_step('work/w/c13/tmpnew/plate_only.step'); say('read',[val(q) for q in r.solids()],r.bounding_box())
