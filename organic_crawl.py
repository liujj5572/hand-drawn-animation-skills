"""Original procedural ink demonstration of low-energy crawl. Digital interpolation, not cel animation.
Requires Python 3.10+, NumPy, SciPy, Pillow. Outputs an animated GIF, contact sheet and JSON QC report.
"""
from pathlib import Path
import argparse, json, math
import numpy as np
from PIL import Image, ImageDraw
from scipy.interpolate import RBFInterpolator
from scipy.ndimage import map_coordinates

W,H,FPS,DURATION=500,260,24,4.0
X,Y=np.meshgrid(np.arange(W),np.arange(H))
gx,gy=np.meshgrid(np.linspace(0,W-1,125),np.linspace(0,H-1,65))
grid=np.column_stack([gx.ravel(),gy.ravel()])
ix=X*124/(W-1); iy=Y*64/(H-1)
# All contours deliberately original. A quiet, long-backed cat seen obliquely, head left.
def draw_key():
    scale=3
    im=Image.new("L",(W*scale,H*scale),0); d=ImageDraw.Draw(im)
    def curve(pts,width=1.9):
        p=np.asarray(pts,float)
        for j in range(0,len(p)-1,3):
            a,b,c,e=p[j:j+4]
            u=np.linspace(0,1,35)[:,None]
            q=(1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u*u*c+u**3*e
            for k in range(len(q)-1):
                x,y=q[k]; xx,yy=q[k+1]
                # Controlled width variation, no random frame jitter.
                pen=width*(.8+.2*math.sin(math.pi*(k+.5)/len(q)))
                d.line([(x*scale,y*scale),(xx*scale,yy*scale)],fill=255,width=max(1,round(pen*scale)))
    # head and body silhouette, ear tips distinct; weight in belly and hocks.
    curve([(151,150),(138,148),(124,141),(129,129),(132,119),(140,115),(144,110),(146,101),(145,88),(149,85),(159,88),(167,102),(171,105),(176,100),(192,95),(199,93),(208,98),(211,110),(214,115),(246,105),(263,105),(285,113),(320,120),(343,120),(351,135),(357,146),(355,159),(349,165)],2.3)
    curve([(151,150),(156,158),(170,161),(179,164),(192,170),(204,170),(211,172)],2.0)
    curve([(211,172),(236,169),(257,173),(274,174),(297,176),(323,170),(328,165)],2)
    # Far foreleg separate above ground, near foreleg closer to viewer.
    curve([(171,152),(155,158),(133,159),(115,160),(109,161),(108,166),(114,170),(131,173),(146,169),(160,169),(174,168),(186,164),(191,159)],1.9)
    curve([(209,147),(209,157),(198,170),(187,174),(174,178),(155,178),(152,183),(151,187),(155,191),(169,190),(191,190),(211,184),(218,177)],2.2)
    # Rear limbs: clear far paw and near paw; toe marks minimal.
    curve([(330,147),(340,152),(352,153),(360,154),(367,156),(380,157),(381,162),(381,166),(377,168),(369,168),(356,168),(350,168),(341,167)],1.7)
    curve([(318,145),(308,158),(311,168),(322,174),(333,179),(351,180),(356,183),(359,187),(357,192),(348,192),(336,191),(320,192),(309,186),(301,182),(299,175),(300,170)],2.1)
    # Tail curves from rump trailing on the floor.
    curve([(350,165),(373,177),(396,183),(414,173),(427,168),(435,168),(441,173),(445,176),(439,182),(431,184),(404,196),(375,188),(351,177)],1.9)
    # Face, relaxed eyelids, small wedge nose, whiskers and restrained hatching.
    curve([(138,133),(143,136),(151,136),(155,132)],1.35)
    curve([(170,135),(175,138),(183,138),(187,133)],1.35)
    curve([(150,141),(154,143),(157,143),(160,140)],1.2)
    curve([(156,143),(155,147),(149,148),(147,147)],1)
    curve([(137,143),(130,143),(125,143),(119,141)],.8)
    curve([(175,144),(186,145),(194,144),(199,141)],.8)
    curve([(151,92),(154,96),(157,104),(159,108)],.85)
    curve([(197,99),(193,105),(193,109),(194,114)],.85)
    for a,b in [(196,171),(200,178),(204,185),(319,180),(324,182),(329,183)]:
        curve([(a,b),(a+1,b-1),(a+3,b-3),(a+4,b-4)],.75)
    return np.asarray(im.resize((W,H),Image.Resampling.LANCZOS),dtype=float)/255.

INK=draw_key()
GROUPS={
 'head':[(143,106),(174,113),(178,143),(146,149)],
 'shoulder':[(211,116),(221,144),(218,174)],
 'spine':[(256,119),(275,142),(271,173)],
 'hip':[(321,129),(339,146),(328,171)],
 'tail':[(390,177),(426,177)],
 'f_far':[(116,165),(133,166),(149,166)],
 'f_near':[(159,184),(176,185),(192,183)],
 'h_far':[(360,160),(376,162)],
 'h_near':[(332,186),(352,186)],
}
BASE=np.array([p for g in GROUPS.values() for p in g]+[(25,30),(250,30),(490,30),(25,230),(250,245),(490,230)],float)
S={}; n=0
for k,v in GROUPS.items(): S[k]=slice(n,n+len(v)); n+=len(v)
# Each paw has an independent, smoothly timed reach; y lift is tiny.
PHASES={'f_far':[(.05,.36),(1.88,2.19)],'f_near':[(.48,.78),(2.31,2.61)],
        'h_far':[(.91,1.23),(2.74,3.06)],'h_near':[(1.13,1.43),(2.96,3.26)]}
def ease(u): u=np.clip(u,0.,1.); return u*u*(3-2*u)
def step(t,a,b): return ease((t-a)/(b-a))
def pulse(t,a,b): return math.sin(math.pi*np.clip((t-a)/(b-a),0,1))**2
def phase_shift(t,phases,dx=13,lift=2):
    return np.array([-dx*sum(step(t,a,b) for a,b in phases),-lift*sum(pulse(t,a,b) for a,b in phases)])
def controls(t):
    T=BASE.copy()
    times={'head':(.25,.83),'shoulder':(.31,.92),'spine':(.49,1.22),'hip':(.78,1.52),'tail':(1.03,1.74)}
    for k,(a,b) in times.items():
        delta=-13*(step(t,a,b)+step(t,a+1.83,b+1.83))
        T[S[k],0]+=delta
        if k in ('shoulder','spine','hip'):
            y=BASE[S[k],1]
            T[S[k],1]+=np.clip((174-y)/55,0,1)*7*(pulse(t,a,b)+pulse(t,a+1.83,b+1.83))
        elif k=='head': T[S[k],1]+=1.5*(pulse(t,a,b)+pulse(t,a+1.83,b+1.83))
    for k,phases in PHASES.items():
        T[S[k]]+=phase_shift(t,phases,lift=2 if k.startswith('f') else 1)
    T[n:,0]+= -13*(step(t,.45,1.6)+step(t,2.28,3.43))
    return T
def inverse(t):
    vals=RBFInterpolator(controls(t)/W,BASE/W,kernel='thin_plate_spline',smoothing=0)(grid/W)*W
    return vals[:,0].reshape(gx.shape),vals[:,1].reshape(gy.shape)
def render(t, inv=None):
    xx,yy=inverse(t) if inv is None else inv
    sx=map_coordinates(xx,[iy,ix],order=1,prefilter=False)
    sy=map_coordinates(yy,[iy,ix],order=1,prefilter=False)
    a=map_coordinates(INK,[sy,sx],order=1,mode='constant',cval=0,prefilter=False)
    im=Image.fromarray(np.uint8(255-a*238)).convert('RGB')
    return im
def validate():
    min_jac=float('inf'); stance_max=0.; prev=None; centroid=[]; widths=[]; ink_mass=[]
    for i in range(round(DURATION*FPS)):
        t=i/FPS; T=controls(t)
        inv=inverse(t); xx,yy=inv
        dxdy,dxdx=np.gradient(xx,gy[:,0],gx[0]); dydy,dydx=np.gradient(yy,gy[:,0],gx[0])
        jac=dxdx*dydy-dxdy*dydx
        # Inspect all points, including coarse cells between visible ink.
        min_jac=min(min_jac,float(jac.min()))
        if prev is not None:
            for k,phases in PHASES.items():
                if all(t<=a or (i-1)/FPS>=b for a,b in phases):
                    stance_max=max(stance_max,float(np.max(np.linalg.norm(T[S[k]]-prev[S[k]],axis=1))))
        prev=T
        frame=np.asarray(render(t,inv))[:,:,0]
        ys,xs=np.where(frame<130); assert len(xs)>200
        centroid.append(float(xs.mean())); widths.append(int(xs.max()-xs.min()))
        ink_mass.append(float((255-frame.astype(float)).sum()))
    ratio=max(ink_mass)/min(ink_mass)
    out={'frame_count':round(DURATION*FPS),'minimum_sampled_inverse_jacobian':min_jac,
         'maximum_planted_control_drift_px':stance_max,'centroid_travel_px':centroid[0]-centroid[-1],
         'silhouette_width_change_px':max(widths)-min(widths),'ink_mass_max_min_ratio':ratio}
    assert min_jac>0.1,out
    assert stance_max<1e-8,out
    assert out['centroid_travel_px']>18 and out['silhouette_width_change_px']>=5,out
    assert ratio<1.4,out
    return out
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out',type=Path,default=Path('crawl-output')); ap.add_argument('--check-only',action='store_true')
    args=ap.parse_args(); results=validate(); print(json.dumps(results,indent=2))
    if args.check_only: return
    args.out.mkdir(parents=True,exist_ok=True); (args.out/'quality.json').write_text(json.dumps(results,indent=2)+'\n')
    frames=[render(i/FPS) for i in range(round(DURATION*FPS))]
    frames[0].save(args.out/'crawl.gif',save_all=True,append_images=frames[1:],duration=42,loop=0,disposal=2)
    sheet=Image.new('RGB',(W*2,H*3),'white')
    for j,i in enumerate([0,15,30,45,60,95]): sheet.paste(frames[i],((j%2)*W,(j//2)*H))
    sheet.save(args.out/'contact.png'); Image.fromarray(np.uint8(255-INK*238)).save(args.out/'key.png')
    # Verify the actual deliverable decodes; GIF centisecond timing is approximate.
    with Image.open(args.out/'crawl.gif') as gif:
        assert gif.n_frames>80
        for i in range(gif.n_frames): gif.seek(i); gif.load()
if __name__=='__main__': main()
