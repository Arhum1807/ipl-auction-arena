const KEY='auction-arena-session';
export type Session={participantId:string;resumeToken:string;roomCode:string;name:string};
export function readSession():Session|null{try{const raw=localStorage.getItem(KEY);return raw?JSON.parse(raw) as Session:null;}catch{return null;}}
export function saveSession(session:Session){localStorage.setItem(KEY,JSON.stringify(session));}
export function clearSession(){localStorage.removeItem(KEY);}
export function newParticipantId(){return crypto.randomUUID();}
