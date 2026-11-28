import json
P=json.load(open('/tmp/cb/carlsbad.json'))['places']
# overlay: id -> (seq, lat, lng, dur, open, close, pick, commons, q)
V=(33.1605,-117.3500)
O={
"cb029":(70.0,33.1655,-117.3530,15,None,"22:00",None,"Magee House Carlsbad","Magee House Park, 258 Beech Ave, Carlsbad"),
"cb036":(70.2,33.1582,-117.3470,15,None,None,None,"Coastal Rail Trail Carlsbad","Carlsbad Coastal Rail Trail Oak Ave"),
"cb047":(70.5,33.1600,-117.3522,40,None,None,None,None,None),
"cb061":(70.6,33.1603,-117.3507,8,None,None,None,"Twin Inns Carlsbad",None),
"cb039":(70.7,33.1620,-117.3505,120,"14:00",None,None,None,"New Village Arts, 2787 State St, Carlsbad"),
"cb012":(71.0,33.1612,-117.3505,10,"09:00","14:00",None,None,"Always Hungry Grocery & Goods, 325 Carlsbad Village Dr, Carlsbad"),
"cb043":(71.1,33.1610,-117.3500,60,"10:00","11:00",None,None,None),
"cb025":(71.2,33.1608,-117.3512,10,None,None,None,None,"Village Faire, 300 Carlsbad Village Dr, Carlsbad"),
"cb031":(71.3,33.1608,-117.3513,15,None,None,None,None,"The Boarding Home, 300 Carlsbad Village Dr, Carlsbad"),
"cb034":(71.4,33.1607,-117.3511,10,"10:00","20:00",None,None,None),
"cb014":(71.6,33.1625,-117.3495,25,None,None,"brunch",None,None),
"cb032":(71.6,33.1595,-117.3510,25,"07:30","15:30","brunch",None,None),
"cb054":(71.6,33.1600,-117.3490,25,None,None,"brunch",None,None),
"cb013":(71.8,33.1628,-117.3515,15,"10:00","16:00",None,None,"2690 State St, Carlsbad"),
"cb002":(72.0,33.1605,-117.3500,10,None,None,None,"Carlsbad Village California",None),
"cb006":(72.1,33.1602,-117.3497,15,None,None,None,None,None),
"cb022":(72.3,33.1604,-117.3493,10,None,None,None,None,None),
"cb027":(72.4,33.1603,-117.3491,10,None,None,None,None,None),
"cb062":(72.42,33.1603,-117.3491,10,None,None,None,None,None),
"cb042":(72.45,33.1601,-117.3494,10,None,None,None,None,None),
"cb015":(72.6,33.1597,-117.3492,15,None,None,"coffee",None,None),
"cb016":(72.6,33.1599,-117.3496,15,None,None,"coffee",None,None),
"cb033":(72.6,33.1617,-117.3483,15,None,None,"coffee",None,"2805 Roosevelt St, Carlsbad"),
"cb037":(72.6,33.1598,-117.3489,15,"08:00","21:00","coffee",None,"CBar, 2917 State St, Carlsbad"),
"cb041":(72.6,33.1590,-117.3480,15,None,None,"coffee",None,None),
"cb021":(72.8,33.1616,-117.3482,10,None,None,None,None,"Village Rock Shop, 2815 Roosevelt St, Carlsbad"),
"cb005":(73.0,33.1580,-117.3460,20,"10:00","18:00",None,None,"Barrio Glassworks, 3060 Roosevelt St, Carlsbad"),
"cb060":(73.1,33.1565,-117.3452,25,None,None,None,None,None),
"cb023":(73.2,33.1601,-117.3475,10,None,None,None,None,"Spin Records, 370 Grand Ave, Carlsbad"),
"cb024":(73.3,33.1606,-117.3455,10,None,"19:30",None,None,"The Drydown, 565 Grand Ave, Carlsbad"),
"cb026":(73.4,33.1608,-117.3445,10,None,None,None,None,"Carlsbad Village Books, 640 Grand Ave, Carlsbad"),
"cb046":(73.45,33.1603,-117.3480,10,None,None,None,None,None),
"cb008":(73.6,33.1598,-117.3508,20,None,None,"dessert",None,None),
"cb009":(73.6,33.1602,-117.3498,20,None,None,"dessert",None,None),
"cb010":(73.6,33.1610,-117.3495,20,None,None,"dessert",None,None),
"cb030":(73.6,33.1588,-117.3482,20,None,None,"dessert",None,"Froglanders, 2992 State St, Carlsbad"),
"cb007":(73.6,33.1602,-117.3498,20,None,None,"dessert",None,None),
"cb063":(73.6,33.1600,-117.3495,20,None,None,"dessert",None,None),
"cb059":(73.8,33.1600,-117.3500,60,None,None,None,None,None),
"cb055":(74.0,33.1520,-117.3420,40,None,None,None,None,None),
"cb051":(74.2,33.1410,-117.3380,90,None,None,None,None,None),
"cb035":(74.5,33.1380,-117.3300,10,None,None,None,None,"Carlsbad Strawberry Company Cannon Rd"),
"cb003":(75.0,33.1276,-117.3171,50,"10:00","17:00",None,"Museum of Making Music","Museum of Making Music, 5790 Armada Dr, Carlsbad"),
"cb048":(75.2,33.1290,-117.3210,45,None,None,None,None,None),
"cb004":(75.5,33.1105,-117.2465,50,"09:00","17:00",None,"Leo Carrillo Ranch","Leo Carrillo Ranch Historic Park, 6200 Flying Leo Carrillo Ln, Carlsbad"),
"cb001":(76.0,33.1270,-117.3225,100,"10:00","20:00",None,"Carlsbad Premium Outlets","Carlsbad Premium Outlets, 5620 Paseo del Norte"),
"cb050":(76.5,33.1265,-117.2810,45,None,None,None,None,None),
"cb058":(76.6,33.1285,-117.2800,45,None,None,None,None,None),
"cb028":(77.0,33.1225,-117.3222,60,"11:00","21:00","dinner","Windmill Food Hall Carlsbad","Windmill Food Hall, 890 Palomar Airport Rd, Carlsbad"),
"cb017":(77.0,33.1607,-117.3496,75,"17:00",None,"dinner",None,None),
"cb018":(77.0,33.1625,-117.3510,90,"17:00",None,"dinner",None,"Jeune et Jolie Carlsbad"),
"cb019":(77.0,33.1590,-117.3515,75,None,None,"dinner",None,None),
"cb020":(77.0,33.1597,-117.3485,75,None,None,"dinner",None,None),
"cb044":(77.0,33.1595,-117.3493,75,None,None,"dinner",None,None),
"cb045":(77.0,33.1605,-117.3505,75,None,None,"dinner",None,None),
"cb056":(77.0,33.1610,-117.3490,75,None,None,"dinner",None,None),
"cb040":(77.0,33.1200,-117.3300,75,None,None,"dinner",None,"Chandler's Oceanfront Dining Cape Rey Carlsbad"),
"cb011":(77.2,33.1225,-117.3221,10,"11:00","21:00",None,None,"Twist Real Fruit Ice Cream Windmill Food Hall Carlsbad"),
"cb038":(78.0,33.0920,-117.2830,60,None,None,None,None,None),
"cb049":(78.1,33.0950,-117.2700,30,None,None,None,None,None),
"cb057":(78.2,33.1100,-117.2550,30,None,None,None,None,None),
# rejected/unavailable
"cb064":(75.1,33.1275,-117.3180,30,None,None,None,None,None),"cb065":(72.05,*V,30,None,None,None,None,None),"cb066":(72.5,*V,60,None,None,None,None,None),"cb067":(72.55,*V,90,None,None,None,None,None),
"cb068":(72.65,*V,15,None,None,None,None,None),"cb069":(71.05,33.1612,-117.3505,20,None,None,None,None,None),"cb070":(71.85,33.1628,-117.3515,20,None,None,None,None,None),
"cb071":(75.8,33.1265,-117.3110,360,None,None,None,"Legoland California",None),"cb072":(75.9,33.1268,-117.3115,90,None,None,None,None,None),"cb073":(78.3,33.0800,-117.2650,60,None,None,None,None,None),
"cb074":(70.1,33.1590,-117.3530,30,None,None,None,"Carlsbad State Beach",None),"cb075":(78.4,33.0930,-117.3010,40,None,None,None,"Batiquitos Lagoon",None),"cb076":(74.3,33.1430,-117.3300,40,None,None,None,"Agua Hedionda Lagoon",None),
"cb077":(74.4,33.1420,-117.3320,90,None,None,None,None,None),"cb052":(74.6,33.1240,-117.3170,40,None,None,None,None,None),"cb053":(74.7,33.1240,-117.3170,60,None,None,None,"Flower Fields Carlsbad",None),
}
ST={"Approved":"going","Unchecked":"maybe","Rejected":"rejected","Unavailable/seasonal":"unavailable"}
GENERIC="Use marked public paths; stay with group; reassess conditions on arrival."
out=[]
for p in P:
    seq,lat,lng,dur,op,cl,pick,com,q=O[p["id"]]
    st=ST[p["status"]]
    area={"Carlsbad Village walking area":"Carlsbad · Village","Palomar / Outlets / Windmill":"Carlsbad · Outlets / Palomar","Coast / Beech / Trail":"Carlsbad · Coast","Inland / Aviara":"Carlsbad · Inland"}[p["cluster"]]
    desc=p["detail"]+(" "+p["tip"] if p.get("tip") else "")
    food=p["food"] if not p["food"].startswith("Not a meal stop") else "—"
    park=p["access"] if not p["access"].startswith("Use official entrance") else "Check signs. Village public lots are free with a 3-hour limit (per your notes)."
    if area=="Carlsbad · Village" and park in("Village","Village shopping area","Village vicinity","Village walking cluster","Village / nearby side street","Village public parking","Village shopping cluster"):
        park="Park once in a free Village lot (Roosevelt North or South, the State St lots, or the COASTER station), then walk."
    o={"id":p["id"],"day":1,"seq":seq,"status":st,"name":p["name"],"area":area,"cat":p["category"],"dur":dur,"lat":lat,"lng":lng,
       "q":q or (p["name"]+" Carlsbad CA"),"cost":p["cost"],"hours":p["hours"],"desc":desc,"park":park,"wc":"Village cafés / shops" if "Village" in area else "On site","food":food,
       "tags":["Your pick"] if st=="going" else []}
    if p.get("safety") and p["safety"]!=GENERIC: o["warn"]=p["safety"]
    if op:o["open"]=op
    if cl:o["close"]=cl
    if pick:o["pick"]=pick
    if com:o["commons"]=com
    if st=="rejected":o["reason"]="Previously declined by your group"
    if st=="unavailable":o["reason"]=p.get("tip") or "Not available"
    if p.get("source"):o["src"]=p["source"]
    out.append(o)
# my corrections
fix={"cb003":{"hours":"Sat 10–5 (confirmed)","cost":"$15 adults · $10 students (bring your SDSU ID)","park":"Free museum parking"},
     "cb004":{"hours":"Daily 9–5 · guided tours Sat 11 AM & 1 PM","desc":"A 27-acre historic ranch with adobe buildings, windmills, a reflecting pool and resident peacocks. Wear proper shoes, because the ground is uneven."},
     "cb001":{"hours":"Regular Sat 10–8 (holiday weekend may run later)","tags":["Your pick","Must-do"]},
     "cb012":{"tags":["Your pick","Today only","Ends 2 PM"]},"cb013":{"tags":["Your pick","Today only","Ends 4 PM"]},
     "cb035":{"tags":["Your pick","Unverified"]}}
for o in out:
    if o["id"] in fix:o.update(fix[o["id"]])
open('src/carlsbad.js','w').write("const CARLSBAD="+json.dumps(out,ensure_ascii=False,indent=0)+";\n")
print(len(out),sum(o['status']=='going' for o in out))
