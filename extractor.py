def extraction_id (text):
    a=reversed(text)
    extractor =""
    cont=0
    
    for i in a:
        cont += 1
        if cont <= 11:
            extractor +=i
    print (extractor[::-1])
