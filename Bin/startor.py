import urasm
import os
import sys
import basesign
argv=sys.argv
fullname=argv[2]
if(fullname[0]!='.'):
	fullname=argv[1]+'/'+fullname
	fullname=fullname.replace('\\','/')
	fullname=fullname.replace('//','/')
options=argv[2:len(argv)]

def getPara(line):
	lines=line.split('<')
	line=lines[1].rstrip('>')
	lines=line.split(',')
	return lines
	
try:
	options.index('.createasm')
	basesign.toCreateAsm=True
except:
	pass
try:
	options.index('.noasm')
	basesign.toCreateAsm=False
except:
	pass
	
try:
	options.index('.createvar')
	basesign.toCreateVar=True
except:
	pass
try:
	options.index('.novar')
	basesign.toCreateVar=False
except:
	pass
	
try:
	options.index('.cleanvar')
	#try:
	urasm.cleanVarFiles()
	#except:
	#	print('something unexpected while cleaning var files ')
except:
	pass
	
try:
	options.index('.cleanvarhis')
	#try:
	urasm.cleanVarhis()
	#except:
	#	print('something unexpected while cleaning var files ')
except:
	pass

if(os.path.basename(fullname)[0]!='.'):
	urasm.prescan(fullname)

