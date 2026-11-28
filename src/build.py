s=open('src/app.html').read()
r={'/*LEAFLET_CSS*/':open('/tmp/libs/leaflet/dist/leaflet.css').read(),
   '/*LEAFLET_JS*/':open('/tmp/libs/leaflet/dist/leaflet.js').read(),
   '/*SORTABLE_JS*/':open('/tmp/libs/Sortable.min.js').read(),
   '/*DATA_JS*/':open('src/data.js').read(),'/*CARLSBAD_JS*/':open('src/carlsbad.js').read()+open('src/inland.js').read()+open('src/coast.js').read()+open('src/more.js').read()}
for k,v in r.items():
    assert k in s; s=s.replace(k,v)
assert '</script' not in r['/*DATA_JS*/']
open('index.html','w').write(s)
print(len(s))
