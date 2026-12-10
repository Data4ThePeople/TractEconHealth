import re, sys, os
D='/Users/ericpachman/PycharmProjects/TractEconHealth/analysis/spotlight/sourced/owsley_context'
def norm(s):
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"')
    s=re.sub(r'-\s*\n\s*','',s)          # join hyphenated line breaks
    s=re.sub(r'\s+',' ',s)
    return s
Q=[('ers_ao268d.txt','Quotas dropped substantially in 1999 as manufacturers lowered purchase intentions in response to declining cigarette consumption in the U.S. and lower export volume'),
('ers_ao268d.txt','designed to stabilize and enhance grower incomes'),
('fr2005.txt','The continued decline of quotas cast doubt on the continued viability of the quota and price support system'),
('fr2005.txt','domestic tobacco is higher-priced than imported tobacco'),
('uky_aec83.txt','do not offer a viable alternative to most small Kentucky farms'),
('agplan.txt','these alternatives were almost always in addition to tobacco'),
('agplan.txt','the loss of tobacco income is having a devastating effect on county income'),
('agplan.txt','Tobacco has been the mainstay of agriculture in the county'),
('agplan.txt','was one of the most tobacco dependent counties but now has no Tobacco on record being produced'),
('agplan.txt','has no large manufacturing plants'),
('mckinnish_pyramid.txt','drove up the price of coal and generated an enormous boom in the coal economy'),
('uky_govpay_history.txt','was funded by assessments on domestic tobacco companies selling cigarettes in the U.S. market'),
('aer2002_black.txt','as the value of labor-market participation increases, disability program participation falls'),
('pbs2018.txt','community engagement'),
('presidents_comm_brief1.txt','limited profitable alternatives to tobacco production'),
('kff_unwinding10.txt','keep people continuously enrolled through the end of the COVID-19 public health emergency'),
]
for f,q in Q:
    t=norm(open(os.path.join(D,f),encoding='utf-8',errors='replace').read())
    print('OK  ' if norm(q) in t else 'MISS', f, '|', q, '|', len(q.split()),'words')
for f,q in [('agplan.txt','County Council money is the first glimmer of hope tobacco farmers have seen in a long time'),('agplan.txt','The two largest employers in Owsley County are the Owsley County Board of Education and The Owsley County Nursing Home'),('aljazeera.txt','where he worked in the coal mines for 26 years')]:
    t=norm(open(os.path.join(D,f),encoding='utf-8',errors='replace').read()); print('OK  ' if norm(q) in t else 'MISS', f,'|',q,'|',len(q.split()))
for f,q in [('presidents_comm_brief1.txt','to receive compensation on their dwindling asset'),('ers_aib485.txt','parity prices and parity income insofar as practicable'),('agplan.txt',"accounts for the majority of the county's loss of farm income"),('aha2019.txt','took office last week'),('fr2005.txt','location restrictions'),('fr2005.txt','the continued decline of quotas cast doubt on the continued viability of the quota and price support system')]:
    t=norm(open(os.path.join(D,f),encoding='utf-8',errors='replace').read()); print('OK  ' if norm(q) in t else 'MISS', f,'|',q)
