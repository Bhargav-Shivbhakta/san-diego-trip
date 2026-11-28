import json,re
E_=json.load(open('/tmp/cb/esc.json'))['places'];S_=json.load(open('/tmp/cb/sm.json'))['places']
# name -> (seq, lat, lng, open, close, commons, extra)
OV={
"Queen Califia's Magical Circle":(68.00,33.0795,-117.0520,"09:00","14:00","Queen Califia's Magical Circle",{"tags":["Your pick","⚠️ Closes 2:00 PM","Weather-dependent"],"warn":"⚠️ CLOSES AT 2:00 PM (Saturday hours 9 AM–2 PM) and closes after rain. If you reach Escondido after 2, you can only see it over the fence."}),
"Iris Sankey Arboretum at Kit Carson Park":(68.01,33.0798,-117.0525,None,None,None,{}),
"Kit Carson Park disc golf course":(68.02,33.0780,-117.0540,None,None,None,{}),
"Kit Carson Park skatepark / outdoor sports center":(68.03,33.0770,-117.0550,None,None,None,{}),
"San Pasqual Battlefield State Historic Park":(67.95,33.0900,-116.9930,None,None,"San Pasqual Battlefield State Historic Park",{}),
"San Diego Archaeological Center":(67.94,33.0880,-116.9830,"10:00","16:00",None,{}),
"Orfila Vineyards scenic grounds":(67.96,33.0700,-117.0310,None,None,None,{}),
"German-Style Christmas Market — Highland Valley Vineyards":(67.93,33.0560,-116.9800,"11:00","16:00",None,{}),
"San Diego Zoo Safari Park":(67.92,33.0970,-116.9960,None,None,"San Diego Zoo Safari Park",{}),
"North County Mall":(68.04,33.0710,-117.0650,None,None,None,{}),
"Sikes Adobe Historic Farmstead":(68.05,33.0600,-117.0730,None,None,"Sikes Adobe",{}),
"Sikes Adobe regular tour — Sunday only":(68.051,33.0600,-117.0730,None,None,None,{}),
"Felicita County Park":(68.10,33.0960,-117.0960,"09:30","16:43","Felicita County Park",{"tags":["Your pick","Oak grove"]}),
"Peterson's Donut Corner":(68.12,33.1110,-117.0830,None,None,None,{}),
"Escondido Creek Trail — 2026 art & improvements":(68.13,33.1230,-117.0870,None,None,None,{}),
"Grape Day Park":(68.14,33.1250,-117.0805,None,None,"Grape Day Park",{}),
"Children’s Museum of Discovery":(68.141,33.1252,-117.0800,"10:00",None,None,{}),
"Downtown Escondido / Grand Avenue":(68.142,33.1215,-117.0815,None,None,"Grand Avenue Escondido",{}),
"California Center for the Arts Escondido":(68.143,33.1255,-117.0835,None,None,"California Center for the Arts, Escondido",{}),
"EcoVivarium reptile sanctuary":(68.145,33.1180,-117.0860,None,None,None,{}),
"Chocolate Bash":(68.15,33.1205,-117.0890,None,None,None,{}),
"Matcha Cafe Maiko":(68.16,33.1220,-117.1000,"11:00","21:00",None,{}),
"Stone Brewing World Bistro & Gardens (former)":(68.165,33.1160,-117.1200,None,None,None,{}),
"Vintana Wine + Dine":(68.17,33.1300,-117.1120,None,None,None,{}),
"Alta Vista Botanical Gardens":(68.58,33.2020,-117.2320,None,None,None,{}),
"Daley Ranch":(68.18,33.1580,-117.0570,None,None,"Daley Ranch",{}),
"Deer Park Monastery":(68.19,33.1640,-117.0300,None,None,None,{}),
# San Marcos
"TERI Common Grounds + Campus of Life":(68.30,33.1840,-117.1580,None,None,None,{}),
"The Bornemann Theatre Concert":(68.31,33.1842,-117.1582,"19:00","21:00",None,{}),
"Golden Door Spa":(68.32,33.1950,-117.1500,None,None,None,{}),
"Blissful Goat Yoga — Star’s Farm":(68.33,33.1700,-117.1600,"11:00","12:15",None,{}),
"San Marcos Heritage Park":(68.40,33.1555,-117.1580,None,None,None,{"tags":["Your pick","History"]}),
"The Old Spaghetti Factory":(68.41,33.1420,-117.1560,None,None,None,{}),
"Mama Kat's Restaurant":(68.42,33.1380,-117.1720,None,"14:00",None,{}),
"Palomar College Edwin & Frances Hunter Arboretum":(68.43,33.1490,-117.1840,None,None,None,{}),
"Palomar College Planetarium":(68.431,33.1492,-117.1842,None,None,None,{}),
"Fire and Mud Studios Pottery Workshop":(68.44,33.1430,-117.1660,None,None,None,{}),
"I Heart Resin Art Workshop":(68.441,33.1430,-117.1660,None,None,None,{}),
"North City District":(68.50,33.1290,-117.1600,None,None,None,{}),
"North City Public Art Trail":(68.501,33.1292,-117.1602,None,None,None,{}),
"North City LIVE Plaza Music":(68.502,33.1291,-117.1601,None,None,None,{}),
"Christophe Rull Patisserie":(68.503,33.1289,-117.1598,"08:00","16:00",None,{}),
"Wynston's Ice Cream Co.":(68.504,33.1288,-117.1597,"12:00","23:00",None,{}),
"Maya's Cookies":(68.505,33.1290,-117.1596,None,None,None,{}),
"Necessity Coffee":(68.506,33.1291,-117.1599,None,"14:00",None,{}),
"Buona Forchetta San Marcos":(68.507,33.1287,-117.1603,None,None,None,{}),
"Draft Republic North City":(68.508,33.1286,-117.1605,"11:30","23:00",None,{}),
"Mesa Rim North City":(68.509,33.1285,-117.1606,"08:00","21:00",None,{}),
"Wild Woods Golf & Game Lounge":(68.52,33.1330,-117.1740,None,None,None,{}),
"Tea Amo":(68.53,33.1360,-117.1880,None,None,None,{}),
"Invasion Laser Tag":(68.531,33.1362,-117.1885,"12:00","23:00",None,{}),
"Lucky Strike San Marcos":(68.532,33.1358,-117.1878,None,None,None,{}),
"Sky Zone San Marcos":(68.533,33.1355,-117.1890,"09:00","22:00",None,{}),
"Old California Restaurant Row":(68.54,33.1370,-117.1900,None,None,None,{}),
"Jack's Pond Park":(68.55,33.1200,-117.1840,None,None,None,{}),
"Lake San Marcos / Discovery Lake outings":(68.56,33.1180,-117.2080,None,None,None,{}),
"Elfin Forest Recreational Reserve":(68.57,33.0860,-117.1460,None,None,"Elfin Forest Recreational Reserve",{}),
"San Elijo Hills Town Center":(68.85,33.1010,-117.2000,None,None,None,{"tags":["Your pick","Architecture"]}),
"Double Peak Park":(68.90,33.1110,-117.1930,None,"16:50","Double Peak Park",{"tags":["Your pick","Sunset view"],"sunset":True}),
}
ST={"approved":"going","unchecked":"maybe","excluded":"rejected","unavailable":"unavailable"}
def dur(s):
    n=[int(x) for x in re.findall(r'\d+',s or '')]
    if 'hr' in (s or '') and n: return int(sum(n)/len(n)*60)
    return int(sum(n[:2])/len(n[:2])) if n and sum(n)>0 else 30
