import os
m=lambda x:sorted(x)[len(x)//2]
I=os.getenv('MAKEFUN_INPUT_DIR','/input')
for f in os.listdir(I):
 t,v=eval(open(I+'/'+f).read()).values();a=[x for x in zip(t,v)if x[1]>.15];n=len(a);S=[m([y for _,y in a[i*n//15:(i+1)*n//15]]or[1])for i in range(15)]
 p=sorted(S)[3];e=S[-1];q=max(S)
 l='insufficient_data'if n<15 or a[-1][0]-a[0][0]<14 or S[-2]<p*1.16<e/1.2 else'no_change'if q/1.25<e<p*1.2 else'spike_recovery'if q>e*1.25 and e<p*1.35 else'sustained_rise'if e>S[11]*1.22 else'step_stable'
 z=[e,q][l[1]=='p'];h=min(p*1.18,z*.92);o=next((a[j][0]for j in range(n//6,n-2)if a[j][1]>h<a[j+2][1]),t[-1])if l[0]=='s'else'null'
 open(I.replace('input','output')+'/'+f[:-2]+'out','w').write('{"label":"%s","onset_time":%s}'%(l,o))
