import { createReadStream, existsSync, statSync } from 'node:fs';
import { extname, join, normalize, sep } from 'node:path';
import { createServer } from 'node:http';
import { WebSocketServer } from 'ws';
import { RoomManager } from './rooms';
import type { ClientCommand } from '../src/domain/realtime';

export function createAuctionServer(){
  const rooms=new RoomManager();
  const distRoot=normalize(join(process.cwd(),'dist'));
  const mime:Record<string,string>={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.jpeg':'image/jpeg','.webp':'image/webp','.ico':'image/x-icon'};
  const httpServer=createServer((req,res)=>{
    const pathname=new URL(req.url??'/',`http://${req.headers.host??'localhost'}`).pathname;
    if(pathname==='/health'||pathname==='/api/health'){res.writeHead(200,{'content-type':'application/json'});res.end(JSON.stringify({status:'ok',service:'auction-arena',rooms:rooms.rooms.size}));return;}
    const relative=pathname==='/'?'index.html':pathname.replace(/^\/+/, '');
    const candidate=normalize(join(distRoot,relative));
    const inside=candidate===distRoot||candidate.startsWith(distRoot+sep);
    const file=existsSync(candidate)&&statSync(candidate).isFile()&&inside?candidate:join(distRoot,'index.html');
    if(!existsSync(file)){res.writeHead(503,{'content-type':'text/plain; charset=utf-8'});res.end('Build not found. Run npm run build first.');return;}
    res.writeHead(200,{'content-type':mime[extname(file)]??'application/octet-stream','cache-control':file.endsWith('index.html')?'no-cache':'public, max-age=31536000, immutable'});createReadStream(file).pipe(res);
  });
  const wss=new WebSocketServer({server:httpServer,maxPayload:16*1024});
  wss.on('connection',socket=>{socket.on('message',raw=>{try{const command=JSON.parse(raw.toString()) as ClientCommand;rooms.handle(socket,command);}catch{socket.send(JSON.stringify({type:'error',code:'INVALID_MESSAGE',message:'Message must be valid JSON.'}));}});socket.on('close',()=>rooms.disconnect(socket));socket.on('error',()=>rooms.disconnect(socket));});
  return {httpServer,wss,rooms};
}

if(process.env.NODE_ENV!=='test'){const {httpServer}=createAuctionServer();const port=Number(process.env.PORT??8787);httpServer.listen(port,()=>console.log(`Auction room server listening on ws://localhost:${port}`));}
