try:
	fo=open('hellopython.txt','r')
	print(fo.read())
	for word in fo:
		pword=word.strip(' ')
		print(f"lenght of {pword} is {len(pword)}"	
except:
	print("file not found error handle")			
