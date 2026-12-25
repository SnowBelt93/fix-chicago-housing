"""Cars or people on foot: which goes with an open shop? Reads /tmp/shops.pkl written by shops.py."""
import pickle,numpy as np,statistics as st
from scipy.stats import rankdata,fisher_exact
R=pickle.load(open('/tmp/shops.pkl','rb'))
def go(R,nmx):
    print('=====',nmx,len(R),'never',sum(not r['ever'] for r in R),'none now',sum(not r['now'] for r in R))
    pc=lambda k:(rankdata([r[k] for r in R])-1)/(len(R)-1)
    A={k:pc(k) for k in('cars','ppl','jobs','bus','l','near','homes')}
    rid=(rankdata([r['bus']+2*r['l'] for r in R])-1)/(len(R)-1)
    foot=(A['ppl']+A['jobs']+rid)/3
    foot=(rankdata(foot)-1)/(len(R)-1)
    nev=np.array([not r['ever'] for r in R]);now=np.array([not r['now'] for r in R])
    for n,v in(('cars',A['cars']),('foot',foot),('near',A['near'])):
        print(n,[(int(((v>=a)&(v<=b)).sum()),round(100*nev[(v>=a)&(v<=b)].mean()),round(100*now[(v>=a)&(v<=b)].mean())) for a,b in((0,.25),(.2501,.5),(.5001,.75),(.7501,1))])
    for c,cl in((A['cars']<.5,'fewer cars'),(A['cars']>=.5,'more cars')):
        for f,fl in((foot<.5,'few people'),(foot>=.5,'many people')):
            m=c&f;print('  ',cl,fl,int(m.sum()),'never %d%% (%d) none now %d%%'%(100*nev[m].mean(),nev[m].sum(),100*now[m].mean()))
    # logistic, standardized, newton
    yr=np.array([int(r['d'][:4]) for r in R])
    for y,l in((nev,'never'),(now,'none now')):
        X=np.column_stack([np.ones(len(R)),(A['cars']-.5)/.29,(foot-.5)/.29,(yr-yr.mean())/yr.std(),(A['homes']-.5)/.29]);b=np.zeros(5)
        for _ in range(30):
            p=1/(1+np.exp(-X@b));H=X.T@(X*(p*(1-p))[:,None]);b+=np.linalg.solve(H,X.T@(y-p))
        se=np.sqrt(np.diag(np.linalg.inv(H)));print('  ',l,{n:(round(float(np.exp(b[i])),2),'z',round(float(b[i]/se[i]),1)) for i,n in enumerate(('c','cars','foot','year','homes')) if i})
    a=foot<.5;t=[[nev[a].sum(),(~nev[a]).sum()],[nev[~a].sum(),(~nev[~a]).sum()]];print('  foot half p',fisher_exact(t)[1]);a=A['cars']<.5;t=[[nev[a].sum(),(~nev[a]).sum()],[nev[~a].sum(),(~nev[~a]).sum()]];print('  cars half p',fisher_exact(t)[1])
    return foot
go(R,'all');go([r for r in R if r['d']<'2022'],'permits to 2021')
go([r for r in R if r['ca'] not in('Loop','Near North Side','Near West Side','Near South Side')],'outside downtown')
go([r for r in R if r['cars']>0],'with a state count')
c=sorted(r['cars'] for r in R);print('cars zero',sum(x==0 for x in c),'quartiles',st.quantiles(c,n=4))
