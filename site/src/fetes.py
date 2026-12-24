# ---------- fêtes catholiques 2027 : même principe que la carte du sport (données dans fetes_data.py)
exec(open(R+'src/fetes_data.py',encoding='utf-8').read())
FTY={'ssa':'Semaine sainte','pel':'Pèlerinages','vie':'Fêtes de la Vierge','pat':'Saints patrons','eme':'Fêtes de la mer','cal':'Dans toute la Corse'}
_FO={'Col de Bavella':(41.7957,9.2247),'Erbalunga':(42.7737,9.4745),'Lavasina':(42.7560,9.4640),'Pietranera':(42.7290,9.4600)}
def _mkf():
    o=[]
    for n,s,c,l,a,b,ok,p,no,u,mu in FET:
        a=_D.date.fromisoformat(a); b=_D.date.fromisoformat(b) if b else None; w=p.split(' ') if ' ' in p else p.split('-') if '-' in p else [p]
        if ok: gr=f'{_j(a)}-{b.day}' if b else _j(a); pt=f'{_JC[a.weekday()][:-1]}-{_JC[b.weekday()]}' if b else _JC[a.weekday()]
        else: gr=('Milieu' if w[0]=='Mi' else w[0]) if len(w)>1 else ''; pt=w[-1].lower()
        o.append(dict(n=n,s=s,c=c,l=l,d=a,f=b,ok=ok,gr=gr,pt=pt,q=_long(a,b) if ok else p.lower(),no=no,u=u,mu=mu))
    return o
_GR=['ssa','pel','vie','eme','pat','cal']; FT_=_mkf()
FT_.sort(key=lambda x:(x['d'],x['s']=='vie' and x['n']=='Nativité de la Vierge',_GR.index(x['s']),x['n'])); assert all(x['c'] in _ou or not x['c'] for x in FT_),[x['c'] for x in FT_ if x['c'] and x['c'] not in _ou]
NF,NFC=len(FT_),len({x['c'] for x in FT_ if x['c']})
def _lif(i,x):
    pl=_ou.get(x['c']); ds=f'<b>{x["gr"]}</b><i>{x["pt"]}</i>' if x['gr'] else f'<b>{x["pt"].capitalize()}</b>'
    return f'''<li id="co{i}" data-s="{x['s']}" data-m="{x['d'].month}" data-c="{x['c']}"><details><summary><span class="dj{'' if x['ok'] else ' p'}">{ds}</span><span class="cn"><b>{x['n']}</b><span>{x['l']}</span></span><span class="sp {x['s']}">{FTY[x['s']] if x['c'] else 'Grande fête'}</span></summary><div class="cdt"><p class="qd2">{x['q'][0].upper()+x['q'][1:]}{'' if x['ok'] else ', à confirmer'}</p><p>{x['no']}</p><p class="lk2"><a href="{x['u']}">{x['mu']}</a>{f'<a href="/meteo/{x["c"]}/">Météo à {pl[0]}</a>' if pl else ''}</p></div></details></li>'''
def _listef():
    o='';m=0
    for i,x in enumerate(FT_):
        if x['d'].month!=m:
            if m: o+='</ul></section>'
            m=x['d'].month; o+=f'<section data-m="{m}"><h2>{_MO[m-1].capitalize()}</h2><ul>'
        o+=_lif(i,x)
    return o+'</ul></section>'
