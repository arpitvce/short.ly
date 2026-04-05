BASE62="0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
CHAR_MAP={c:i for i,c in enumerate(BASE62)}
base=len(BASE62)
def encode(num:int)->str:
    if num==0:
        return BASE62[0]
    res=[]
    while num>0:
        res.append(BASE62[num%base])
        num//=base
    res=res[::-1]
    return "".join(res)

def decode(string:str)->int:
    num=0
    for c in string:
        num=num*base+CHAR_MAP[c]
    return num
