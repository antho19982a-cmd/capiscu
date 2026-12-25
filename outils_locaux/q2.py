exec(open('lit2.py').read())
for v in('Ucciani','Conca','Coggia','Appietto','Viggianello','Campana','Pino'):
    t=T(v);print('=====',v,len(t));print('H:',sec(t,'Histoire').replace('\n',' / ')[:2000]);print('P:',sec(t,'Lieux|Culture|Patrimoine').replace('\n',' / ')[:1100]);print('PERS:',sec(t,'Personn').replace('\n',' / ')[:400])
g('Zicavo','1739',3,100,900);g('Vezzani','1943|mine|18[0-9]{2}, ',4,100,420);g('Campitello','Le Miracle',1,10,1100);g('Olmi-Cappella','Anciens établissements',1,10,900)