FJ=[[x['n'],x['s'],x['d'].isoformat(),(x['f'] or x['d']).isoformat(),x['ok'],x['c'],x['l'],*((*_px(*(_FO.get(x['l']) or _ou[x['c']][2:4])),*(_FO.get(x['l']) or _ou[x['c']][2:4])) if x['c'] else (None,)*4),x['q'],FTY[x['s']]] for x in FT_]
LDF=json.dumps({'@context':'https://schema.org','@graph':[{'@type':'Event','name':x['n']+' 2027'+(', '+x['l'] if x['c'] else ''),'startDate':x['d'].isoformat(),'endDate':(x['f'] or x['d']).isoformat(),'eventStatus':'https://schema.org/EventScheduled','description':x['no'],'location':{'@type':'Place','name':x['l'],'address':{'@type':'PostalAddress','addressLocality':_ou[x['c']][0],'addressRegion':'Corse','addressCountry':'FR'}}} for x in FT_ if x['ok'] and x['c']]},ensure_ascii=False,separators=(',',':'))
_mcf=''.join(f'<button type="button" data-m="{i+1}" aria-pressed="false">{n.capitalize()}</button>' for i,n in enumerate(_MO))
FETES=f'''<section class="pg crs fet" id="crs"><div class="w"><div class="ch0"><h1>Les fêtes catholiques en Corse en 2027</h1>
<p class="ac">{NF} rendez-vous dans {NFC} communes, des processions de la Semaine sainte aux pèlerinages de septembre. Touche une fête pour savoir comment elle se passe.</p>
<p class="pro" id="pro"></p></div>
<div class="fil"><div class="ch2 sps" role="group" aria-label="Choisir un type de fête"><button type="button" data-s="" aria-pressed="true">Toutes</button>{''.join(f'<button type="button" data-s="{k}" aria-pressed="false"><i class="{k}"></i>{FTY[k]}</button>' for k in _GR)}</div>
<div class="mos" id="mos" role="group" aria-label="Choisir un mois"><button type="button" data-m="0" aria-pressed="true">Toute l’année</button>{_mcf}</div></div>
<div class="cz"><div class="mm" id="mc"><picture><source media="(min-width:960px)" srcset="@img/meteo-grand.webp"><img src="@img/meteo.webp" width="591" height="1307" alt="Carte en relief de la Corse"></picture><div id="pi"></div></div>
<p class="lgc" id="lgc"><span><svg viewBox="0 0 30 38" aria-hidden="true"><path d="M15 37C6 26 2 20 2 14a13 13 0 0 1 26 0c0 6-4 12-13 23Z" fill="#fff"/></svg>Jour connu</span><span><svg viewBox="0 0 30 38" aria-hidden="true"><path d="M15 35C7 25 3.500 19.500 3.500 14a11.500 11.500 0 0 1 23 0c0 5.500-3.500 11-11.500 21Z" fill="none" stroke="#fff" stroke-width="3"/></svg>Jour à confirmer</span></p><p class="sl" id="slx"></p></div>
<div class="cl"><p class="nb2" id="nb" aria-live="polite"></p><button type="button" class="lk" id="tt" hidden>Revoir tous les lieux</button>
{_listef()}
<p class="s">Dates relevées le 24 décembre 2026. Les fêtes à jour fixe gardent la même date chaque année, et celles de la Semaine sainte suivent Pâques, le 28 mars en 2027. Les programmes de 2027 ne sont pas encore publiés, donc les horaires cités sont ceux des années passées. Une messe ou une procession peut être déplacée au week-end. Vérifie auprès de la paroisse, de la confrérie ou de la mairie avant de te déplacer.</p>
<p class="s">Les fêtes des villages viennent surtout de l’inventaire des confréries de la Collectivité de Corse. Toutes les fêtes patronales n’y sont pas encore. S’il en manque une ou si une date a changé, écris à <a href="https://www.instagram.com/capiscu.corsica/">Capiscu sur Instagram</a>.</p>
<p><a class="go" href="@tra">Pourquoi la Corse reste si attachée à ces traditions</a></p></div></div></section>'''
CSS_FET='''
/* ---- fêtes 2027 */
.ssa{--c:#AC5CFF}.pel{--c:#6FE3BE}.vie{--c:#4FA8FF}.pat{--c:#FFD447}.eme{--c:#FF6B5A}.cal{--c:#fff}.fet .cl .go{margin-top:28px}
'''

def FJS():
    s=JS('courses')
    for a,b in (("CO_={trail:'#FF6B5A',course:'#FFD447',velo:'#6FE3BE',triathlon:'#FFFFFF',mer:'#4FA8FF',auto:'#FF52CB',cheval:'#AC5CFF'}","CO_={ssa:'#AC5CFF',pel:'#6FE3BE',vie:'#4FA8FF',pat:'#FFD447',eme:'#FF6B5A',cal:'#FFFFFF'}"),
      ("const pr=C.find(c=>c[4]&&c[3]>=au)","const pr=C.find(c=>c[4]&&c[5]&&c[3]>=au)"),("`Prochaine compétition, ${pr[0]}","`Prochaine fête, ${pr[0]}"),
      ("${p.g.length} compétition${p.g.length>1?'s':''}","${p.g.length} fête${p.g.length>1?'s':''}"),
      ("n’ont pas encore de lieu précis, elles sont dans la liste.","sont célébrées dans toute la Corse, elles sont dans la liste."),("`${X.length} compétitions","`${X.length} grandes fêtes"),
      ("S==='trail'||S==='triathlon'?'Aucun '+nom:'Aucune '+nom","S==='pel'?'Aucun '+nom:'Aucune '+nom"),
      ("Sport 2027//FR","Fetes 2027//FR"),("'UID:sport-'","'UID:fete-'"),("https://capiscu.fr/sport/","https://capiscu.fr/fetes-catholiques/"),("'competition.ics'","'fete.ics'")):
        assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
    a,b=s.index("const nom={"),s.index("$('nb').textContent")
    return s[:a]+"const nom={'':'fête',ssa:'procession ou célébration de la Semaine sainte',pel:'pèlerinage',vie:'fête de la Vierge',pat:'fête de saint patron',eme:'fête de la mer',cal:'grande fête'}[S],pl={'':'fêtes',ssa:'processions et célébrations de la Semaine sainte',pel:'pèlerinages',vie:'fêtes de la Vierge',pat:'fêtes de saints patrons',eme:'fêtes de la mer',cal:'grandes fêtes'}[S];\n"+s[b:]
