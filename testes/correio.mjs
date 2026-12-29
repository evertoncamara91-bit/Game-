// correio local para o teste do jogar junto: node testes/correio.mjs
import aedes from 'aedes';import {createServer} from 'node:http';import {WebSocketServer,createWebSocketStream} from 'ws';
const b=aedes.Aedes?await(aedes.Aedes.createBroker?.()??new aedes.Aedes()):aedes(),s=createServer();new WebSocketServer({server:s,handleProtocols:()=>'mqtt'}).on('connection',w=>b.handle(createWebSocketStream(w)));s.listen(8790,()=>console.log('correio'));
