"""Tower crane permits from the city's permit data (address, date, status and the description only: no contact columns)."""
import csv,io,json,re,urllib.parse,urllib.request
F='id,permit_,permit_status,permit_milestone,permit_type,issue_date,street_number,street_direction,street_name,work_description,latitude,longitude'
q={'$select':F,'$where':"issue_date > '2023-06-01' AND (upper(work_description) like '%TOWER CRANE%' OR upper(work_description) like '%LUFFING%')",'$limit':'20000','$order':'issue_date'}
u='https://data.cityofchicago.org/resource/ydr8-5enu.json?'+urllib.parse.urlencode(q)
R=json.load(urllib.request.urlopen(u,timeout=120)); O=[]
for r in R:
    d=re.sub(r'\S+@\S+|\(?\d{3}\)?[-. ]\d{3}[-. ]\d{4}','',r.get('work_description',''))
    O.append([r.get('issue_date','')[:10],r.get('permit_status',''),r.get('permit_milestone',''),' '.join(r.get(k,'') for k in('street_number','street_direction','street_name')),r.get('latitude'),r.get('longitude'),r.get('permit_type',''),d[:260]])
json.dump(O,open('/tmp/cranes.json','w'),indent=0); print(len(O))
for o in O: print(' | '.join(str(x) for x in o))
