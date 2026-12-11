def outer():
    count=0
    
    def inner():
        nonlocal count
        count=count+1
        print("Inear counter : ",count)
    inner()
    print("Outer counter : ",count)       
outer()