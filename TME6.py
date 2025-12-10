# 7.2

def nb_de_max( l : List[float])->Tuple[float,float] :
    """précondition : len (l) > 0
    renvoie un couple contenant le maximum et le nombre de fois où
    ce maximum apparaît dans la liste
    """

    mx : float = l[0]
    k : int
    compte : float = 1.0

    if len(l) == 1:
        return (l[0], 1)

    for k in range (len(l)) :
    
        if mx >= l[k]:
            if l[k] == mx:
                compte = compte + 1
        else:
            mx = l[k]
            compte = 1.0
            
    return (mx, compte)
    
   
assert nb_de_max([10])==(10, 1)
assert nb_de_max([3, 7, 9, 5.4, 8.9, 9, 8.999, 5])==(9, 2)
assert nb_de_max([-2, -1, -5, -3, -1, -4, -1])==(-1, 3)


# 7.6

Etudiant = Tuple[str, str, int, List[int]]
BaseUPMC : List[Etudiant]
BaseUPMC = [('GARGA', 'Amel', 20231343, [12, 8, 11, 17, 9]), ('POLO', 'Marcello', 20342241, [9, 11, 19, 3]), ('AMANGEAI', 'Hildegard', 20244229, [15, 11, 7, 14, 12]), ('DENT', 'Arthur', 42424242, [8, 4, 9, 4, 12, 5]), ('ALEZE', 'Blaise', 30012024, [17, 15, 20, 14, 18, 16, 20]), ('D2', 'R2', 10100101, [10, 10, 10, 10, 10, 10])]


def note_moyenne( l: List[float]) -> float:
    """Pré:
    Renvoie la moyenne de la liste de notes
    """

    e: float
    tot: float = 0.0

    if l == []:
        return tot
    
    for e in l:
        tot = e + tot

    return tot / len(l)
           
assert note_moyenne([12, 8, 14, 6, 5, 15])==10.0
assert note_moyenne([])==0.0  

def moyenne_generale (Base: List[Etudiant]) -> float:
    """retourne la moyenne générale des notes des étudiants enregistré"""

    e: Etudiant
    lr : List[float] = []
    
    for e in Base:
        _,_,_,note = e
        lr.append(note_moyenne(note))
        

    return note_moyenne(lr)

assert moyenne_generale(BaseUPMC)==11.307142857142857
assert moyenne_generale([])==0.0 

def top_etudiant (bd : List[Etudiant]) -> Tuple[str, str]:
    """Précondition : len(bd) > 0
    retourne un étudiant de la base bd avec la meilleure moyenne. Si des étudiants sont ex-aequo alors on retourne le premier dans l'ordre séquentiel de la liste.
    """

    _,_,_,n = bd[0]
    
    mx : float = note_moyenne(n)
    e: Etudiant
    mxnp: Tuple[str,str]

    for e in bd:
        nom,prenom,_,note = e
        x: float = note_moyenne(note)
        
        if mx <= x:
            mx = x
            mxnp= (nom,prenom)

            
    return mxnp

assert top_etudiant(BaseUPMC)==('ALEZE', 'Blaise')

def recherche_moyenne (rnum: int, bd: List[Etudiant]) -> Optional[float]:
    """Retourne la moyenne de l'étudiant correspondant ou None si ce numéro est inconnu"""

    e: Etudiant

    for e in bd:
        _,_,netu,note = e

        if netu == rnum:
            return note_moyenne(note)

    return None

assert recherche_moyenne (20244229, BaseUPMC) == 11.8
assert recherche_moyenne (20342241, BaseUPMC) == 10.5
assert recherche_moyenne (2024129111, BaseUPMC) == None

#8.6

def mauvaise_note (etu: str, bd: List[Etudiant]) -> bool:
    """Retourne True si l'étudiant à obtenu une note inférieure à la moyenne, ou False sinon"""

    e: Etudiant
    i: int

    for e in bd:
        nom,prenom,_,note = e
        
        if nom == etu or prenom == etu:
            
            for i in note:
                if i < 10:
                    return True
            return False
    return False

assert mauvaise_note('Amel', BaseUPMC) == True
assert mauvaise_note('ALEZE', BaseUPMC) == False
assert mauvaise_note('D2', BaseUPMC) == False


def etu_mauvaise_note (bd : List[Etudiant]) -> List[Etudiant]:
    """Retoune la liste des étudiants ayant obtenu au moins une note en dessous de 10"""
    
    return [(nom, prenom, netu, notes) for (nom, prenom, netu, notes) in bd if mauvaise_note(nom, bd)]

assert etu_mauvaise_note(BaseUPMC) == [('GARGA', 'Amel', 20231343, [12, 8, 11, 17, 9]), ('POLO', 'Marcello', 20342241, [9, 11, 19, 3]), ('AMANGEAI', 'Hildegard', 20244229, [15, 11, 7, 14, 12]), ('DENT', 'Arthur', 42424242, [8, 4, 9, 4, 12, 5])]

def nom_mauvaise_note (bd : List[Etudiant]) -> List[str]:
    """renvoie uniquement le nom des étudiants ayant obtenu au moins une note en dessous de 10"""

    return [(nom) for (nom, prenom, netu, notes) in bd if mauvaise_note(nom, bd)]

assert nom_mauvaise_note(BaseUPMC)==['GARGA', 'POLO', 'AMANGEAI', 'DENT']

def netu_bonne_note (bd : List[Etudiant]) -> List[int]:
    """Retoune le nom des étudiants ayant obtenu au moins une note en dessous de 10"""

    return [(netu) for (nom, prenom, netu, notes) in bd if not mauvaise_note(nom, bd)]

assert netu_bonne_note(BaseUPMC)==[30012024, 10100101]

#8.3

def liste_non_multiple (n:int, l: List[int]) -> List[int]:
    """Pré: n > 0
    Renvoie la liste d'élément l qui ne sont pas multiple de n
    """

    return [i for i in l if i % n != 0]

assert liste_non_multiple(2,[2,3,4,5,6,7,8,9,10])==[3, 5, 7, 9]
assert liste_non_multiple(3,[2,3,4,5])==[2, 4, 5]
assert liste_non_multiple(2,[2,4,6])==[]
assert liste_non_multiple(2,[])==[]
assert liste_non_multiple(7,[2,3,4,5])==[2, 3, 4, 5]

def eratosthene (n: int) -> List[int]:
    """Pré: n >= L
    Calcule la liste des nombres premiers inférieurs ou égaux à l'entier n
    """

    i: int = 2
    liste: List[int] = []
    res: List[int] = []
    x: int = 0

    while i <= n:
        liste.append(i)
        i = i + 1

    while len(liste) > 0:
        res.append(liste[0])
        liste = liste_non_multiple(liste[0], liste)

    while x < len(liste):
            res.append(liste[x])
            x = x + 1

    return res

assert eratosthene(10)==[2, 3, 5, 7]
assert eratosthene(2)==[2]
assert eratosthene(40)==[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]

def liste_facteurs_premiers (n: int) -> List[int]:
    """Pré: n >= 2
    Calcule la liste de facteurs premiers de n
    """

    return [e for e in eratosthene(n) if n % e == 0]

assert liste_facteurs_premiers(2) == [2]
assert liste_facteurs_premiers(10) == [2, 5]
assert liste_facteurs_premiers(2*3*7) == [2, 3, 7]
assert liste_facteurs_premiers(2*3*4*7*9) == [2, 3, 7]
