def readfile(filename):
	f=open(filename)
	content=f.read()
	f.close()
	return content
	pass;
		
class linestruct():
	line=''
	indent=0
	strlen=0
	
	def set(self,line):
		self.line=line
		self.strlen=len(line)
	
def testlinelist(linelist):
	listlen=len(linelist)
	for i in range(0,listlen-1):
		print(linelist[i].line,linelist[i].indent)

def organize(content):
	content=content.lstrip('\n');
	#content=content.lstrip('\r');
	#print(content)
	content=content.split('\n');
	content.append('\n')

	conLen=len(content);
	linelist=[]
	lastindent=-1
	theindent=-1
	indentsign='\t'
	indenttype=0
	
	for i in range(0,conLen):
		thisline=content[i].lstrip(indentsign)
		if(thisline==''):
			continue
		theindent=len(content[i])-len(thisline)
		theline=linestruct()
		theline.set(thisline)
		indentdiff= (theindent-lastindent)
		#print(theindent,lastindent,indentdiff)
		'''
		if(indentdiff>0):
			indenttype=1
		elif(indentdiff<0):
			indenttype=-1
		else:
			indenttype=0
		'''
		
		theline.indent=theindent
		linelist.append(theline)
		#print(theline.line,theline.indent)
		
		indentdiff=abs(indentdiff)
		j=1
		for j in range(j,indentdiff):
			theline=linestruct()
			linelist.append(theline)
		
		lastindent=theindent

	#testlinelist(linelist)
	return linelist
	
class xContent(list):

		
	xlistcount=-1
	xlistlen=0
	
	def thisline(self):
		return self[self.xlistcount]
		
	def nextLine(self):
		self.xlistcount=self.xlistcount+1
		if(self.xlistcount<self.xlistlen):
			theline=self[self.xlistcount]
			return theline
		else:
			print('xlistcount out of range ')
			self.xlistcount=self.xlistcount-1
			return self[self.xlistcount]
			
	def goback(self):
		self.xlistcount=self.xlistcount-1
		
	def isNotEnd(self):
		return (self.xlistcount<self.xlistlen-1)
	
