// Google de mentira para as provas: /auth volta sozinho com um código, /token entrega quem é (a pessoa de /quem?s=)
import {createServer} from 'node:http';let sub='111';const C={};createServer(async(r,w)=>{const u=new URL(r.url,'http://x'),q=u.searchParams;let t='';for await(const x of r)t+=x;
 if(u.pathname==='/quem'){sub=q.get('s');return w.end('ok')}
 if(u.pathname==='/auth'){const c='c'+Math.random();C[c]=q.get('nonce');w.writeHead(302,{location:q.get('redirect_uri')+'?state='+encodeURIComponent(q.get('state'))+'&code='+c});return w.end()}
 const c=new URLSearchParams(t).get('code');w.writeHead(200,{'content-type':'application/json'});w.end(JSON.stringify({id_token:'x.'+Buffer.from(JSON.stringify({iss:'https://accounts.google.com',aud:'id',sub,nonce:C[c],exp:Date.now()/1000+600})).toString('base64url')+'.y'}))}).listen(8798);
