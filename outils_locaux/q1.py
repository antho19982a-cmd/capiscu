exec(open('lit2.py').read())
for v in('Pruno','Tox','Pianottoli-Caldarello','Albitreccia'):
    t=T(v);print('=====',v);print('H:',sec(t,'Histoire').replace('\n',' / ')[:2300]);print('P:',sec(t,'Lieux|Culture|Patrimoine').replace('\n',' / ')[:1500])
g('Talasani','Ancien couvent',1,20,500);g('Olmeta-di-Tuda','Mine de cuivre',1,20,600);g('Piedicorte-di-Gaggio','17[0-9]{2}|18[0-9]{2} ?-',5);g('Valle-di-Rostino','Charles Quint',1,50,700);g('Valle-di-Rostino','mosaïque',2);g('Ville-di-Paraso','Romain|17[0-9]{2} -|Temps modernes',3);g('Santa-Maria-di-Lota','Partinesi|175|vigne|Amérique|Porto Rico',4);g('Pietroso','SRPJ|couvent|Vincensini',1)
g('Castellare-di-Casinca','17[2-9][0-9] ?-|1943',3);g('Sorbo-Ocagnano','Querciolo',2);g('Farinole','174[0-9]|vin|176[0-9] ?-',3);g('Olcani','Martinasche|barbaresque|amiante',3);g('Moltifao','tortue|Tizzarella|pont',3);g('Sorio','Bocca di Tenda|1930|pont',2)
