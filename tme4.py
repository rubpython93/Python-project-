def est_voyelle(c : str) -> bool:
    """Précondition : len(c) == 1
    Retourne True si et seulement si c est une voyelle miniscule ou majuscule."""
    return (c == 'a') or (c == 'A') \
    or (c == 'e') or (c == 'E') \
    or (c == 'i') or (c == 'I') \
    or (c == 'o') or (c == 'O') \
    or (c == 'u') or (c == 'U') \
    or (c == 'y') or (c == 'Y')

assert est_voyelle('a') == True
assert est_voyelle('E') == True
assert est_voyelle('b') == False
assert est_voyelle('y') == True
assert est_voyelle('z') == False

def nb_voyelles(s:str)->int:
    """pre:retourne le nombre de voyelles présentes dans une chaîne s passée en paramètre"""
    comp:int=0
    i:str
    for i in s:
        if est_voyelle(i):
            comp=comp+1
    return comp

assert nb_voyelles('la maman du petit enfant le console')==12
assert nb_voyelles('mr brrxcx')==0
assert nb_voyelles('ai al o ents')==5

def nb_voyelle_accents(s:str)->int:
    """pre:retourne le nombre de voyelles présentes dans une chaîne s passée en paramètre"""
    comp:int=0
    i:str
    for i in s:
        if est_voyelle(i) or i=='é':
            comp=comp+1
    return comp

assert nb_voyelle_accents('la maman du bébé le réconforte')==11

def sans_voyelle(s:str)->str:
    """pre:élimine les voyelles d’une chaîne de caractères."""
    i:str
    res:str=''
    for i in s:
        if not est_voyelle(i):
            res=res+i
    return res
assert sans_voyelle('aeiouy')==''
assert sans_voyelle('la balle au bond rebondit')=='l bll  bnd rbndt'
assert sans_voyelle('mr brrxcx')=='mr brrxcx'

def mot_mystere(s:str)->str:
    """pre:élimine les voyelles d’une chaîne de caractères."""
    i:str
    a:str=s
    res:str=''
    for i in s:
        if est_voyelle(i):
            res=res+'_'
        else:
            res=res+i
    return res
assert mot_mystere('aeiouy')=='______'
assert mot_mystere('la balle au bond rebondit bien')=='l_ b_ll_ __ b_nd r_b_nd_t b__n'
assert mot_mystere('mr brrxcx')=='mr brrxcx'

def base_comp(s:str)->str:
    """pre:s==A or s==G or s==T or s==C
     renvoie la base complémentaire"""
    if s=='A':
        return 'T'
    elif s=='G':
        return 'C'
    elif s=='T':
        return 'A'
    else:
        return 'G'
assert base_comp('A')=='T'
assert base_comp('G')=='C'
assert base_comp('T')=='A'
assert base_comp('C')=='G'

def brin_comp(s:str)->str:
    """Pre:s==A or s==G or s==T or s==C
    envoie le brin d’ADN complémentaire"""
    comp:int=len(s)-1
    res:str=''
    while comp>=0:
        res=res+base_comp(s[comp])
        comp=comp-1
    return res
assert brin_comp('ATCG')=='CGAT'
assert brin_comp('ATTGCCGTATGTATTGCGCT')=='AGCGCAATACATACGGCAAT'

def test_comp(b1:str,b2:str)->bool:
    """pre:teste si ces deux brins sont complémentaire"""
    if len(b1)!=len(b2):
        return False
    elif brin_comp(b1)==b2:
        return True
    return False
assert test_comp('','')==True
assert test_comp('', 'ATCG')==False
assert test_comp('ATCG', '')==False
assert test_comp('ATCG', 'CGAT')==True
assert test_comp('ATCG', 'TAAG')==False
assert test_comp('ATTGCCGTATGTATTGCGCT', 'AGCGCAATACATACGGCAAT')==True

def test_sous_sequence(b1:str,b2:str)->bool:
    """pre:teste si le premier est une sous-sequence du second"""
    if b1=='':
        return True
    i:int
    v:int
    for i in range(0,len(b2)-len(b1)+1):
        trouvee:bool=True
        #if b1 == b2[i:i+len(b2)+1]:
        for v in range(0,len(b1)):
            if b1[v]!=b2[i+v]:
                trouvee=False
        if trouvee==True:
            return True
    return False
assert test_sous_sequence('','')==True
assert test_sous_sequence('','ATCG')==True
assert test_sous_sequence('ATCG','')==False
assert test_sous_sequence('GC', 'TAGC')==True
assert test_sous_sequence('GC', 'TAAG')==False
assert test_sous_sequence('CA','TAACGGCATACATAACGCGA')==True

def recherche_sous_sequence(b1:str,b2:str)->Optional[int]:
    """pre:renvoie l’indice de b2 correspondant au début de b1 si b1 est une sous-séquence
    de b2 et ne renvoie rien (None) sinon"""
    if len(b1)==0:
        return 0
    i:int
    for i in range(0,len(b2)-len(b1)+1):
        if b1==b2[i:i+len(b1)]:
            return i
    return None
assert recherche_sous_sequence('','')==0
assert recherche_sous_sequence('','ATCG')==0
assert  recherche_sous_sequence('ATCG','')==None
assert recherche_sous_sequence('GC', 'TAGC')==2
assert recherche_sous_sequence('GC', 'TAAC')==None
assert recherche_sous_sequence('CATA','TAACGGCATACATAACGCGA')==6
