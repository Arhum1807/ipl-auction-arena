# Auction Arena IPL

A browser-first multiplayer IPL auction room.

## Run it

```bash
npm install
npm run dev:full
```

The Vite client runs at `http://localhost:5173`. The authoritative WebSocket room server runs at `ws://localhost:8787`.

For a deployed server, set `VITE_WS_URL` before building the client, for example:

```bash
VITE_WS_URL=wss://your-domain.example/ws npm run build
```

## Current slice

- Server-generated room codes and host identity
- Friends join the same room from separate browser tabs/devices
- Stable participant IDs and resume tokens for reconnects
- Ten IPL franchise seats with atomic server-side team claims
- Host-only auction start
- Unclaimed seats become AI managers when the auction starts
- Mini Auction and Mega Auction selection
- Authoritative server bids, purses, deadlines, and sold/unsold transitions
- Authoritative price ladder: ₹10 lakh below ₹2 Cr; ₹20 lakh at/above ₹2 Cr
- Current-set squad board with purchase prices and remaining purse
- Recent sales feed showing buyer team, set, and final amount
- Two server-authoritative five-minute trade windows: midpoint and post-auction
- Player swaps, multi-player deals, player-plus-cash deals, and cash-only trades
- Pending-offer locking and atomic purse/squad updates on trade acceptance
- Original inline team marks based on franchise colors and monograms (not official logo artwork)
- Responsive auction control-room UI
- Versioned official IPL 2026 dataset at `public/data/ipl-2026.json`
- Results screen ready to hand a squad snapshot to the future season simulator

Rooms are currently held in memory by one Node process. A server restart clears active rooms. Production deployment still needs TLS/WSS, durable storage, and authentication/account integration.

## Data note

The bundled dataset contains 540 players for the 2026 auction presentation: the official IPL auction records plus the supplied retained marquee/set pools. The official source contributes 77 sold and 292 unsold records; the retained/set pools provide the marquee and domestic set presentation requested for the Mega Auction. Auction roles, base prices, sold teams, and winning bids are preserved where published. Ratings and supplemental set metadata are gameplay data. Mini Auction remains gated because official auction results do not provide a verified pre-auction retention/initial-squad dataset.
