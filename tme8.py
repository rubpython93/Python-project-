def repete(li:List[T])->Set[T]:
    """pre:..."""
    e:T
    i:int
    comp:int=0
    res:Set[T]=set()
    for e in li:
        for i in range(0,len(li)):
            if e==li[i]:
                comp=comp+1
            if comp>=2:
                res.add(e)
        comp=0
    return res
assert repete([1,2,23,9,2,23,6,2,9])=={2,9,23}
assert repete([1,2,3,4])==set()
assert repete(['bonjour','ça','ça','va','?'])=={'ça'}

def sans_repete(li:List[T])->List[T]:
    """pre:..."""
    e:T
    i:T
    comp:int=0
    res:List[T]=[]
    for e in li:
        for i in res:
            if e==i:
                comp=comp+1
        if comp<1:
            res.append(e)
        comp=0
    return res
assert sans_repete([1, 2, 23, 9, 2, 23, 6, 2, 9])==[1, 2, 23, 9, 6]
assert sans_repete([1,2,3,4])==[1,2,3,4]
assert sans_repete([2,1,2,1,2,1,2])==[2,1]
assert sans_repete(['bonjour', 'ça', 'ça', 'va' , '?'])==['bonjour', 'ça', 'va', '?']

def uniques(li:List[T])->Set[T]:
    """pre:..."""
    res:Set[T]=set()
    e:T
    i:T
    comp:int=0
    for e in li:
        for i in li:
            if e==i:
                comp=comp+1
        if comp==1:
            res.add(e)
        comp=0
    return res
assert uniques([1, 2, 23, 9, 2, 23, 6, 2, 1])=={6, 9}
assert uniques([1, 2, 1, 1])=={2}
assert uniques([1, 2, 1, 2, 1])==set()

#q1 dict[str,float]

pr=Dict[str,float]

def prix_moyen(p:pr)->float:
    """pre:..."""
    somme:float=0.0
    e:str
    for e in p:
        somme=somme+p[e]
    return somme/len(p)
assert prix_moyen({'Sabre Laser': 229.0,'Mitendo DX': 127.30,'Coussin Linux':74.50,'Slip Goldorak': 29.90,'Station Nextpresso': 184.60})==129.06


def fourchette_prix(mn:float,mx:float,p:pr)->Set[str]:
    """pre:..."""
    e:str
    res:Set[str]=set()
    for e in p:
        if p[e]>mn and p[e]<mx:
            res.add(e)
    return res
assert fourchette_prix(50.0, 200.0, {'Sabre Laser': 229.0,'Mitendo DX': 127.30,'Coussin Linux': 74.50,'Slip Goldorak': 29.90,'Station Nextpresso': 184.60})=={'Coussin Linux', 'Mitendo DX', 'Station Nextpresso'}

def tous_disponabile(pn:pr,p:pr)->bool:
    """pre:..."""
    e:str
    trouvee:bool=True
    for e in pn:
        if e not in p:
            return False
    return True

def prix_achat(pn:pr,p:pr)->float:
    """pre:..."""
    somme:float=0.0
    e:str
    for e in pn:
        somme=somme+(p[e]*pn[e])
    return somme
assert prix_achat({'Sabre Laser': 3, 'Coussin Linux': 2, 'Slip Goldorak': 1},{'Sabre Laser': 229.0,'Mitendo DX': 127.30,'Coussin Linux': 74.50,'Slip Goldorak': 29.90,'Station Nextpresso': 184.60})==865.9



Dict_Ang_Fra:Dict[str, str]
Dict_Ang_Fra={'the': 'le', 'cat': 'chat',
'fish': 'poisson', 'catches': 'attrape'}
Dict_Fra_Ita:Dict[str, str]
Dict_Fra_Ita = {'le': 'il', 'chat': 'gatto',
'poisson': 'pesce', 'attrape': 'cattura'}

def traduction_mot_a_mot(li:List[str],pr:Dict[str, str])->List[str]:
    """pre:..."""
    res:List[str]=[]
    e:str
    for e in li:
        res.append(pr[e])
    return res
