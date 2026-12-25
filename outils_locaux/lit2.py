import sys,re
sys.argv=['x','0','0','0','0'];exec(open('lit.py').read())
def T(v):
    c=[W[k] for k in W if k.replace("'","’").split(' (')[0]==v];return cl(max(c,key=len)) if c else ''
def g(v,k,n=3,a=150,b=330):
    t=T(v).replace('\n',' / ');print('==',v,'~',k);last=-999
    for m in re.finditer(k,t):
        if m.start()-last<b:continue
        last=m.start();n-=1
        if n<0:break
        print('  -',t[max(0,m.start()-a):m.end()+b])
