# ---------- carte du sport 2027
import datetime as _D
exec(open(R+'src/courses_data.py',encoding='utf-8').read())
_MO='janvier février mars avril mai juin juillet août septembre octobre novembre décembre'.split(); _JO='lundi mardi mercredi jeudi vendredi samedi dimanche'.split(); _JC='lun. mar. mer. jeu. ven. sam. dim.'.split()
SPO={'trail':'Trail','course':'Course à pied','velo':'Vélo','triathlon':'Triathlon, natation','auto':'Auto, moto','cheval':'Courses de chevaux','mer':'Voile, tennis, pétanque'}
_ou={p[1]:p for p in PAGES}; _j=lambda d:('1er' if d.day==1 else str(d.day)); MAJC='23 décembre 2026'
def _long(a,b=None):
    if not b: return f'{_JO[a.weekday()]} {_j(a)} {_MO[a.month-1]} 2027'
    if (b-a).days==1 and a.month==b.month: return f'les {_j(a)} et {_j(b)} {_MO[b.month-1]} 2027'
    return f'du {_j(a)}{"" if a.month==b.month else " "+_MO[a.month-1]} au {_j(b)} {_MO[b.month-1]} 2027'
_dis=lambda t:t.replace(' km','\u00a0km').replace('1 000','1\u00a0000')
def _mk():
    COU=[]
    for n,s,t,c,l,a,b,k,dp,u,mu,no in OFF:
        a=_D.date.fromisoformat(a); b=_D.date.fromisoformat(b) if b else None
        COU.append(dict(n=n,s=s,t=t,c=c,l=l,d=a,f=b,k=k,dp=dp,u=u,mu=mu,no=no,ok=1,gr=f'{a.day}-{b.day}' if b and b.month==a.month else _j(a),pt=_JC[a.weekday()] if not b else _MO[a.month-1] if (b-a).days>5 else f'{_JC[a.weekday()][:-1]}-{_JC[b.weekday()]}',q=_long(a,b)))
    for n,s,t,c,l,a,k,dp,i in EST:
        a6=_D.date.fromisoformat(a); a=a6+_D.timedelta(364); p='Début' if a.day<11 else 'Mi' if a.day<21 else 'Fin'
        COU.append(dict(n=n,s=s,t=t,c=c,l=l,d=a,f=None,k=k,dp=dp,u=RR+f'{i}/' if i else '',mu='Résultats de 2026',ok=0,gr='Milieu' if p=='Mi' else p,pt=_MO[a.month-1],q=(p+('-' if p=='Mi' else ' ')).lower()+_MO[a.month-1],no=f'La date de 2027 n’est pas encore annoncée. En 2026, c’était le {_JO[a6.weekday()]} {_j(a6)} {_MO[a6.month-1]}.'))
    for n,s,t,c,l,a,p,k,dp,u in PER:
        a=_D.date.fromisoformat(a); w=re.split('[ -]',p); COU.append(dict(n=n,s=s,t=t,c=c,l=l,d=a,f=None,k=k,dp=dp,u=u,mu='Voir la course',ok=0,gr=('Milieu' if w[0]=='Mi' else w[0]) if len(w)>1 else '',pt=w[-1],q=p.lower(),no='La date de 2027 reste à confirmer par l’organisateur.'))
    for n,s,t,c,l,a,p,u,mu,no in PE2:
        a=_D.date.fromisoformat(a); w=p.split(' '); COU.append(dict(n=n,s=s,t=t,c=c,l=l,d=a,f=None,k='',dp='',u=u,mu=mu,ok=0,gr=w[0] if len(w)>1 else '',pt=w[-1],q=p.lower(),no=no))
    for x in COU:
        if x['s']=='natation': x['s']='triathlon'; x['t']=x['t'] or 'Natation'
        x['ty']=x['t'] if x['t'] and not (x['k'] and len(x['k'])<26) and len(x['t'])<26 else '' # le sport ou le type, écrit sous le nom quand il n'y a pas de distance
    return COU
