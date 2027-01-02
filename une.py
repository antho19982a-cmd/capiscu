import urllib.request
open('res/vigi.xml','wb').write(urllib.request.urlopen(urllib.request.Request('https://feeds.meteoalarm.org/feeds/meteoalarm-legacy-atom-france',headers={'User-Agent':'capiscu.fr'}),timeout=60).read())
