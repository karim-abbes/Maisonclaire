import json, re, html, pathlib, subprocess, sys
D='https://maisonclaire-debarras.fr'
src=pathlib.Path('source/page-source.html').read_text()
faq=[]
for q,a in re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', src, re.S):
    clean=lambda t: html.unescape(re.sub(r'<[^>]+>','',t)).strip()
    faq.append((clean(q),clean(a)))
areas=["Seine-et-Marne","Yvelines","Essonne","Seine-Saint-Denis","Val-d'Oise","Paris","Hauts-de-Seine","Val-de-Marne"]
area=[{"@type":"AdministrativeArea","name":n} for n in areas]
g={"@context":"https://schema.org","@graph":[
 {"@type":"LocalBusiness","@id":D+"/#entreprise","name":"Maison Claire","description":"Débarras de maisons, d'appartements, de caves et de garages en Île-de-France. Prix ferme écrit après vidéo ou visite, objets revendables déduits, paiement après réception des photos du logement vidé.",
  "url":D+"/","telephone":"+33622453008","email":"contact@maisonclaire-debarras.fr","logo":D+"/logo.svg","image":D+"/img/og.jpg","priceRange":"250 € – 3 000 €","openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"08:00","closes":"20:00"}],
  "address":{"@type":"PostalAddress","addressRegion":"Île-de-France","addressCountry":"FR"},"areaServed":area},
 {"@type":"Service","@id":D+"/#service","name":"Débarras de logements","serviceType":"Débarras de maison et d'appartement","provider":{"@id":D+"/#entreprise"},"areaServed":area,
  "offers":{"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":"250","highPrice":"3000","offerCount":"5"}},
 {"@type":"WebPage","@id":D+"/#page","url":D+"/","name":re.search(r'<title>(.*?)</title>',src).group(1),"inLanguage":"fr-FR","about":{"@id":D+"/#service"},"isPartOf":{"@type":"WebSite","url":D+"/","name":"Maison Claire"}},
 {"@type":"FAQPage","@id":D+"/#faq","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]}
for q,a in faq: print(len(a.split()),'mots —',q)
src=src.replace('@@JSONLD@@', json.dumps(g,ensure_ascii=False,indent=1))
pathlib.Path('page-built.html').write_text(src)
