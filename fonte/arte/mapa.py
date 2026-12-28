# Tela do mapa: pega a arte do dono (mapa_guia.jpg) e grava mapa.webp na raiz.
# O que já existe no jogo fica em cor; o resto fica só no lápis. Região nova pronta = novo polígono em COR.
import cv2,numpy as np,os
P=os.path.dirname(os.path.abspath(__file__))+'/';a=cv2.imread(P+'mapa_guia.jpg');H,W=a.shape[:2]
# ilhota do baú (existe no jogo ao sul do cais): cópia menor da ilhota de cima; o meio dela é onde naArte põe a ilha
x0,y0,x1,y1=450,60,536,116;p=cv2.resize(a[y0:y1,x0:x1],None,fx=.76,fy=.72,interpolation=cv2.INTER_AREA);h,w=p.shape[:2];cx,cy=BAU=806,704;m=np.zeros((h,w),np.uint8);cv2.ellipse(m,(w//2,h//2+4),(26,14),0,0,360,255,-1);cv2.rectangle(m,(w//2-12,3),(w//2+12,h//2),255,-1);m=cv2.GaussianBlur(m,(0,0),2.2)[...,None]/255.
r=a[cy-h//2:cy-h//2+h,cx-w//2:cx-w//2+w];r[:]=(p*m+r*(1-m)).astype(np.uint8)
COR=[[(575,395),(600,368),(690,350),(800,350),(870,366),(908,400),(900,470),(960,500),(1000,550),(975,600),(955,640),(968,745),(468,745),(468,684),(400,630),(380,560),(410,515),(500,490),(560,460)]]
k=np.zeros((H,W),np.uint8);[cv2.fillPoly(k,[np.array(q,np.int32)],255) for q in COR]
rng=np.random.default_rng(7);n=cv2.resize(rng.random((90,40)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);f=cv2.GaussianBlur(k,(0,0),13).astype(np.float32)/255;f=np.clip((f+(n-.5)*.5-.42)/.16,0,1);f=cv2.GaussianBlur(f,(0,0),.8)[...,None]
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32);l=np.clip(1-g/(cv2.GaussianBlur(g,(0,0),7)+1),0,1);l=np.clip((l-.05)*1.9,0,1)[...,None]*.62
papel=np.array([230,245,251],np.float32);tinta=np.array([94,48,35],np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);l*=np.clip((np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))-38)/45,0,1)[...,None]
s=papel*(1-l)+tinta*l
borda=np.ones((H,W,1),np.float32);borda[:32]=borda[728:]=0;borda[:,:32]=borda[:,1312:]=0;s=s*borda+papel*(1-borda)
f=f*borda;o=(a*f+s*(1-f)).astype(np.uint8)[14:742,14:1330]
cv2.imwrite(P+'../../mapa.webp',o,[cv2.IMWRITE_WEBP_QUALITY,84]);cv2.imwrite('/tmp/w/mapa.png',o);print(o.shape,os.path.getsize(P+'../../mapa.webp')//1024,'KB')