COU=_mk()
COU.sort(key=lambda x:(x['d'],-x['ok'],x['n'])); assert all(x['c'] in _ou or not x['c'] for x in COU),[x['c'] for x in COU if x['c'] not in _ou]
NC,NO=len(COU),sum(x['ok'] for x in COU)
def _li(i,x):
    pl=_ou.get(x['c']); pr=lambda y:f'<p>{y}</p>' if y else ''
    di=' '.join(y for y in ((_dis(x['k'])[0].upper()+_dis(x['k'])[1:]+'.') if x['k'] and len(x['k'])>25 else '',f'Jusqu’à {x["dp"].replace(" ",chr(160))}\u00a0m de dénivelé.' if x['dp'] else '') if y)
    ds=(f'<b>{x["gr"]}</b><i>{x["pt"]}</i>' if x['gr'] else f'<b>{x["pt"].capitalize()}</b>')
    return f'''<li id="co{i}" data-s="{x['s']}" data-m="{x['d'].month}" data-c="{x['c']}"><details><summary><span class="dj{'' if x['ok'] else ' p'}">{ds}</span><span class="cn"><b>{x['n']}</b><span>{x['l']}{', '+_dis((x['k'] if x['k'].startswith('X') else x['k'][0].lower()+x['k'][1:])) if x['k'] and len(x['k'])<26 else ', '+(x['ty'] if x['ty'].isupper() else x['ty'][0].lower()+x['ty'][1:]) if x['ty'] else ''}</span></span><span class="sp {x['s']}">{SPO[x['s']]}</span></summary><div class="cdt"><p class="qd2">{x['q'].capitalize()}{', '+x['t'][0].lower()+x['t'][1:] if x['t'] and not x['ty'] and not x['t'].isupper() else ''}</p>{pr(di)}{pr(x['no'])}<p class="lk2">{f'<a href="{x["u"]}">{x["mu"]}</a>' if x['u'] else ''}{f'<a href="/meteo/{x["c"]}/">Météo à {pl[0]}</a>' if pl else ''}</p></div></details></li>'''
def _liste():
    o='';m=0
    for i,x in enumerate(COU):
        if x['d'].month!=m:
            if m: o+='</ul></section>'
            m=x['d'].month; o+=f'<section data-m="{m}"><h2>{_MO[m-1].capitalize()}</h2><ul>'
        o+=_li(i,x)
    return o+'</ul></section>'
