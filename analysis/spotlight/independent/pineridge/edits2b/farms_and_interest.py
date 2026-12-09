N=dict(farms=158,land=1188780,res=997657,sales=28234,crop=1078,live=27156,cl=66510,beef=24139)
O=dict(farms=113,land=475565,res=180561,sales=44825,crop=11673,live=33153,cl=102041,beef=24923)
print('farm share %.2f res land share %.2f sales share %.2f'%(100*158/271,100*997657/1178218,100*28234/73059))
for nm,g in (('Native',N),('Other',O)):
    print(nm,'cropland %.1f%% crop$/ac %.2f live$/ac %.2f beef/1000ac %.1f'%(100*g['cl']/g['land'],1000*g['crop']/g['land'],1000*g['live']/g['land'],1000*g['beef']/g['land']))
P=17.1e6
print('compound 1877-1980 (103 yrs) %.3e'%(P*1.05**103), 'simple interest only %.3e  principal+simple %.3e'%(P*0.05*103,P*(1+0.05*103)))
