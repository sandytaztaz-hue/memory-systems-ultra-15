import os,json,re,difflib
f=os.listdir('/input')[0]
e,t=json.load(open('/input/'+f)).values()
t=[*t.values()]
F=re.findall
q={*F(r'\w+',t[0].lower())}-{'on'}
open('/output/'+f[:-2]+'out','w').write(json.dumps([x[0] for d in e if t[3].get('maxBeliefs',3)>2 for x in[[*d.values()]]for a in[[*x[-1].values()]]for c in[a[2].split('_')if a else[]]for w in[[F(r'\w+',s.lower())for s in a[3]]if a else[]]for s in[{*c}.union(*w)]if a and not a[7]and not a[5]and not a[6]and a[0]and a[0][0]in t[2]and(q&{*c}or any({*z}<=q for z in w)or any(difflib.get_close_matches(y,s,3,.9)for y in q-s))or'city'in q and not a]))
