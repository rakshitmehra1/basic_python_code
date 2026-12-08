def process_sales(filename):
    try:
        fo=open(filename,'r')
        for each in fo:
            try:
                list1=list((each.strip()).split(','))
                item_name=list1[0]
                price=float(list1[1])
            except:
                f=open('error_log.txt','a')
                f.write(each)
                f.close()
            if(price>100):
                print(f"[HIGH VALUE]{each}")


    except:
        print("input file not found")        