import json,glob
U='/tmp/up2/'
def L(p): return json.load(open(glob.glob(U+'*'+p)[0]))
ENC=L('Encinitas_All_Places_Data.json')['places']
CAR=L('Cardiff_Final_Going_Alternatives_2026-11-28.json')['places']
SOL=L('Solana_Beach_Final_Going_Alternatives_2026-11-28.json')['places']
DM=L('Del_Mar_Final_Going_Alternatives_2026-11-28.json')
# name -> seq, lat, lng, open, close, cat, dur, commons, extra
N=None
O={
# ---------- ENCINITAS (from San Elijo Hills down Encinitas Blvd, up to Leucadia, then south along 101) ----------
"Mochichis":(80.00,33.0455,-117.2600,"09:00","21:00","Dessert",20,N,{}),
"San Dieguito Art Guild Holiday Bazaar":(80.02,33.0590,-117.2690,"10:00","16:00","Market",30,N,{"tags":["Your pick","Today only 10–4"]}),
"San Diego Botanic Garden":(80.04,33.0530,-117.2790,"09:00","15:00","Garden",75,"San Diego Botanic Garden",{"tags":["Your pick","Last ticket 3 PM"]}),
"Lightscape at San Diego Botanic Garden":(80.05,33.0532,-117.2792,"17:00","21:30","Event",75,N,{"tags":["Your pick","🎟️ Ticket needed","Evening only"],"warn":"⚠️ Needs a ticket for an evening time slot; Nov 28 was reported SOLD OUT. Check Fever before going."}),
"San Dieguito Heritage Museum at Heritage Ranch":(80.06,33.0550,-117.2770,"12:00","16:00","History",30,N,{}),
"ICA North":(80.07,33.0545,-117.2780,N,N,"Art",30,N,{}),
"Heal Botanics at Fox Point Farms":(80.09,33.0690,-117.2840,"10:00","15:00","Shopping",15,N,{}),
"Fox Point Farms & tractor tour":(80.10,33.0688,-117.2838,"09:00","16:00","Farm",60,N,{"tags":["Your pick","Tours every 30 min (not 1–1:30)"]}),
"Le Papagayo":(80.12,33.0620,-117.3010,"08:00","21:00","Restaurant",50,N,{}),
"Leucadia Highway 101 as separate sightseeing stop":(80.13,33.0640,-117.3020,N,N,"Neighbourhood",20,N,{}),
"Beacon’s Beach":(80.14,33.0645,-117.3045,N,N,"Beach",20,N,{}),
"The Mudd House — Build Your Own Mug":(80.15,33.0590,-117.3000,"10:30","12:00","Workshop",90,N,{"tags":["Your pick","Book ahead · 10:30–noon only"],"warn":"⚠️ Fixed workshop 10:30 AM–noon, 8 people max, $85 each. Book ahead."}),
"Pannikin Coffee & Tea":(80.17,33.0555,-117.2975,"06:00","17:00","Café",25,"Pannikin Coffee and Tea Encinitas",{"tags":["Your pick","Historic train station"]}),
"Cali Cream":(80.19,33.0478,-117.2955,"10:00","22:00","Dessert",15,N,{}),
"Encinitas Boathouses":(80.20,33.0465,-117.2945,N,N,"Architecture",10,"Encinitas boathouses",{}),
"Encinitas Library Ocean-View Terrace":(80.22,33.0430,-117.2945,"10:00","17:00","Viewpoint",20,"Encinitas Library",{"tags":["Your pick","Ocean terrace"]}),
"Dave’s Rock Garden":(80.23,33.0440,-117.2950,N,N,"Art",10,N,{}),
"D Street Viewpoint & Coastal Stairway":(80.24,33.0420,-117.2960,N,N,"Viewpoint",10,N,{}),
"Moonlight State Beach":(80.25,33.0475,-117.2985,N,N,"Beach",30,"Moonlight State Beach",{}),
"Downtown Encinitas — Coast Highway 101":(80.30,33.0450,-117.2930,N,N,"Neighbourhood",30,"Encinitas, California",{"tags":["Your pick","Walk it"]}),
"Encinitas 1883 Schoolhouse":(80.31,33.0455,-117.2925,N,N,"History",10,N,{}),
"Para Café":(80.32,33.0465,-117.2935,N,N,"Café",20,N,{}),
"Herb & Sea":(80.33,33.0425,-117.2925,"17:00",N,"Restaurant",60,N,{}),
"EncinitUS Day — Small Business Saturday":(80.34,33.0445,-117.2930,"11:00","14:00","Event",20,N,{}),
"Surfing Madonna Mosaic":(80.35,33.0452,-117.2918,N,N,"Art",10,"Surfing Madonna",{"tags":["Your pick","Photo spot"]}),
"Guilty Cheesecakes":(80.36,33.0440,-117.2925,"10:00","20:00","Dessert",20,N,{"pick":"enctreat","warn":"Split hours: 10 AM–1 PM and 4–8 PM (closed 1–4)."}),
"La Paloma Theatre":(80.37,33.0425,-117.2925,N,N,"Theater",10,"La Paloma Theatre",{"tags":["Your pick","Façade photo · films 12:45, 3:30, 6, 8"]}),
"Gelati & Peccati":(80.38,33.0410,-117.2915,"11:00","23:59","Dessert",20,N,{"pick":"enctreat"}),
"Lotus Café & Juice Bar":(80.39,33.0395,-117.2905,"09:00","20:00","Restaurant",40,N,{"tags":["Your pick","Veg/vegan menu"]}),
"JoJo’s Creamery":(80.40,33.0377,-117.2897,"12:00","22:00","Dessert",20,N,{"pick":"enctreat"}),
"The Lumberyard Shopping Center":(80.41,33.0372,-117.2893,N,N,"Shopping",25,N,{"tags":["Your pick"]}),
"Broad Street Dough Co.":(80.42,33.0373,-117.2894,"08:00","18:00","Dessert",20,N,{"pick":"enctreat"}),
"Self-Realization Fellowship Books & Gifts":(80.44,33.0352,-117.2915,"10:00","17:00","Shopping",15,N,{}),
# SRF Meditation Gardens -> merged into existing id "srf"
"Swami’s Beach overlook":(80.47,33.0345,-117.2925,N,N,"Viewpoint",15,"Swami's",{"tags":["Your pick","Surfer viewpoint"]}),
"San Elijo Lagoon Nature Center and trails":None,  # superseded by your newer Cardiff approval (same place)
# ---------- CARDIFF ----------
"Glen Park":(81.00,33.0230,-117.2770,N,N,"Park",15,N,{}),
"Cardiff Seaside Market":(81.02,33.0225,-117.2810,"07:00","21:00","Market",20,N,{"tags":["Your pick","Picnic food"]}),
"Cardiff Small Business Saturday and Holiday Passport":(81.03,33.0217,-117.2805,"10:00","17:00","Event",20,N,{}),
"Cardiff Town Center":(81.04,33.0215,-117.2800,N,N,"Shopping",15,N,{}),
"VG Donut & Bakery":(81.05,33.0210,-117.2800,N,N,"Bakery",15,N,{}),
"Pipes Cafe":(81.06,33.0205,-117.2810,N,N,"Café",30,N,{}),
"Bump Coffee":(81.07,33.0214,-117.2804,N,N,"Café",15,N,{}),
"Scoopy Scoopy":(81.08,33.0218,-117.2803,N,N,"Dessert",15,N,{}),
"SAMBAZON Açaí Bowls":(81.09,33.0220,-117.2801,N,N,"Dessert",15,N,{}),
"Rose Hill Purveyors":(81.091,33.0216,-117.2806,N,N,"Shopping",10,N,{}),
"Historic Hotel Cardiff Building / Patagonia Store":(81.092,33.0213,-117.2808,N,N,"History",10,N,{}),
"Cardiff Surf Co.":(81.093,33.0216,-117.2807,N,N,"Shopping",10,N,{}),
"Cardiff Kook sculpture":(81.10,33.0175,-117.2805,N,N,"Art",10,"Cardiff Kook",{"tags":["Your pick","Photo spot"]}),
"Ki's Restaurant":(81.12,33.0140,-117.2800,"08:00","20:30","Restaurant",45,N,{"tags":["Your pick","Ocean view · veg entrées"]}),
"The Waverly":(81.13,33.0130,-117.2795,N,N,"Restaurant",50,N,{}),
"Cardiff State Beach & Cardiff Reef":(81.14,33.0080,-117.2780,"07:00","16:43","Beach",30,"Cardiff State Beach",{"tags":["Your pick","Tide-dependent"]}),
"San Elijo Lagoon Nature Center":(81.20,33.0145,-117.2665,"09:00","17:00","Nature",30,"San Elijo Lagoon",{"tags":["Your pick","Observation deck"]}),
"Cardiff Certified Farmers Market":(81.21,33.0180,-117.2560,"10:00","14:00","Market",25,N,{}),
"Annie's Canyon Trail":(81.30,33.0005,-117.2600,N,"16:43","Hike",60,"Annie's Canyon",{"tags":["Your pick (Cardiff + Solana)","Slot canyon","Not when wet"],"daylight":True}),
# ---------- SOLANA BEACH ----------
"Gemma Parks Interpretive Trail":(82.00,33.0010,-117.2650,N,"16:43","Walk",20,N,{}),
"Tide Beach Park":(82.02,33.0000,-117.2770,N,N,"Beach",20,N,{}),
"Neiki":(82.04,32.9950,-117.2725,"10:00","18:00","Shopping",15,N,{}),
"Claire's on Cedros":(82.06,32.9960,-117.2715,"07:00","15:00","Brunch",45,N,{}),
# Grange Garden -> already in plan as id "grange"
"Madeleine Café & Bakery":(82.08,32.9940,-117.2705,"08:00","16:00","Bakery",20,N,{}),
"Cedros Avenue Design District":(82.10,32.9935,-117.2700,N,N,"Shopping",40,N,{"tags":["Your pick","Design galleries"]}),
"Cedros Avenue Mingle & Jingle 2026":(82.11,32.9934,-117.2701,"14:00","17:00","Event",30,N,{}),
"COMMON PROJECT Ceramics":(82.12,32.9935,-117.2702,N,N,"Workshop",60,N,{}),
"Cedros Art Galleries — Aaron Chang & Madison Gallery":(82.13,32.9930,-117.2703,N,N,"Gallery",20,N,{}),
"Once Upon a Frame — Christmas Ornament Workshop":(82.14,32.9930,-117.2700,N,N,"Workshop",120,N,{}),
"Belly Up Tavern":(82.15,32.9925,-117.2705,"20:00",N,"Music",120,N,{}),
"David Alan Collection":(82.16,32.9918,-117.2703,"09:30","17:00","Shopping",20,N,{}),
"SoLo":(82.17,32.9910,-117.2700,"10:00","18:00","Shopping",15,N,{}),
"Solana Beach Coastal Rail Trail":(82.18,32.9930,-117.2690,N,N,"Walk",20,N,{}),
"The Naked Cafe":(82.20,32.9915,-117.2720,"07:30","14:30","Café",40,N,{}),
"Fletcher Cove Beach Park":(82.21,32.9915,-117.2725,N,N,"Beach",25,"Fletcher Cove",{"tags":["Your pick","Sunset views"]}),
"Seascape Surf / Cherry Hill Beach":(82.23,32.9870,-117.2715,N,N,"Beach",20,N,{}),
"Choice Juicery":(82.24,32.9880,-117.2690,"08:00","18:00","Café",15,N,{}),
"Harbaugh Seaside Trails":(82.25,32.9870,-117.2700,N,N,"Walk",15,N,{}),
"Del Mar Shores Beach & Viewpoint":(82.26,32.9790,-117.2705,N,N,"Viewpoint",15,N,{}),
"La Colonia Park & Tree of Life Mosaic":(82.30,32.9960,-117.2615,N,N,"Art",15,N,{}),
"Solana Beach Heritage Museum / Stevens House":(82.31,32.9958,-117.2618,N,N,"History",20,N,{"warn":"Appointment needed; not a regular open day."}),
"North Coast Repertory Theatre — The Cottage":(82.32,32.9925,-117.2575,"14:00",N,"Theater",120,N,{"warn":"Shows at 2 PM and 8 PM; tickets needed."}),
"San Dieguito County Park — Activity Hill & Suspension Bridges":(82.33,32.9890,-117.2400,"09:30","16:43","Park",40,N,{}),
# ---------- DEL MAR ----------
"Dust Devil Nature Trail":(83.00,32.9800,-117.2290,N,"16:43","Hike",40,N,{"tags":["Your pick","Birds"],"daylight":True}),
"San Dieguito Lagoon Boardwalk & Coast to Crest Trail":(83.02,32.9740,-117.2500,N,"16:43","Walk",30,N,{"tags":["Your pick","Wetland boardwalk"],"daylight":True}),
"River Path Del Mar":(83.03,32.9715,-117.2565,N,"16:43","Walk",20,N,{}),
"Flower Child — Flower Hill":(83.05,32.9820,-117.2515,"11:00","21:00","Restaurant",40,N,{"tags":["Your pick","Veg-forward"]}),
"Nectarine Grove — Flower Hill":(83.06,32.9821,-117.2517,N,N,"Bakery",15,N,{"tags":["Your pick"]}),
"Bacio di Latte — Flower Hill":(83.07,32.9819,-117.2513,N,N,"Dessert",15,N,{}),
"Free Flight Exotic Bird Sanctuary":(83.10,32.9745,-117.2640,"10:00","16:00","Activity",40,N,{"tags":["Your pick","Reservation needed"],"warn":"⚠️ Reservation required. Confirm Nov 28 before going."}),
"Del Mar Racetrack & Fairgrounds":(83.11,32.9775,-117.2610,N,N,"Landmark",20,"Del Mar Racetrack",{}),
"Del Mar North Beach / Dog Beach":(83.12,32.9720,-117.2690,N,N,"Beach",20,N,{}),
"Brigantine Del Mar":(83.13,32.9785,-117.2670,N,N,"Restaurant",50,N,{}),
"Powerhouse Park":(83.20,32.9590,-117.2665,N,N,"Park",20,"Powerhouse Park",{"tags":["Your pick","Ocean lawn"]}),
"Seagrove Park":(83.21,32.9585,-117.2670,N,N,"Viewpoint",15,"Seagrove Park",{"tags":["Your pick","Sunset views"],"sunset":True}),
"Del Mar City Beach":(83.22,32.9575,-117.2675,N,N,"Beach",20,N,{"tags":["Your pick"]}),
"Jake's Del Mar":(83.23,32.9600,-117.2685,N,N,"Restaurant",60,N,{}),
"Poseidon on the Beach":(83.24,32.9605,-117.2688,N,N,"Restaurant",60,N,{}),
"Stratford Court Cafe":(83.30,32.9600,-117.2660,"07:00","14:30","Brunch",40,N,{"tags":["Your pick","Garden cottage brunch"]}),
"Del Mar Library":(83.31,32.9600,-117.2650,"10:00","17:00","Architecture",15,N,{}),
"Historic Del Mar Village & Walking Tour":(83.32,32.9580,-117.2650,N,N,"Walk",30,N,{"tags":["Your pick","Free parking: Civic Center garage"]}),
"Del Mar Public Art & Sculpture Walk":(83.33,32.9580,-117.2655,N,N,"Art",20,N,{}),
"Del Mar Small Business Saturday by the Sea":(83.34,32.9582,-117.2650,N,N,"Event",20,N,{}),
"Better Buzz Coffee — Del Mar":(83.35,32.9555,-117.2645,N,N,"Café",15,N,{}),
"Little Joy Coffee Bar":(83.36,32.9560,-117.2645,N,N,"Café",15,N,{}),
"Lyric Coffee at L’Auberge":(83.37,32.9575,-117.2660,N,N,"Café",15,N,{}),
"Lilli al Mare":(83.38,32.9570,-117.2648,N,N,"Café",20,N,{}),
"Del Mar Plaza":(83.40,32.9583,-117.2652,N,N,"Shopping",30,"Del Mar Plaza",{"tags":["Your pick","Ocean-view terraces"]}),
"Desserts by Clément":(83.41,32.9584,-117.2653,N,N,"Dessert",15,N,{"pick":"dmtreat"}),
"An's Hatmakers Gelato":(83.41,32.9583,-117.2654,N,N,"Dessert",15,N,{"pick":"dmtreat"}),
"The Cottage Del Mar":(83.42,32.9583,-117.2651,N,N,"Brunch",40,N,{}),
"Shimbashi Izakaya Del Mar":(83.43,32.9582,-117.2652,N,N,"Restaurant",50,N,{}),
"Il Fornaio Del Mar":(83.50,32.9584,-117.2655,"11:30","21:30","Restaurant",60,N,{"pick":"dmdinner"}),
"Pacifica Del Mar":(83.50,32.9582,-117.2656,N,N,"Restaurant",60,N,{"pick":"dmdinner","warn":"Announced closing in Dec 2026; confirm it's still open."}),
"Salt + Lime":(83.50,32.9573,-117.2648,N,N,"Restaurant",50,N,{"pick":"dmdinner"}),
"Tamarindo Del Mar":(83.50,32.9586,-117.2650,N,N,"Restaurant",50,N,{"pick":"dmdinner"}),
"En Fuego Cantina & Grill":(83.50,32.9597,-117.2651,N,N,"Restaurant",50,N,{"pick":"dmdinner"}),
"Coya Peruvian Secret":(83.50,32.9565,-117.2645,N,N,"Restaurant",50,N,{"pick":"dmdinner"}),
"Queenstown Del Mar":(83.52,32.9585,-117.2655,N,N,"Restaurant",60,N,{}),
"Honor Bar Del Mar":(83.53,32.9590,-117.2650,N,N,"Restaurant",50,N,{}),
"Sbicca Del Mar":(83.54,32.9590,-117.2660,N,N,"Restaurant",60,N,{}),
"Adelaide at L’Auberge Del Mar":(83.55,32.9575,-117.2661,N,N,"Restaurant",60,N,{}),
"Coral Del Mar":(83.56,32.9580,-117.2650,N,N,"Restaurant",50,N,{}),
"Beeside Balcony Del Mar":(83.57,32.9578,-117.2649,"10:00","21:00","Restaurant",45,N,{}),
"Del Mar Certified Farmers Market":(83.60,32.9520,-117.2640,"12:00","16:00","Market",25,N,{}),
"Scripps Bluff Preserve":(83.61,32.9500,-117.2620,N,N,"Viewpoint",15,N,{}),
"Crest Canyon Open Space Park":(83.62,32.9530,-117.2540,N,N,"Hike",40,N,{}),
"Fairmont Grand Del Mar Winter Wonderland":(83.90,32.9390,-117.2005,N,N,"Event",45,N,{}),
# Torrey Pines State Beach -> merged into existing id "torreybeach"
}
WATCH={"La La Land Cafe":(83.39,32.9578,-117.2650,"Café","Opening not confirmed for Nov 28"),
       "Addison":(83.91,32.9385,-117.2000,"Restaurant","Expensive, reservation-only; discussed but not added to your list"),
       "Coastal Christmas at Del Mar Fairgrounds":(83.115,32.9770,-117.2615,"Event","Starts later in December, not Nov 28")}