assert traduction_mot_a_mot([],Dict_Ang_Fra)==[]
assert traduction_mot_a_mot(['cat'],Dict_Ang_Fra)==['chat']
assert traduction_mot_a_mot(['the', 'cat', 'catches', 'the', 'fish'],Dict_Ang_Fra)==['le', 'chat', 'attrape', 'le', 'poisson']
assert traduction_mot_a_mot(['le', 'chat', 'attrape', 'le', 'poisson'],Dict_Fra_Ita)==['il', 'gatto', 'cattura', 'il', 'pesce']

def dictionnaire_inverse(li:Dict[str, str])->Dict[str, str]:
    """pre:..."""
    e:str
    res:Dict[str,str]=dict()
    for e in li:
        a:str=li[e]
        res[a]=e
    return res
assert dictionnaire_inverse({"cat": "chat"})=={'chat': 'cat'}
assert dictionnaire_inverse(Dict_Ang_Fra)=={'poisson': 'fish', 'le': 'the', 'chat': 'cat', 'attrape': 'catches'}
assert dictionnaire_inverse(Dict_Fra_Ita)=={'pesce': 'poisson', 'il': 'le', 'gatto': 'chat', 'cattura': 'attrape'}

def composition_dictionnaires(dico1:Dict[str,str],dico2:Dict[str,str])->Dict[str,str]:
    """pre:..."""
    res:Dict[str,str]=dict()
    e:str
    for e in dico1:
        a:str=e
        res[a]=dico2[dico1[e]]
    return res
assert composition_dictionnaires({"chat":"cat"}, {"cat":"gatto"})=={'chat': 'gatto'}
assert composition_dictionnaires(Dict_Ang_Fra, Dict_Fra_Ita)=={'fish': 'pesce', 'catches': 'cattura', 'the': 'il', 'cat': 'gatto'}

def valeur_decomposition(decomp:Dict[int, int])->int:
    """pre:..."""
    e:int
    somme:int=1
    for e in decomp:
        somme=somme*e**decomp[e]
    return somme
assert valeur_decomposition({2:1,3:1,5:1})==30
assert valeur_decomposition({2:3,7:1})==56
assert valeur_decomposition({2:10})==1024

def decomposition(li:List[int])->Dict[int,int]:
    """pre:..."""
    e:int
    i:int
    comp:int=0
    res:Dict[int,int]=dict()
    for e in li:
        for i in li:
            if e==i:
                comp=comp+1
        res[e]=comp
        comp=0
    return res
assert decomposition([2,3,5])=={2:1,3:1,5:1}
assert decomposition([2,2,2,7])=={2:3,7:1}
assert decomposition([2,2,2,2,2,2,2,2,2,2])=={2:10}

def liste_nombres_premiers(n:int)->List[int]:
    """pre:..."""
    x:int
    i:int
    res:List[int]=[]
    for x in range(2,n+1):
        est_premier:bool=True
        for i in range(2,x):
            if x%i==0:
                est_premier=False
            else:
                est_premier=est_premier
        if est_premier==True:
            res.append(x)
    return res

def liste_facteurs_premiers(n:int)->List[int]:
    """pre:..."""
    facteur:List[int]=[]
    prem:List[int]=liste_nombres_premiers(n)
    p:int
    a:int=n
    for p in prem:
        while a%p==0:
            facteur.append(p)
            a=a//p
    return facteur
assert liste_facteurs_premiers(30)==[2,3,5]
assert liste_facteurs_premiers(56)==[2,2,2,7]
assert liste_facteurs_premiers(13)==[13]

assert liste_nombres_premiers(10) == [2, 3, 5, 7]
assert liste_nombres_premiers(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert liste_nombres_premiers(2) == [2]

def decomposition_facteurs_premiers(n:int)->Dict[int,int]:
    """pre:..."""
    facteur:Dict[int,int]=dict()
    prem:List[int]=liste_nombres_premiers(n)
    p:int
    a:int=n
    for p in prem:
        comp:int=0
        while a%p==0:
            comp=comp+1
            a=a//p
        if comp!=0:
            facteur[p]=comp
    return facteur
assert decomposition_facteurs_premiers(1024)=={2:10}
assert decomposition_facteurs_premiers(30)=={2:1,3:1,5:1}
assert decomposition_facteurs_premiers(56)=={2: 3, 7: 1}
assert decomposition_facteurs_premiers(13)=={13:1}



