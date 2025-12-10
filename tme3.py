def nb_couples_intervalle(n:int,p:int)->int:
    """PRECONDITION:n<=p
    renvoie le nombre de couples (i, j) d’entiers appartenant à l’intervalle [n, p]
    tels que i < j."""
    i:int=n
    j:int=i+1
    comp:int=0
    while i<=p:
        while j<=p:
            j=j+1
            comp=comp+1
        i=i+1
        j=i+1
    return comp
assert nb_couples_intervalle(0, 0)==0
assert nb_couples_intervalle(2, 4)==3
assert nb_couples_intervalle(-1, 3)==10

def nb_couples_divise(n:int,p:int)->int:
    """PRECONDITION:n<=p
    compte le nombre de couples (i, j) d’entiers distincts appartenant à l’intervalle
    [n, p] tels que i divise j."""
    i:int=n
    j:int=i+1
    comp:int=0
    while i<=p:
        while j<=p:
            j=j+1
            if i!=0:
                if j%i==0:
                    comp=comp+1
        i=i+1
        j=i+1
    return comp
assert nb_couples_divise(4,6)==0
assert nb_couples_divise(2,6)==3
assert nb_couples_divise(-1,1)==2
assert nb_couples_divise(1,10)==17


def nb_couples_divise_trace(n:int,p:int)->int:
    """PRECONDITION:n<=p
    compte le nombre de couples (i, j) d’entiers distincts appartenant à l’intervalle
    [n, p] tels que i divise j."""
    i:int=n
    j:int=i+1
    comp:int=0
    while i<=p:
        while j<=p:
            j=j+1
            print('couple',i,j)
            if i!=0:
                if j%i==0:
                    comp=comp+1
                    print (i,'divise',j,'!') 
                
        i=i+1
        j=i+1
    return comp


def existe_couples_divise(n:int,p:int)->bool:
    """Pre:n<p
    Renvoie True s'il existe un couple (i,j) d'entiers appartenant
    à l'intervalle [n,p] tels que i != j et i divise j,
    ou False sinon."""
    i:int=n
    j:int=i+1
    comp:int=0
    while i<=p:
        while j<=p:
            j=j+1
            if i!=0:
                if j%i==0:
                    comp=comp+1
        if comp!=0:
            return True
        i=i+1
        j=i+1
    return False
assert existe_couples_divise(0,0)==False
assert existe_couples_divise(2,6)==True
assert existe_couples_divise(-1,1)==True
assert existe_couples_divise(1,10)==True
assert existe_couples_divise(21,34)==False

def factorielle(n:int)->int:
    """Pre:n>=0
    Retourne le produit factoriel n!"""
    k:int=1
    f:int=1
    nb_obp:int=n-1
    while k<= n:
        f=f*k
        k=k+1
    print(nb_obp)
    return f
assert factorielle(5)==120


def combinaison(n:int,k:int)->float:
    """Pre: k<=n
    étant donné deux entiers n et k, retourne le nombre"""
    return factorielle(n)/(factorielle(k)*factorielle(n-k))
#on trouve 8 car en additionnant 4+2+1+1 on obtient 8.
#on trouve 18 car en additionnant 9+3+5+1 on obtient 18.
#on trouve 1998 car en additionnant 999+1+997+1 on obtient 1998. et pour la derniere on trouve la meme chose 1998

def combi_rapide(n:int,k:int)->float:
    """pre:k>0 and k>n"""
    if k==0:
        return k
    res:int=1
    comp:int=1
    while comp<=k:
        res=res*(n-k+comp)//comp
        comp=comp+1
    print(comp*2)
    return res
assert combi_rapide(5,3)==10
assert combi_rapide(10,4)==210

#il faut pour le 1er 12 multiplication et division et pour la 2eme 8