EMOCAT={"Iconic / famous":"Art garden","Nature / scenic":"Nature","Scenic & historic":"Scenic","Famous / history":"History","Social-worthy food":"Dessert","Social-worthy food & cafés":"Café","Activities & entertainment":"Activity","Activities / nature":"Activity","Beautiful / scenic":"Scenic","Beautiful / dining":"Restaurant","Beautiful & unique":"Architecture","Beautiful / restricted":"Garden","Events / holiday":"Event","Seasonal / event":"Event","Famous / internet recommended":"Neighbourhood","New significant discovery":"Walk","Family / museum":"Museum","Unique / animals":"Activity","Previously excluded district":"Neighbourhood","Previously excluded":"Scenic","Previously excluded nearby":"Garden","Closed / unavailable":"Restaurant","Not Saturday":"History"}
out=[]
for city,arr,pre in [("Escondido",E_,"es"),("San Marcos",S_,"sm")]:
    for i,p in enumerate(arr):
        seq,lat,lng,op,cl,com,extra=OV[p["name"]]
        st=ST[p["status"]]
        o={"id":f"{pre}{i:02d}","day":1,"seq":seq,"status":st,"name":p["name"],"area":f"{city} · {p['cluster']}","cat":EMOCAT.get(p["category"],"Scenic"),
           "dur":dur(p.get("duration")),"lat":lat,"lng":lng,"q":p.get("address") or (p["name"]+f" {city} CA"),
           "cost":p["cost"],"hours":p["hours"],"desc":p["description"]+" "+p["why"],"park":p["parking"],"wc":"On site / nearby","food":p["vegetarian"] if p["vegetarian"]!="N/A" else "—",
           "warn":p["safety"],"tags":["Your pick"] if st=="going" else []}
        if st in("going","maybe") and o["dur"]==0:o["dur"]=20
        if p.get("photo"):o["img"]=p["photo"]
        if com:o["commons"]=com
        if op:o["open"]=op
        if cl:o["close"]=cl
        if p.get("source"):o["src"]=p["source"]
        if st=="rejected":o["reason"]="Previously excluded by your group"
        if st=="unavailable":o["reason"]=p["why"]
        o.update(extra)
        out.append(o)

for pre,base in (("es",78.0),("sm",79.0)):
    grp=sorted([o for o in out if o["id"].startswith(pre)],key=lambda o:-o["lng"])
    for k,o in enumerate(grp): o["seq"]=round(base+k*0.02,3)
open('src/inland.js','w').write("const INLAND="+json.dumps(out,ensure_ascii=False)+";\n")
print(len(out),sum(o['status']=='going' for o in out))
