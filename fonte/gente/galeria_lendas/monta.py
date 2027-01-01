# Junta os arquivos da página "As lendas de Nassau" (artifact). Rodar da raiz do repositório.
import shutil,json,base64,zlib
B='fonte/gente/';G=B+'galeria_lendas/'
for f in('corpo.js','roupas.js','pecas.js','pirata_pecas.js','lenda_pecas.js'):shutil.copy(B+f,G+f)
# a jaqueta das duas conta como casaco (no jogo, pôr isto em pecas.js ao incluir as lendas)
q=open(G+'pecas.js').read();a="capa=t('casaca')||";assert q.count(a)==1;q=q.replace("casacaP:.5,","casacaP:.5,casacaT:.6,casacaF:.5,").replace("C.grosso=t('casaca')||","C.grosso=t('casacaT')||t('casacaF')||t('casaca')||");open(G+'pecas.js','w').write(q.replace(a,"capa=t('jaquetaB')||t('jaquetaM')||t('casacaT')||t('casacaF')||t('casaca')||"))
for f in('mov.js','letra.woff2','titulo.woff2','ce.webp','ct.webp','placa.webp','placaz.webp'):shutil.copy(B+'galeria_pirata/'+f,G+f)
d=json.load(open('movimentos.json'));u=zlib.decompress(base64.b64decode(d['b']),-15);nb=(len(u)//2)//sum(c['q'] for c in d['C']);e=0;S=[]
Q={'idle-a','idle-talking','walk','walk-female','idle-sword','sword-regular-combo','idle-foldarms'}
for c in d['C']:
    q=c['q'];n=q*nb
    if c['id'] in Q:
        w=bytearray(n*2)
        for k in range(nb):
            s=0
            for f in range(q):
                i=e+k*q+f;s=(s+(u[i]|u[i+n]<<8))&0xffff;o=(f*nb+k)*2;w[o]=s&255;w[o+1]=s>>8
        S.append({**c,'b':base64.b64encode(bytes(w)).decode()})
    e+=n*2
json.dump(S,open(G+'mov.json','w'),separators=(',',':'));print([c['id'] for c in S],nb)
