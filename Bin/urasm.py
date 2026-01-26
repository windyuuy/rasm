	
def saveVarToASM(thevar,fullname):
	theDoc=None
	try:
		theDoc=thevar.getWholeDoc()
	except:
		pass
	if(theDoc!=None):
		fp=open(fullname,'w')
		fp.write(theDoc)
		fp.close()
	else:
		print('compile unsuccessful or file is empty');
	pass

def loadfileToVar(filename):
	import rasmvar
	linelist=rasmvar.getOrganized(filename)
	#testlinelist(linelist)
	
	import os
	dirname=os.path.dirname(filename)
	if(dirname!=''):
		os.chdir(dirname)
		import basesign
		basesign.curpath=dirname
	name_ext=os.path.basename(filename)
	filebasename=os.path.splitext(name_ext)[0]

	rootVar=rasmvar.functree()
	rootVar.name=filebasename
	rootVar.realname='__'+rootVar.name
	
	import basesign
	basesigns=basesign.basesign
	for sign in basesigns:
		rootVar.addvarT(sign,sign)
	
	rootVar.executeContent(linelist)
	return rootVar
	
def prescan(filename):
	import os
	cwd=os.getcwd()
	rootVar=loadfileToVar(filename)
	filename=filename.replace('.','.rn')
	saveVarToASM(rootVar,filename)
	os.system('nasm '+filename)
	
	os.chdir(cwd)
	
#processfixeddata
	
#def processlinebyline
	
#def copyinlinebody
	
if(__name__=="__main__"):
	prescan("F:/SOFTS/MyCreate/rasm/sdd.asm")
	