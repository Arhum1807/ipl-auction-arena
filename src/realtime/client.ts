import type { ClientCommand, ServerMessage } from '../domain/realtime';

type Listener=(message:ServerMessage)=>void;
export class RealtimeClient {
  private socket:WebSocket|null=null; private listeners=new Set<Listener>(); private revision=0; private retry=0; private closed=false; private pending:ClientCommand[]=[];
  onConnection:(state:'connecting'|'connected'|'disconnected'|'reconnecting')=>void=()=>{};
  constructor(private readonly url=import.meta.env.VITE_WS_URL||(import.meta.env.DEV?`ws://${window.location.hostname}:8787`:`${window.location.protocol==='https:'?'wss':'ws'}://${window.location.host}`)){ }
  connect(){
    if(this.socket&&(this.socket.readyState===WebSocket.OPEN||this.socket.readyState===WebSocket.CONNECTING))return;
    this.closed=false;this.onConnection(this.retry?'reconnecting':'connecting');this.socket=new WebSocket(this.url);
    this.socket.onopen=()=>{this.retry=0;this.onConnection('connected');const pending=[...this.pending];this.pending=[];pending.forEach(command=>this.send(command));};
    this.socket.onmessage=e=>{try{const message=JSON.parse(e.data) as ServerMessage;if('snapshot' in message&&(message.type==='room.created'||message.type==='room.joined'||message.type==='room.resumed'))this.revision=message.snapshot.revision;if('snapshot' in message&&message.snapshot.revision<this.revision)return;if('snapshot' in message)this.revision=message.snapshot.revision;this.listeners.forEach(listener=>listener(message));}catch{this.listeners.forEach(listener=>listener({type:'error',code:'INVALID_MESSAGE',message:'Received an invalid server message.'}));}};
    this.socket.onclose=()=>{this.socket=null;if(!this.closed){this.onConnection('disconnected');const delay=Math.min(5000,500*Math.pow(2,this.retry++));window.setTimeout(()=>this.connect(),delay);}};
    this.socket.onerror=()=>this.onConnection('disconnected');
  }
  send(command:ClientCommand){if(this.socket?.readyState!==WebSocket.OPEN){this.pending.push(command);if(this.socket?.readyState!==WebSocket.CONNECTING)this.connect();return false;}this.socket.send(JSON.stringify(command));return true;}
  on(listener:Listener){this.listeners.add(listener);return()=>this.listeners.delete(listener);}
  close(){this.closed=true;this.pending=[];this.socket?.close();this.socket=null;}
}
