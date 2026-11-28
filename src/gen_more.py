import json,glob,csv
TP=json.load(open(glob.glob('/tmp/up3/*Torrey_Pines*.json')[0]))['places']
CV=json.load(open(glob.glob('/tmp/up3/*Carmel_Valley*.json')[0]))['places']
for f,j in [('Torrey_Pines','TP'),('Carmel_Valley','CV')]:
    rows=list(csv.DictReader(open(glob.glob(f'/tmp/up3/*{f}*.csv')[0],encoding='utf-8-sig')))
    js={p['place']:p['status'] for p in (TP if j=='TP' else CV)}
    assert {r['place']:r['status'] for r in rows}==js, f
N=None
O={
"Los Peñasquitos Lagoon viewpoint":(84.05,32.9330,-117.2560,N,"16:43","Viewpoint",15,N,{}),
"Torrey Pines Reserve Extension Trails":(84.08,32.9400,-117.2480,N,"16:43","Hike",45,N,{"warn":"Main reserve is closed for construction; check whether the extension trails are open."}),
"Torrey Pines Golf Course & Driving Range":(84.20,32.9040,-117.2450,N,N,"Activity",60,"Torrey Pines Golf Course",{}),
"Torrey Pines Tandem Paragliding Experience":(84.31,32.8899,-117.2512,N,"16:30","Activity",45,N,{"warn":"Weather dependent; book ahead."}),
"Cliffhanger Café":(84.32,32.8897,-117.2515,"10:00","16:43","Café",30,N,{"tags":["Your pick","Cliff-top"]}),
"Black's Beach viewpoint from Gliderport":(84.33,32.8893,-117.2522,N,"16:43","Viewpoint",15,"Black's Beach",{"tags":["Your pick","Sunset views","No steep descent"],"sunset":True}),
"Los Peñasquitos Canyon Preserve":(84.60,32.9055,-117.2210,N,"16:43","Hike",60,"Los Peñasquitos Canyon",{"tags":["Your pick","Creek & waterfall"],"warn":"⚠️ 2026 wildfire-related trail closures: check with rangers before going.","daylight":True}),
"Del Mar Highlands Town Center":(85.00,32.9500,-117.2335,N,N,"Shopping",30,N,{"tags":["Your pick"]}),
"Sky Deck at Del Mar Highlands":(85.01,32.9505,-117.2330,N,N,"Food & shopping",30,N,{}),
"Cinépolis Luxury Cinemas":(85.02,32.9498,-117.2338,N,N,"Theater",120,N,{}),
"Philz Coffee":(85.03,32.9502,-117.2332,N,N,"Café",15,N,{}),
"SusieCakes":(85.04,32.9501,-117.2336,N,N,"Bakery",15,N,{}),
"North Italia":(85.05,32.9499,-117.2334,N,N,"Restaurant",60,N,{}),
"CAVA":(85.06,32.9503,-117.2337,N,N,"Restaurant",30,N,{}),
"Kiin Extraordinary Thai":(85.07,32.9500,-117.2333,N,N,"Restaurant",50,N,{}),
"Marufuku Ramen":(85.08,32.9497,-117.2335,N,N,"Restaurant",45,N,{}),
"Mendocino Farms":(85.09,32.9502,-117.2339,N,N,"Restaurant",35,N,{}),
"One Paseo":(85.10,32.9535,-117.2320,N,N,"Shopping",40,"One Paseo",{"tags":["Your pick","Open-air district"]}),
"Pigment at One Paseo":(85.11,32.9533,-117.2318,"10:00","20:00","Shopping",20,N,{"tags":["Your pick","Plants & gifts"]}),
"One Paseo Outdoor Art Walk":(85.12,32.9536,-117.2322,N,N,"Art",20,N,{}),
"Parakeet Cafe":(85.13,32.9534,-117.2322,N,N,"Café",30,N,{}),
"Blue Bottle Coffee":(85.14,32.9535,-117.2319,N,N,"Café",15,N,{}),
"Parfait Paris":(85.141,32.9536,-117.2321,N,N,"Dessert",15,N,{}),
"Salt & Straw":(85.142,32.9533,-117.2323,N,N,"Dessert",15,N,{}),
"Postino":(85.143,32.9537,-117.2318,N,N,"Restaurant",50,N,{}),
"Culinary Dropout":(85.144,32.9536,-117.2316,N,N,"Restaurant",60,N,{}),
"One Paseo Annual Tree Lighting & Holiday Band":(85.15,32.9534,-117.2320,"17:30","19:30","Event",60,N,{"tags":["Your pick","Today only 5:30–7:30 PM"]}),
"The Village at Pacific Highlands Ranch":(85.30,32.9590,-117.1950,N,N,"Shopping",30,N,{"tags":["Your pick"]}),
"Ambrogio15":(85.31,32.9592,-117.1953,N,N,"Restaurant",50,N,{}),
}
MERGE={"Torrey Pines State Beach":("torreybeach",84.0),"Torrey Pines Gliderport":("gliderport",84.30)}
ST={"approved":"going","unchecked":"maybe"}
out=[];merge={}
for city,arr,pre in [("Torrey Pines",TP,"tp"),("Carmel Valley",CV,"cv")]:
    for i,p in enumerate(arr):
        nm=p['place'];st=ST[p['status']]
        if nm in MERGE:
            pid,sq=MERGE[nm];merge[pid]={"id":pid,"seq":sq,"status":st,"park":p['parking']};continue
        seq,lat,lng,op,cl,cat,dur,com,extra=O[nm]
        generic='Researched visitor option' in p['note']
        o={"id":f"{pre}{i:02d}","day":1,"seq":seq,"status":st,"name":nm,"area":f"{city} · {'Del Mar Highlands / One Paseo' if city=='Carmel Valley' and lng<-117.23 else ('Pacific Highlands Ranch' if city=='Carmel Valley' and lng>-117.2 else city)}","cat":cat,"dur":dur,"lat":lat,"lng":lng,
           "q":nm+(" San Diego CA" if city=="Torrey Pines" else " Carmel Valley San Diego CA"),"desc":(p['note'] if not generic else f"{cat} option you researched in {city}; left unchecked."),
           "park":p['parking'] or "On-site retail parking","hours":p['access'] or "Check hours","food":p['vegetarian'] or "—","cost":"See venue","wc":"In the center / café",
           "tags":["Your pick"] if st=="going" else []}
        if com:o["commons"]=com
        if op:o["open"]=op
        if cl:o["close"]=cl
        o.update(extra)
        if st!="going":o["tags"]=[t for t in o["tags"] if not t.startswith("Your pick")]
        out.append(o)
open('src/more.js','w').write("const MORE="+json.dumps(out,ensure_ascii=False)+";\nObject.assign(COAST_MERGE,"+json.dumps(merge)+");\n")
from collections import Counter;print(len(out),Counter(o['status'] for o in out),list(merge))
