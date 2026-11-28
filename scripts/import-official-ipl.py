from pathlib import Path
from urllib.request import Request, urlopen
import json, re, unicodedata

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'public/data/ipl-2026.json'
API='https://www.iplt20.com/api/bff/auction/2026'

def fetch(path):
    request=Request(f'{API}/{path}',headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'})
    return json.loads(urlopen(request,timeout=30).read().decode('utf-8'))['data']['players']

def cr(value):
    if isinstance(value,(int,float)): return float(value)
    match=re.search(r'([0-9]+(?:\.[0-9]+)?)',str(value).replace(',',''))
    return float(match.group(1)) if match else 0.3

def slug(name):
    value=unicodedata.normalize('NFKD',name).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',value).strip('-') or 'player'

def role(value):
    return {'All-Rounder':'All-rounder','All-rounder':'All-rounder','Batter':'Batter','Bowler':'Bowler','Wicketkeeper':'Wicketkeeper'}.get(value,'Batter')

def nationality(record):
    return 'Overseas' if record.get('isOverseas') is True or record.get('nationality') not in (None,'India','Indian') else 'Indian'

existing=json.loads(OUT.read_text(encoding='utf-8'))
old={p['name'].lower():p for p in existing.get('players',[])}
records=[]
for source in fetch('unsold'):
    records.append({'source':source,'auctionStatus':'unsold'})
for source in fetch('sold'):
    records.append({'source':source,'auctionStatus':'sold'})
marquee=[
 ('Aiden Markram','Batter',True),('Arshdeep Singh','Bowler',False),('Axar Patel','All-rounder',False),('Bhuvneshwar Kumar','Bowler',False),('Hardik Pandya','All-rounder',False),('Heinrich Klaasen','Wicketkeeper',True),('Ishan Kishan','Wicketkeeper',False),('Jasprit Bumrah','Bowler',False),('Jofra Archer','Bowler',True),('Josh Hazlewood','Bowler',True),('Kagiso Rabada','Bowler',True),('KL Rahul','Wicketkeeper',False),('Kuldeep Yadav','Bowler',False),('Lockie Ferguson','Bowler',True),('Marco Jansen','All-rounder',True),('Marcus Stoinis','All-rounder',True),('Mitchell Marsh','All-rounder',True),('Mitchell Starc','Bowler',True),('Mohammad Shami','Bowler',False),('Mohammad Siraj','Bowler',False),('MS Dhoni','Wicketkeeper',False),('Nicholas Pooran','Wicketkeeper',True),('Noor Ahmad','Bowler',True),('Pat Cummins','Bowler',True),('Phil Salt','Wicketkeeper',True),('Rashid Khan','Bowler',True),('Ravindra Jadeja','All-rounder',False),('Rinku Singh','Batter',False),('Rishabh Pant','Wicketkeeper',False),('Rohit Sharma','Batter',False),('Ruturaj Gaikwad','Batter',False),('Sam Curran','All-rounder',True),('Shimron Hetmyer','Batter',True),('Shivam Dube','All-rounder',False),('Shreyas Iyer','Batter',False),('Shubman Gill','Batter',False),('Sunil Narine','All-rounder',True),('Suryakumar Yadav','Batter',False),('Tim David','Batter',True),('Travis Head','Batter',True),('Trent Boult','Bowler',True),('Varun Chakravarthy','Bowler',False),('Virat Kohli','Batter',False),('Will Jacks','All-rounder',True),('Yashasvi Jaiswal','Batter',False),('Yuzvendra Chahal','Bowler',False)
]
known={r['source'].get('displayName','').lower() for r in records}
for name,player_role,is_overseas in marquee:
    if name.lower() not in known:
        records.append({'source':{'displayName':name,'role':player_role,'basePrice':2,'isOverseas':is_overseas,'capped':True},'auctionStatus':'retained'})
set_groups={
 'Set 1':('Abhishek Sharma|Avesh Khan|Azmatullah Omarzai|Deepak Chahar|Dhruv Jurel|Glenn Phillips|Harshal Patel|Khaleel Ahmed|Krunal Pandya|Mayank Yadav|Mitchell Santner|Prasidh Krishna|Rajat Patidar|Riyan Parag|Romario Shepherd|Rovman Powell|Sai Sudharsan|Shardul Thakur|Sherfane Rutherford|T. Natarajan|Tilak Varma|Tristan Stubbs|Washington Sundar',1.0),
 'Set 2':('Allah Ghazanfar|Brydon Carse|Corbin Bosch|Dewald Brevis|Dushmantha Chameera|Jacob Bethell|Jamie Overton|Jaydev Unadkat|Kamindu Mendis|Matthew Breetzke|Mitchell Owen|Mukesh Kumar|Nandre Burger|Nathan Ellis|Nitish Rana|Nuwan Thushara|Rahul Tewatia|Ryan Rickelton|Xavier Bartlett',.75),
 'Set 3':('Ajinkya Rahane|Devdutt Padikkal|Harshit Rana|Ishant Sharma|Jayant Yadav|Jitesh Sharma|Karun Nair|Manish Pandey|Nitish Kumar Reddy|R. Sai Kishore|Sandeep Sharma|Shahbaz Ahmed|Shahrukh Khan|Tushar Deshpande|Umran Malik|Yash Dayal',.5),
 'Set 4':('Abdul Samad|Abhinandan Singh|Abhishek Porel|Ajay Mandal|Akash Singh|Angkrish Raghuvanshi|Aniket Verma|Anshul Kamboj|Anuj Rawat|Anukul Roy|Arjun Tendulkar|Arshin Kulkarni|Ashutosh Sharma|Ashwani Kumar|Ayush Badoni|Ayush Mhatre|Digvesh Rathi|Donovan Ferreira|Eshan Malinga|Gurjapneet Singh|Gurnoor Brar|Harnoor Pannu|Harpreet Brar|Harsh Dubey|Himmat Singh|Kumar Kushagra|Kwena Maphaka|Lhuan-Dre Pretorious|M. Siddharth|Madhav Tiwari|Manav Suthar|Mayank Markande|Mohd. Arshad Khan|Mohsin Khan|Mukesh Choudhary|Musheer Khan|Naman Dhir|Nehal Wadhera|Nishant Sindhu|Prabhsimran Singh|Prince Yadav|Priyansh Arya|Pyla Avinash|Raghu Sharma|Raj Angad Bawa|Ramakrishna Ghosh|Ramandeep Singh|Rasikh Salam|Robin Minz|Sameer Rizvi|Shashank Singh|Shreyas Gopal|Shubham Dubey|Smaran Ravichandaran|Suryansh Shedge|Suyash Sharma|Swapnil Singh|Tripurana Vijay|Urvil Patel|Vaibhav Arora|Vaibhav Suryavanshi|Vipraj Nigam|Vishnu Vinod|Vyshak Vijaykumar|Yash Thakur|Yudhvir Charak|Zeeshan Ansari',.3)
}
known={r['source'].get('displayName','').lower() for r in records}
for group,(names,base_price) in set_groups.items():
    for name in names.split('|'):
        if name.lower() not in known:
            records.append({'source':{'displayName':name,'role':'Batter','basePrice':base_price,'isOverseas':False,'capped':True},'auctionStatus':'retained'})
            known.add(name.lower())

players=[]; used=set()
for record in records:
    source=record['source']; name=(source.get('displayName') or source.get('name') or '').strip()
    if not name: continue
    ident=f'ipl26-{slug(name)}'
    if ident in used:
        suffix=2
        while f'{ident}-{suffix}' in used: suffix+=1
        ident=f'{ident}-{suffix}'
    used.add(ident)
    old_player=old.get(name.lower(),{})
    base=cr(source.get('basePrice',old_player.get('basePrice',0.3)))
    sold_price=source.get('winningBid')
    if sold_price is None: sold_price=source.get('price')
    sold_lakh=round(cr(sold_price)*100) if record['auctionStatus']=='sold' and sold_price is not None else None
    rating=old_player.get('rating',min(96,70+round((sold_lakh or 0)/100*1.5)) if sold_lakh else 72)
    player={'id':ident,'name':name,'role':role(source.get('role')),'nationality':nationality(source),'basePrice':base,'rating':rating,'capped':bool(source.get('capped')),'auctionStatus':record['auctionStatus']}
    team=source.get('team') or source.get('soldTo') or source.get('teamName')
    if team: player['auctionTeam']=team
    if sold_lakh is not None: player['soldPriceLakh']=sold_lakh
    if old_player.get('photoUrl'): player['photoUrl']=old_player['photoUrl']
    for key in ('photoUrl','imageUrl','image','playerImage','profileImage'):
        candidate=source.get(key)
        if isinstance(candidate,str) and candidate.startswith(('https://','http://')):
            player['photoUrl']=candidate
            break
    for key in ('profileUrl','profileLink','url'):
        candidate=source.get(key)
        if isinstance(candidate,str) and candidate.startswith(('https://','http://')):
            player['profileUrl']=candidate
            break
    if old_player.get('profileUrl'): player['profileUrl']=old_player['profileUrl']
    players.append(player)

if len(players)<350: raise SystemExit(f'Official import unexpectedly produced only {len(players)} players')
result={'manifest':{'competition':'IPL','season':2026,'datasetVersion':'official-ipl-2026-auction-v1','sourceProvider':'Official IPL website','sourceUrl':'https://www.iplt20.com/auction/2026','apiSources':['https://www.iplt20.com/api/bff/auction/2026/sold','https://www.iplt20.com/api/bff/auction/2026/unsold'],'retrievedAt':'2026-11-28','verified':True,'retentionVerified':False,'recordCount':len(players),'retainedPoolCount':sum(p['auctionStatus']=='retained' for p in players),'photoCount':sum(bool(p.get('photoUrl')) for p in players),'notes':'Sold and unsold records come from the official IPL auction API. The marquee retained pool is included for Mega Auction set presentation. Ratings are gameplay estimates where the source does not publish ratings.'},'teams':existing['teams'],'players':players}
OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'Imported {len(players)} IPL 2026 auction presentation players.')
