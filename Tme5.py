#ruben e
def max_liste(nb:List[float])->float:
    """pre:len(nb)>0
    renvoie le + grand entier de la liste"""
    mx:float=nb[0]
    e:float
    for e in nb:
        if e>mx:
            mx=e
    return mx
assert max_liste([3, 7, 9, 5.4, 8.9, 9, 8.999, 5])==9.0
assert max_liste([3, 7, 9, 5.4, 8.9, 9, 8.999, 10.0])==10.0

def nb_occurrences(l:List[T],x:T)->int:
    """pre:renvoie le nb d'occurence de x dans L"""
    res:int=0
    e:T
    for e in l:
        if e==x:
            res=res+1
    return res
assert nb_occurrences([3, 7, 9, 5.4, 8.9, 9, 8.999, 5], 9)==2
assert nb_occurrences(["chat", "ours", "chat", "chat", "loup"], "chat")==3
assert nb_occurrences(["chat", "ours", "chat", "chat", "loup"], "ou")==0

def nb_max(l:List[float])->int:
    """pre:len(l)>0
    renvoie le nb d'occurrence du max de L daan l"""
    return nb_occurrences(l,max_liste(l))
assert nb_max([3, 7, 9, 5.4, 8.9, 9, 8.999, 5])==2
assert nb_max([-2, -1, -5, -3, -1, -4, -1])==3

def moyenne(l:List[float])->float:
    """pre:renvoie la moyenne des éléments de cette liste."""
    res:float=0.0
    i:float
    nb:int=len(l)
    for i in l:
        res=res+i
    return res/nb
assert moyenne([1, 2, 3, 4, 5])==3.0
assert moyenne([1, 2.5, 3.5, 4, 5])==3.2
assert moyenne([5])==5.0

def somme(l:List[float])->float:
    """pre:renvoie la somme des éléments de cette liste, ou 0 si la liste est vide."""
    res:float=0.0
    i:float
    for i in l:
        res=res+i
    return res
assert somme([1, 2, 3, 4, 5])==15
assert somme([1, 2.5, 3.2, 4, 5])==15.7
assert somme([])==0

def carres(l:List[float])->List[float]:
    """pre:envoie la liste des carrés des éléments de L."""
    res:List[float]=[]
    i:float
    for i in l:
        cr:float=i*i
        res.append(cr)
    return res
assert carres([1, 2, 3, 4, 5])==[1, 4, 9, 16, 25]
assert carres([1, -2, -3, 4, 5])==[1, 4, 9, 16, 25]
assert carres([])==[]
assert carres([10, 0.5, 2.0])==[100, 0.25, 4.0]

def variance(l:List[float])->float:
    """pre:renvoie la variance de la liste"""
    lcar:List[float]=carres(l)
    mcar:float=moyenne(l)*moyenne(l)
    return moyenne(lcar)-mcar
assert variance([10, 10, 10, 10])==0.0
assert variance([20, 0, 20, 0])==100.0

import math
def ecart_type(l:List[int])->float:
    """pre:renvoie l’écart-type de la liste"""
    return math.sqrt(variance(l))
assert ecart_type([10, 10, 10, 10])==0.0
assert  ecart_type([20, 0, 20, 0])==10.0
assert  ecart_type([15, 15, 5, 5])==5.0
assert  ecart_type([12, 11, 10, 12, 11])==0.7483314773547993

def list_mult(lr:List[int],i:int)->List[int]:
    """pre:retourne la liste obtenue en multipliant par k tous les éléments de L."""
    res:List[int]=[]
    e:int
    for e in lr:
        mul:int=e*i
        res.append(mul)
    return res
assert list_mult([3, 5, 9, 4], 2)==[6, 10, 18, 8]
assert list_mult([], 2)==[]

def list_div(L:List[int],i:int)->List[int]:
    """pre:retourne la liste obtenue en divisant par k les éléments de L qui sont multiple      s de k et en supprimant les autres."""
    res:List[int]=[]
    e:int
    for e in L:
        if e%i==0:
            mul:int=e//i
            res.append(mul)
    return res
assert list_div([2, 7, 9, 24, 6], 2)==[1, 12, 3]
assert list_div([2, 7, 9, 24, 6], 3)==[3, 8, 2]
assert list_div([2, 7, 9, 24, 6], 5)==[]
assert list_div([2, 7, 9, -24, 6], -3)==[-3, 8, -2]
assert list_div([], 3)==[]

def jonction(l:List[str],c:str)->str:
    """pre: len c==1 Retourne la chaîne composée de la jonction des chaîne de L séparées d      eux-à-deux par le caractère séparateur c."""
    i:int
    res:str=''
    for i in range(0,len(l)):
        res=res+l[i]
        if i<=len(l)-2:
            res=res+c
    return res
assert jonction(['un', 'deux', 'trois', 'quatre'], '.')=='un.deux.trois.quatre'
assert jonction(['les', 'mots', 'de', 'cette', 'phrase'], ' ')=='les mots de cette phrase'
assert jonction(['un'], '+')=='un'
assert jonction([], '+')==''

def separation(s:str,c:str)->List[str]:
    """pre: len(c)==1 etourne la liste de chaînes composées des sous-chaînes de s séparées      par le caractère séparateur c.Le séparateur c n'est pas présent dans la chaîne
    résulat."""
    if s=='':
        return []
    res:List[str]=[]
    mots:str=''
    i:int
    for i in range(0,len(s)):
        if s[i]!=c:
            mots=mots+s[i]
        elif s[i]==c:
            res.append(mots)
            mots=''
    res.append(mots)
    return res
assert separation('un.deux.trois.quatre', '.')==['un', 'deux', 'trois', 'quatre']
assert separation('les mots de cette phrase', ' ')==['les', 'mots', 'de', 'cette', 'phrase']
assert separation('les mots de cette phrase', '.')==['les mots de cette phrase']
assert separation('', '+')==[]
    


