import { readFile } from 'node:fs/promises';

const input=process.argv[2]??'public/data/ipl-2026.json';
const bundle=JSON.parse(await readFile(input,'utf8'));
const errors=[];
const ids=new Set();
const names=new Set();
for(const [index,player] of bundle.players.entries()){
  if(!player.id||ids.has(player.id))errors.push(`players[${index}] duplicate or missing id`);
  ids.add(player.id);
  if(!player.name?.trim())errors.push(`players[${index}] missing name`);
  const normalizedName=player.name.trim().toLocaleLowerCase();
  if(names.has(normalizedName))errors.push(`players[${index}] duplicate player name`);
  names.add(normalizedName);
  if(!['Batter','Bowler','All-rounder','Wicketkeeper'].includes(player.role))errors.push(`players[${index}] invalid role`);
  if(player.auctionStatus&&!['sold','unsold','retained'].includes(player.auctionStatus))errors.push(`players[${index}] invalid auction status`);
  if(!Number.isFinite(player.basePrice)||player.basePrice<0)errors.push(`players[${index}] invalid base price`);
  if(!Number.isFinite(player.rating)||player.rating<0||player.rating>100)errors.push(`players[${index}] invalid rating`);
  if(player.photoUrl&&(!/^https?:\/\//.test(player.photoUrl)||/\s/.test(player.photoUrl)))errors.push(`players[${index}] invalid photo URL`);
}
if(bundle.players.length<350)errors.push(`expected at least 350 players, found ${bundle.players.length}`);
if(errors.length){console.error(errors.join('\n'));process.exit(1);}
console.log(`Validated ${bundle.players.length} unique players from ${input}.`);
