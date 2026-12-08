
try:
	fo=open('hellopython.txt','r')
	list1=[]
	for word in fo:
		pword=word.strip(' ') 
		list1=list(pword.split())
		if(len(list1)>5):
			for z in list1:
				print(z,end=" ")
			print()			
	fo.close()
	f=open('hellopython.txt','r')
	for word in f:
		pword=word.strip(' ') 
		list1=list(pword.split())
		for z in list1:
			print(f"{z} length is {len(z)}")
	f.close()
			
except:
	print("file not found error handle")	
	