MERGE={"Self-Realization Fellowship Meditation Gardens":("srf",80.46),"Grange Garden":("grange",82.07),"Torrey Pines State Beach":("torreybeach",84.0)}
ST={"approved":"going","unchecked":"maybe","excluded":"rejected","unavailable":"unavailable"}
def norm(city,p):
    g=lambda *ks:next((p[k] for k in ks if p.get(k)),"")
    return dict(area=f"{city} · {g('cluster','geographic_group')}",desc=" ".join(x for x in [g('description'),g('why'),g('booking') if 'No special' not in g('booking') else ''] if x),
        park=g('parking'),food=g('vegetarian','vegetarian_options') or "—",warn=g('safety'),hours=g('hours','saturday_nov_28_access'),cost=g('cost') or "See source",
        img=g('photo_url','photo_thumbnail_url'),src=g('source','source_url'),q=g('address','address_or_area') or (p['name']+' '+city+' CA'))
out=[];merged={};missing=[]
for city,arr,pre in [("Encinitas",ENC,"en"),("Cardiff",CAR,"cf"),("Solana Beach",SOL,"so"),("Del Mar",DM['places'],"dm")]:
    for i,p in enumerate(arr):
        nm=p['name'];st=ST[p['status']]
        if city=="Solana Beach" and nm=="Annie's Canyon Trail": merged["Annie's (Solana copy)"]="same as Cardiff entry";continue
        if nm in MERGE:
            pid,sq=MERGE[nm];merged[nm]=dict(id=pid,seq=sq,status=st,**{k:v for k,v in norm(city,p).items() if k in('hours','park','src','img')});continue
        if nm not in O: missing.append(nm);continue
        if O[nm] is None: merged[nm]="superseded by Cardiff approval";continue
        seq,lat,lng,op,cl,cat,dur,com,extra=O[nm]
        n=norm(city,p)
        o={"id":f"{pre}{i:02d}","day":1,"seq":seq,"status":st,"name":nm,"cat":cat,"dur":dur,"lat":lat,"lng":lng,**{k:v for k,v in n.items() if v},"wc":"Nearby cafés / park restrooms","tags":["Your pick"] if st=="going" else []}
        if com:o["commons"]=com
        if op:o["open"]=op
        if cl:o["close"]=cl
        if st=="rejected":o["reason"]="Previously excluded by your group"
        o.update(extra)
        if extra.get("tags") and st!="going":o["tags"]=[t for t in extra["tags"] if not t.startswith("Your pick")]
        out.append(o)
for k,(seq,lat,lng,cat,why) in WATCH.items():
    out.append({"id":"dmw"+str(len(out)),"day":1,"seq":seq,"status":"unavailable","name":k,"area":"Del Mar · watch list","cat":cat,"dur":30,"lat":lat,"lng":lng,"q":k+" Del Mar CA","desc":why,"reason":why,"tags":[]})
assert not missing,missing
open('src/coast.js','w').write("const COAST="+json.dumps(out,ensure_ascii=False)+";\nconst COAST_MERGE="+json.dumps({v['id']:v for v in merged.values() if isinstance(v,dict)},ensure_ascii=False)+";\n")
from collections import Counter
print(len(out),Counter(o['status'] for o in out));print(json.dumps(merged,ensure_ascii=False)[:600])
