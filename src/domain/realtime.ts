import type { AuctionMode, AuctionSet, AuctionState, Bid, ChatMessage, CompletedTrade, Player, SaleRecord, Slot, Team, TeamId, TradeProposal, TradeWindowNumber, TradeWindowStatus } from './types';

export type Participant = { id:string; name:string; teamId:TeamId|null; isHost:boolean; connected:boolean; lastSeenAt:number };
export type ServerSlot = Slot & { participantId:string|null };
export type AuctionSnapshot = { roomCode:string; revision:number; phase:AuctionState['phase']; mode:AuctionMode; hostParticipantId:string; participants:Participant[]; slots:ServerSlot[]; queue:string[]; queueIndex:number; currentPlayerId:string|null; currentBid:number; currentBidLakh:number; nextBidLakh:number; leadingTeamId:TeamId|null; bids:Bid[]; log:string[]; datasetStatus:string; deadlineAt:number|null; bidDurationMs:number; paused:boolean; pausedRemainingMs:number|null; serverNow:number; sets:AuctionSet[]; currentSetId:string|null; soldPlayers:SaleRecord[]; unsoldPlayerIds:string[]; skippedPlayerIds:string[]; chatMessages:ChatMessage[]; tradeWindow:TradeWindowNumber|null; tradeStatus:TradeWindowStatus; tradeDeadlineAt:number|null; usedTradeWindows:TradeWindowNumber[]; tradeProposals:TradeProposal[]; completedTrades:CompletedTrade[] };
export type ClientCommand =
  | {type:'room.create'; name:string; participantId:string}
  | {type:'room.join'; roomCode:string; name:string; participantId:string}
  | {type:'room.resume'; roomCode:string; participantId:string; resumeToken:string}
  | {type:'room.claimTeam'; teamId:TeamId}
  | {type:'auction.start'; mode:AuctionMode}
  | {type:'auction.end'}
  | {type:'auction.pause'}
  | {type:'auction.resume'}
  | {type:'auction.setTimer'; seconds:number}
  | {type:'auction.skipSet'}
  | {type:'auction.bid'; amount:number}
  | {type:'auction.pass'}
  | {type:'trade.propose'; targetTeamId:TeamId; offeredPlayerIds:string[]; requestedPlayerIds:string[]; cashLakh:number}
  | {type:'trade.accept'; proposalId:string}
  | {type:'trade.reject'; proposalId:string}
  | {type:'trade.cancel'; proposalId:string}
  | {type:'trade.start'}
  | {type:'trade.close'}
  | {type:'chat.send'; text:string}
  | {type:'ping'};
export type ServerMessage =
  | {type:'room.created'|'room.joined'|'room.resumed'; participantId:string; resumeToken:string; snapshot:AuctionSnapshot}
  | {type:'snapshot'; snapshot:AuctionSnapshot}
  | {type:'error'; code:string; message:string}
  | {type:'pong'; serverTime:number};
export type DatasetBundle = { manifest:{datasetVersion:string; sourceProvider:string; sourceUrl:string; verified:boolean; retentionVerified?:boolean; recordCount?:number; soldCount?:number; unsoldCount?:number}; teams:Team[]; players:Player[] };
