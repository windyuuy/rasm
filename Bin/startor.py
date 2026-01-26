import os
import sys
argv=sys.argv
#print(sys.argv)
import rasmpath

import basesign
import urasm

if(len(argv)==2):
	print('rasm: input nothing')
	exit()
fullname=argv[2]
#print(argv[1])
options=argv[2:len(argv)]
if(fullname[0]!='.'):
	fullname=argv[1]+'/'+fullname
	fullname=fullname.replace('\\','/')
	fullname=fullname.replace('//','/')
	options.remove(argv[2])

def getPara(line):
	lines=line.split('<')
	line=lines[1].rstrip('>')
	lines=line.split(',')
	return lines
	
try:
	options.index('.comp')
	try:
		options.index('.createvar')
	except:
		options.append('.createvar')
		
	try:
		options.index('.noasm')
	except:
		options.append('.noasm')
		pass
except:
	pass
	
try:
	options.index('.createasm')
	options.remove('.createasm')
	basesign.toCreateAsm=True
except:
	pass
try:
	options.index('.noasm')
	options.remove('.noasm')
	basesign.toCreateAsm=False
except:
	pass
	
try:
	options.index('.createvar')
	options.remove('.createvar')
	#urasm.cleanVarFiles()
	basesign.toCreateVar=True
except:
	pass
try:
	options.index('.novar')
	options.remove('.novar')
	basesign.toCreateVar=False
except:
	pass
	
try:
	options.index('.cleanvar')
	options.remove('.cleanvar')
	#try:
	urasm.cleanVarFiles()
	#except:
	#	print('something unexpected while cleaning var files ')
except:
	pass
	
try:
	options.index('.cleanvarhis')
	options.remove('.cleanvarhis')
	#try:
	urasm.cleanVarhis()
	#except:
	#	print('something unexpected while cleaning var files ')
except:
	pass

if(len(options)>0):
	print('these functions is not supported now')
	print(options)
if(os.path.basename(fullname)[0]!='.'):
	urasm.prescan(fullname)

