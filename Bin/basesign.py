basesign=['eax','ebx','ecx','edx','ax','bx','cx','dx','ah','bh','ch','dh','al','bl','cl','dl','esi','edi','esp','ebp','si','di','sp','bp','es','cs','ss','ds','fs','gs']

typetrans={'':'','char':'db','wc':'dw','int':'dd'}

opDict={'+=':'add','-=':'sub','*=':'mul','/=':'div','&=':'and','|=':'or','^=':'xor','!':'not','++':'inc','--':'dec'}
opList=['+','-','*','/','%','&','|','^','!']

jmptypeDict={'0':'je','not':'jne','>':'jb','<':'ja','false':'jne','zero':'je'}

import rasmpath
curpath=''
rootpath=rasmpath.rootpath
libpath=rootpath+'/Lib'
binpath=rootpath+'/Bin'

curindent=-1

toCreateVar=False
toCreateAsm=True
recordVarHistory=True
CachesPath=rootpath+'/Caches'
VarHistoryrecordPath=CachesPath+'/varHistory'

loadedmodule=[]
loadedvar=[]

divsign='_'
asmextname='.s'
