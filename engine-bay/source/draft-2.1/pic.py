from cmp import *
import sys
def M(opt):return ms(skip=[n for n in reg.R if reg.R[n]['group'].startswith('airbox') and opt not in reg.R[n]['group']])
a=photo(M('growl'),'104',bg='#dfe5e8',W=1500,H=1125)[...,:3];b=photo(M('stock'),'103',bg='#dfe5e8')[...,:3]
Image.fromarray(a).save('engine-bay/pictures/engine-bay-growl-airbox.png');Image.fromarray(b).save('engine-bay/pictures/engine-bay-stock-airbox.png')
Image.fromarray(np.vstack([a,b])).resize((1000,1500)).save('pp.png')
