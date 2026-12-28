# Tela do mapa: pega a arte do dono (mapa_guia.jpg) e grava mapa.webp na raiz.
# O que já existe no jogo fica em cor; o resto fica só no lápis. Região nova pronta = novo polígono em COR.
import cv2,numpy as np,os
P=os.path.dirname(os.path.abspath(__file__))+'/';a=cv2.imread(P+'mapa_guia.jpg');H,W=a.shape[:2]
# ilhota do baú (existe no jogo ao sul do cais): cópia da ilhota de cima
x0,y0,x1,y1=258,92,358,162;p=a[y0:y1,x0:x1].copy();h,w=p.shape[:2];cx,cy=625,935;m=np.zeros((h,w),np.uint8);cv2.ellipse(m,(w//2,h//2+4),(46,27),0,0,360,255,-1);cv2.rectangle(m,(28,4),(60,30),255,-1);m=cv2.GaussianBlur(m,(0,0),4)[...,None]/255.
r=a[cy-h//2:cy-h//2+h,cx-w//2:cx-w//2+w];r[:]=(p*m+r*(1-m)).astype(np.uint8)
COR=[[(395,470),(420,428),(500,412),(560,398),(650,398),(690,420),(702,520),(700,640),(740,690),(860,668),(905,700),(890,770),(815,830),(770,900),(790,990),(330,990),(352,930),(270,868),(200,800),(158,740),(200,668),(300,625),(372,560)]]
k=np.zeros((H,W),np.uint8);[cv2.fillPoly(k,[np.array(q,np.int32)],255) for q in COR]
rng=np.random.default_rng(7);n=cv2.resize(rng.random((90,40)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);f=cv2.GaussianBlur(k,(0,0),13).astype(np.float32)/255;f=np.clip((f+(n-.5)*.5-.42)/.16,0,1);f=cv2.GaussianBlur(f,(0,0),.8)[...,None]
g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32);l=np.clip(1-g/(cv2.GaussianBlur(g,(0,0),7)+1),0,1);l=np.clip((l-.05)*1.9,0,1)[...,None]*.62
papel=np.array([230,245,251],np.float32);tinta=np.array([94,48,35],np.float32);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);l*=np.clip((np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))-38)/45,0,1)[...,None]
s=papel*(1-l)+tinta*l
borda=np.ones((H,W,1),np.float32);borda[:36]=borda[988:]=0;borda[:,:36]=borda[:,988:]=0;s=s*borda+papel*(1-borda)
f=f*borda;o=(a*f+s*(1-f)).astype(np.uint8)[14:1010,14:1010]
cv2.imwrite(P+'../../mapa.webp',o,[cv2.IMWRITE_WEBP_QUALITY,84]);cv2.imwrite('/tmp/w/mapa.png',o);print(o.shape,os.path.getsize(P+'../../mapa.webp')//1024,'KB')
