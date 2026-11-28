# IPL 2026 dataset contract

`ipl-2026.json` contains 540 players for the requested 2026 auction presentation. The official IPL auction API contributes 369 records (77 sold and 292 unsold); the supplied retained marquee pool and named Set 1–4 members are included so the Mega Auction can present the requested order. The loader contract remains stable: `manifest`, `teams`, and `players`.

Each player preserves the official role, base price, auction status, and—when sold—the official auction team and winning bid. `rating` and any headshot/profile metadata are gameplay conveniences; ratings are estimates and are not official rankings. The official source does not publish retention assignments, so `manifest.retentionVerified` remains `false` and Mini Auction stays gated until a separate verified retention/initial-squad import is supplied. Mega Auction uses the full imported pool.

The importer is reproducible with:

```bash
python -I scripts/import-official-ipl.py
npm run validate:data
```

Official sources:

- Overview: https://www.iplt20.com/auction/2026
- Sold API: https://www.iplt20.com/api/bff/auction/2026/sold
- Unsold API: https://www.iplt20.com/api/bff/auction/2026/unsold
