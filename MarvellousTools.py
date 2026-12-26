def MapX(task,elements):
    result=[]
    for no in elements:
        ret=task(no)
        ret.append(ret)
        
    return result


def filterX(task,element):
    result=[]
    for no in element:
        ret=task(no)

        if ret==True:
            result.append(no)

    return result


def ReduceX(task,element):
    ret=0
    for no in element:
        ret=task(ret,no)
    return ret    