class functree():
	
	def __init__(self):
		self.name=''
		self.realname=''
		self.realContent=[]
		self.realData=[]
		self.SubList=[]
		self.parent=None
		self.realValue=None
		self.initSetList=None
		self.selfinlinetime=0
		self.inlineexittime=0
		isCallable=False
		isFixed=True
		
	name=''
	realname=''
	realContent=[]
	realData=[]
	
	selfinlinetime=0
	inlineexittime=0
	
	parent=None
	SubList=[]
	indent=0
	isCallable=False
	isFixed=True
	
	realValue=None
	
	initSetList=None
	
	def checkoverSublist(self,varname):
		for i in range(0,len(self.SubList)):
			if(varname==self.SubList[i].name):
				return self.SubList[i]
		return None
				
	def checkoverDirectlist(self,varname):
		SubResult=self.checkoverSublist(varname)
		if(SubResult!=None):
			return SubResult
		tp=self.parent
		while(tp!=None):
			SubResult=tp.checkoverSublist(varname)
			if(SubResult!=None):
				return SubResult
			tp=tp.parent
		return None
		
	def findVarByName(self,varname):
		SubResult=self.checkoverDirectlist(varname)
		if(SubResult!=None):
			return SubResult
		else:
			SubResult=self.addvarT(varname)
			return SubResult
		return None
		
	def realValueByName(self,varname):
		SubResult=self.findVarByName(varname)
		return SubResult.realValue
		
				
	def executexContent(self,content):
		#print(content.thisline().line)
		while(content.isNotEnd()):
			if(self.executeline(content)==False):
				break;
		pass
		
	def executeContent(self,content):
		theContent=None
		if(type(content)==type([])):
			theContent=xContent(content)
			theContent.xlistlen=len(content)
		else:
			theContent=content
		self.executexContent(theContent)
		
	def checklinetype(self,theline):
		linetype=''
		thisline=theline.line.strip(' ');
		thisline=theline.line.rstrip('\t');
		#print(theline.line,theline.strlen)
		if(theline.indent>self.indent):
			print('something wrong , indent unexpected !');
		elif(theline.indent<self.indent):
			linetype=self.exitI
			#if > wrong
		elif(thisline.find('=')!=-1 and thisline.find('==')==-1):
			linetype=self.setI
		elif(thisline[theline.strlen-1]==':'):
			linetype=self.defI
		elif(thisline[0]=='<' and thisline[theline.strlen-1]=='>'):
			linetype=self.initI
		elif(thisline[0]=='#' and thisline[theline.strlen-1]=='>'):
			linetype=self.copyI
		elif(thisline[0]=='~' and thisline[theline.strlen-1]=='>'):
			linetype=self.jmpI
		elif(thisline.find('<')!=-1 and thisline[theline.strlen-1]=='>'):
			linetype=self.callI
		#elif is setting real data
		elif(theline=='\n'):
			linetype=self.noneI
		else:
			linetype=self.copyT
			
		return linetype
		
	i=0
	def executeline(self,content):
		theline=content.nextLine()
		#print(theline.line,self.i)
		#print(self.realContent)
		self.i=self.i+1
		linetype=self.checklinetype(theline)
		if(linetype==self.defI):
			linetype(content)
		elif(linetype==self.exitI):
			linetype(content)
			return False
			pass
		else:
			linetype(theline)
		return True
		pass
	
	def inlineExecute(self,theline):
		pass
		
	def setI(self,theline):
		print(theline.line,self.name)
		lines=theline.line.split('=')
		lv=None
		rv=None
		lv=self.findVarByName(lines[0])
		if(self.isRealData(theline)==True):
			if(lv.realValue!=None):
				line='\t'+'mov '+lv.realValue+','+lines[1]
				self.addline(line)
			else:
				lv.realValue=lv.name
				line=lv.realValue+': '+theline.line
				self.adddata(line)
		else:
			rv=self.findVarByName(lines[1])
			if(rv.realValue==None):
				print(rv.name+" 's realValue == None")
			if(lv.realValue==None):
				lv.realValue=rv.realValue
			else:
				line='\t'+'mov '+lv.realValue+','+rv.realValue
				self.addline(line)
		pass
		
	def copyT(self,theline):
		#print(theline.line)
		self.addline('\t'+theline.line)
		pass;
	
	def defI(self,content):
		theline=content.thisline()
		newvar=self.addvarT(theline.line[0:theline.strlen-1])
		newvar.executexContent(content)
		pass
		
	def addvarT(self,name,realValue=None):
		newvar=functree()
		newvar.name=name
		newvar.parent=self
		newvar.indent=self.indent+1
		newvar.realValue=realValue
		self.SubList.append(newvar)
		return newvar
	
	'''
	def realI(self,theline):
		thisline=theline.line
		parts=thisline.split(':')
		if(self.isRealWord(parts[0])):
			self.adddata(parts[0]+': '+parts[1])
	'''
	
	def noneI(self,theline):
		#self.addline('\n');
		pass
		
	def exitI(self,content):
		content.goback()
		pass
	'''
	def isRealWord(self,keyword):
		ptlen=len(part2)
		if(ptlen==3):
			if(part2[0]=='e'):
				try:
					['a','b','c','d'].index(part2[1])
					['x','h','l'].index(part2[2])
					return True
				except:
					try:
						['si','di','sp','bp'].index(part2[1:2])
						return True
					except:
						return False
		elif(ptlen==2):
			try:
				['a','b','c','d'].index(part2[0])
				['x','h','l'].index(part2[1])
				return True
			except:
				try:
					['si','di','sp','bp'].index(part2[0:1])
					return True
				except:
					try:
						['es','cs','ss','ds','fs','gs'].index(part2[0:1])
						return True
					except:
						return False
	'''
	
	def isRealData(self,theline):
		thisline=theline.line
		setpos=thisline.find('=')
		sign=thisline[setpos+1]
		if(setpos!=-1):
			if(sign=="'" or sign=='"'):
				parts=thisline.split('=')
				theline.line=parts[0]+': db '+parts[1]
				return True
			elif(sign<='9' and sign>='0'):
				parts=thisline.split('=')
				parts2=parts[1].split('.')
				try:
					typetrans={'char':'db','wc':'dw','int':'dd'}
					try:
						parts2[1]=typetrans[parts2[1]]
					except:
						print('type '+parts2[1]+" dosen't exist")
						pass
				except:
					return False
					pass
				tline=parts[0]+':\t'+parts2[1]+'\t'+parts2[0]
				theline.line=tline
				return True
			else:
				'''
				parts=sign.split('=')
				part2=parts[1]
				#////////
				if(self.isRealWord(part2)==True
				'''
				return False
		return False
		pass;
		
	def addline(self,realline):
		self.realContent.append(realline)
		
	def adddata(self,realline):
		self.realData.append(realline)
		
	def getWholeContent(self):
		tempContent=[]
		tempData=[]
		self.realname='__'+self.name
		if(self.parent!=None):
			self.realname=self.realname+self.parent.realname
			
		if(self.realContent!=[]):
			tempContent.append(self.realname+'____:')
		tempContent.extend(self.realContent)
		tempData.extend(self.realData)
		if(self.isCallable):
			#if called once
			tempContent.append('\tret');
			
		#print(len(self.SubList))
		#print(self)
		#input()
		for i in range(0,len(self.SubList)):
			subContent=self.SubList[i].getWholeContent()
			#print(subContent)
			#subContent=self.SubList[i].realContent
			tempContent.extend(subContent[0])
			tempData.extend(subContent[1])
			
		return [tempContent,tempData]
		
	def getWholeDoc(self):
		tempContent=self.getWholeContent()
		wholeContent=tempContent[0]+tempContent[1]
		print(wholeContent)
		tempDoc='\n'.join(list(wholeContent))+'\n'
		return tempDoc
		
def saveVarToASM(thevar):
	theDoc=thevar.getWholeDoc()
	if(theDoc!=None):
		filename=thevar.name+'.nasm';
		fp=open(filename,'w')
		fp.write(theDoc)
		fp.close()
	else:
		print('file is None');
	pass

def prescan(filename):
	linelist=organize(readfile(filename))
	#testlinelist(linelist)
	
	import os
	cwd=os.getcwd()
	os.chdir(os.path.dirname(filename))
	name_ext=os.path.basename(filename)
	filebasename=os.path.splitext(name_ext)[0]

	rootVar=functree()
	rootVar.name=filebasename
	
	import basesign
	basesigns=basesign.basesign
	for sign in basesigns:
		rootVar.addvarT(sign,sign)
	
	rootVar.executeContent(linelist)
	saveVarToASM(rootVar)
	
	os.chdir(cwd)
	
#processfixeddata
	
#def processlinebyline
	
#def copyinlinebody
	
if(__name__=="__main__"):
	prescan("F:/User/Desktop/sdd.asm")
	