_px=lambda la,lo:(round((lo-B_[1])/B_[0],2),round((la-A_[1])/A_[0],2))
_VERGIO={'Col de Vergio':(42.2905,8.8790),'L’Ospedale':(41.660,9.187),'Sagone':(42.113,8.696),'Nebbiu':(42.655,9.325)}
_co=lambda x:tuple(_VERGIO.get(x['l']) or _ou[x['c']][2:4])
CJ=[[x['n'],x['s'],x['d'].isoformat(),(x['f'] or x['d']).isoformat(),x['ok'],x['c'],x['l'] if x['l'] in _VERGIO or not x['c'] else _ou[x['c']][0],*((*_px(*_co(x)),*_co(x)) if x['c'] else (None,)*4),x['q'],SPO[x['s']]] for x in COU]
LDJ=json.dumps({'@context':'https://schema.org','@graph':[{'@type':'SportsEvent','name':x['n']+' 2027','startDate':x['d'].isoformat(),'endDate':(x['f'] or x['d']).isoformat(),'eventStatus':'https://schema.org/EventScheduled','sport':x['t'] or SPO[x['s']],'location':{'@type':'Place','name':_ou[x['c']][0] if x['c'] else 'Corse','address':{'@type':'PostalAddress',**({'addressLocality':_ou[x['c']][0]} if x['c'] else {}),'addressRegion':'Corse','addressCountry':'FR'}},**({'url':x['u']} if x['u'] else {})} for x in COU if x['ok']]},ensure_ascii=False,separators=(',',':'))
_mc=''.join(f'<button type="button" data-m="{i+1}" aria-pressed="false">{n.capitalize()}</button>' for i,n in enumerate(_MO))
COURSES=f'''<section class="pg crs" id="crs"><div class="w"><div class="ch0"><h1>Le sport en Corse en 2027</h1>
<p class="ac">{NC} compétitions, du trail au rallye, en passant par la voile, le tennis et les courses de chevaux. {NO} ont déjà leur date officielle, les autres sont placées à leur période habituelle.</p>
<p class="pro" id="pro"></p></div>
<div class="fil"><div class="ch2 sps" role="group" aria-label="Choisir un sport"><button type="button" data-s="" aria-pressed="true">Tous</button>{''.join(f'<button type="button" data-s="{k}" aria-pressed="false"><i class="{k}"></i>{'Chevaux' if k=='cheval' else SPO[k]}</button>' for k in ('trail','velo','cheval','course','triathlon','auto','mer'))}</div>
<div class="mos" id="mos" role="group" aria-label="Choisir un mois"><button type="button" data-m="0" aria-pressed="true">Toute l’année</button>{_mc}</div></div>
<div class="cz"><div class="mm" id="mc"><picture><source media="(min-width:960px)" srcset="@img/meteo-grand.webp"><img src="@img/meteo.webp" width="591" height="1307" alt="Carte en relief de la Corse"></picture><div id="pi"></div></div>
<p class="lgc" id="lgc"><span><svg viewBox="0 0 30 38" aria-hidden="true"><path d="M15 37C6 26 2 20 2 14a13 13 0 0 1 26 0c0 6-4 12-13 23Z" fill="#fff"/></svg>Date officielle</span><span><svg viewBox="0 0 30 38" aria-hidden="true"><path d="M15 35C7 25 3.500 19.500 3.500 14a11.500 11.500 0 0 1 23 0c0 5.500-3.500 11-11.500 21Z" fill="none" stroke="#fff" stroke-width="3"/></svg>Période habituelle</span></p><p class="sl" id="slx"></p></div>
<div class="cl"><p class="nb2" id="nb" aria-live="polite"></p><button type="button" class="lk" id="tt" hidden>Revoir tous les lieux</button>
{_liste()}
<p class="s">Dates relevées le {MAJC} auprès des organisateurs, des fédérations, de Sportimers, de Rallye Infos et de l’Autorité nationale des jeux pour les courses de chevaux. Les périodes viennent des dates de 2026 et des calendriers Finishers, Miles Republic et Sas Départ. Quand les distances de 2027 ne sont pas publiées, ce sont celles de la dernière édition. Vérifie toujours auprès de l’organisateur avant de t’inscrire ou de te déplacer. Les matchs de championnat, comme le football ou le volley, ne sont pas sur cette carte.</p>
<p class="s">Il manque une compétition ou une date a changé, écris à <a href="https://www.instagram.com/capiscu.corsica/">Capiscu sur Instagram</a>.</p></div></div></section>'''
_pr=[x for x in COU if x['ok']]
BLOC_COU=f'''<section id="courses"><div class="w"><h2>Les prochaines compétitions</h2><ul class="cp3" id="cp3">{''.join(f'<li data-d="{(x["f"] or x["d"]).isoformat()}"{" hidden" if i>2 else ""}><a href="@crs#co{COU.index(x)}"><span class="dj"><b>{x["gr"]}</b><i>{_MO[x["d"].month-1]}</i></span><span class="cn"><b>{x["n"]}</b><span>{x["l"]}</span></span></a></li>' for i,x in enumerate(_pr))}</ul>
<p><a class="go" href="@crs">Voir la carte des {NC} compétitions</a></p><p style="margin-top:18px"><a class="go" href="@fet">Voir aussi les fêtes catholiques de 2027</a></p></div></section>
'''
CSS_COU='''
/* ---- courses 2027 */
.trail{--c:#FF6B5A}.course{--c:#FFD447}.velo{--c:#6FE3BE}.triathlon{--c:#fff}.mer{--c:#4FA8FF}.auto{--c:#FF52CB}.cheval{--c:#AC5CFF}
.crs .ac{font-size:clamp(19px,4.8vw,23px);line-height:1.4;color:var(--b);margin-top:14px}.crs .pro{text-wrap:balance;margin-top:14px;font-weight:700;font-size:19px;line-height:1.35}
.fil{margin:26px 0 0}.sps{gap:8px}.sps button{display:inline-flex;align-items:center;gap:9px;padding:0 15px}@media(max-width:759px){.sps{gap:7px}.sps button{padding:0 12px;gap:7px;font-size:15px;min-height:44px}}.sps i{width:13px;height:13px;border-radius:4px;background:var(--c)}.sps button[aria-pressed=true] i{box-shadow:0 0 0 1.5px var(--p)}
.mos{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;margin:14px -20px 0;padding:0 20px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 20px,#000 calc(100% - 44px),transparent);mask-image:linear-gradient(90deg,transparent 0,#000 20px,#000 calc(100% - 44px),transparent)}.mos::-webkit-scrollbar{display:none}
.mos button{flex:none;min-height:46px;border:0;background:none;color:var(--e);font-size:17px;font-weight:700;padding:0 10px;cursor:pointer;border-bottom:3px solid transparent}.mos button[aria-pressed=true]{color:#fff;border-color:var(--k)}.mos button:disabled{opacity:.35}
.cz{margin-top:10px}.crs .mm{margin:44px auto 6px}#pi button{position:absolute;width:44px;height:48px;margin:-46px 0 0 -22px;border:0;background:none;padding:0;cursor:pointer;display:grid;justify-items:center;align-items:end;filter:drop-shadow(0 2px 4px rgba(2,24,27,.6));transition:transform .18s}
#pi svg{width:29px;height:37px;overflow:visible}#pi text{font:800 14px Figtree,sans-serif;text-anchor:middle;fill:var(--p)}#pi .v{transform:scale(1.28);z-index:5}#pi .o{opacity:.4}
#mc img{filter:brightness(.74)}#pi span{position:absolute;white-space:nowrap;font-size:15px;font-weight:800;line-height:1.12;letter-spacing:-.01em;text-shadow:0 0 2px #04252a,0 1px 4px #04252a,0 0 8px #04252a,0 0 14px #04252a;pointer-events:none;text-align:left}#pi span.g{text-align:right}#pi span em{display:block;font-style:normal;font-weight:600;font-size:14px;color:#fff}
.lgc{display:flex;justify-content:center;gap:22px;font-size:15px;font-weight:600;color:var(--b)}.lgc span{display:inline-flex;align-items:center;gap:8px}.lgc svg{width:15px;height:19px}
.crs .sl{text-align:center;font-size:15px;line-height:1.45;color:var(--b);padding-top:14px}.sl:empty{display:none}.sl b{color:#fff}
.cl{margin-top:34px;scroll-margin-top:20px}.nb2{font-size:26px;font-weight:800;letter-spacing:-.03em;line-height:1.15}.cl .lk{padding-left:0}
.cl section{padding:0;background:none}.cl section h2{font-size:32px;margin:38px 0 10px}.un .cl section h2{display:none}.cl ul{list-style:none;margin:0;padding:0}.un .cl ul{margin-top:18px}
.cl li{border-top:1px solid rgba(163,211,218,.28);scroll-margin-top:90px}.cl li:last-child{border-bottom:1px solid rgba(163,211,218,.28)}
.cl summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:74px minmax(0,1fr) auto;gap:14px;align-items:center;padding:14px 0;min-height:76px}.cl summary::-webkit-details-marker{display:none}
.dj b{display:block;font-size:30px;font-weight:800;letter-spacing:-.045em;line-height:1;white-space:nowrap}.dj i{display:block;font-style:normal;font-size:15px;font-weight:600;color:var(--e);margin-top:4px;line-height:1.1}.dj.p b{font-size:20px;letter-spacing:-.03em}
.cn b{display:block;font-size:19px;letter-spacing:-.02em;line-height:1.2;text-wrap:balance}.cn>span{display:block;font-size:16px;color:var(--b);line-height:1.3;margin-top:3px}
.cl .sp{display:inline-flex;align-items:center;font-size:0;gap:0}.cl .sp::before{content:"";width:14px;height:14px;border-radius:4px;background:var(--c)}
.cdt{padding:0 0 20px 88px}.cdt p{font-size:17px;line-height:1.45;color:var(--b);margin:0 0 6px}.cdt .qd2{color:#fff;font-weight:700}.cdt .me{color:#fff;display:flex;align-items:center;gap:10px;margin:8px 0}.cdt .me svg{width:38px;height:38px;flex:none}.lk2{display:flex;flex-wrap:wrap;gap:4px 20px;padding-top:4px}.lk2 a,.lk2 button{font:600 17px/1 Figtree,sans-serif;color:#fff;background:none;border:0;padding:11px 0;cursor:pointer;text-decoration:underline var(--k) 2px;text-underline-offset:5px}
.cl [hidden]{display:none}.cl .s{margin-top:22px}.cl .s+.s{margin-top:10px}
#courses{background:#fff;color:var(--p)}#courses h2{color:var(--p)}.cp3{list-style:none;margin:22px 0 28px;padding:0}.cp3 li{border-top:1px solid rgba(10,52,57,.16)}.cp3 li[hidden]{display:none}.cp3 a{display:grid;grid-template-columns:86px 1fr;gap:14px;align-items:center;padding:15px 0;color:inherit;text-decoration:none}.cp3 .dj i,.cp3 .cn>span{color:#3d6a70}
/* le menu glisse sur le côté quand tout ne tient pas */
@media(max-width:959px){header nav{overflow-x:auto;scrollbar-width:none;justify-content:flex-start;gap:22px;margin:0 -20px;padding:0 34px 0 20px;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 20px,#000 calc(100% - 46px),transparent);mask-image:linear-gradient(90deg,transparent 0,#000 20px,#000 calc(100% - 46px),transparent)}header nav::-webkit-scrollbar{display:none}header nav a{flex:none}}
header .logo{flex:none}header nav{min-width:0}
@media(min-width:700px) and (max-width:959px){header nav{-webkit-mask-image:none;mask-image:none;padding-right:20px}}
@media(min-width:960px){
.crs .w{display:grid;grid-template-columns:minmax(0,1fr) 560px;grid-template-rows:auto auto 1fr;gap:0 88px}.ch0{grid-area:1/1}.fil{grid-area:2/1;margin-top:32px}.cl{grid-area:3/1;margin-top:40px}.cz{grid-area:1/2/4/3;margin:0;position:sticky;top:20px;align-self:start}
.crs .mm{width:auto;margin:0 auto;height:min(calc(100vh - 110px),872px);aspect-ratio:350/545;margin:0 auto}.crs .ac{max-width:30em}.crs .pro{font-size:22px}
.mos{flex-wrap:wrap;overflow:visible;-webkit-mask-image:none;mask-image:none;margin:16px 0 0 -10px;padding:0}.mos button{min-height:42px}
#pi span{font-size:19px}#pi span em{font-size:17px}#pi svg{width:34px;height:43px}#pi button{width:50px;height:54px;margin:-52px 0 0 -25px}.nb2{font-size:32px}.cl section h2{font-size:38px;margin-top:48px}
.cl summary{grid-template-columns:104px minmax(0,1fr) auto;gap:20px;padding:18px 0}.dj b{font-size:38px}.dj.p b{font-size:25px}.dj i{font-size:16px}.cn b{font-size:23px}.cn>span{font-size:18px}.cl .sp{font-size:16px;gap:9px;font-weight:600;color:var(--b)}
.cdt{padding:0 0 26px 124px}.cdt p,.lk2 a,.lk2 button{font-size:18px}
.cp3{display:grid;grid-template-columns:repeat(3,1fr);gap:0 56px;margin:36px 0}.cp3 a{padding:24px 0;grid-template-columns:104px 1fr}.cp3 .cn b{font-size:22px}
}
@media(min-width:960px) and (max-width:1240px){.crs .w{grid-template-columns:minmax(0,1fr) 430px;gap:0 44px}.crs .mm{height:min(calc(100vh - 110px),668px)}.cp3{gap:0 30px}.cp3 a{grid-template-columns:80px 1fr}}
@media(hover:hover){.cl summary:hover .cn b,.cp3 a:hover .cn b{text-decoration:underline var(--k) 2px;text-underline-offset:5px}}
@media(prefers-reduced-motion:reduce){#pi button{transition:none}}
'''
