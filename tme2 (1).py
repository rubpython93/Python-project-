import math
import random

def somme_impairs_inf (n:int)->int:
    """pre:n>0
    renvoie la somme des entiers impairs inférieurs ou égaux à n."""
    res:int=0
    a:int=0
    while a<=n:
        if a%2==1:
            res=res+a
        a=a+1
    return res
assert somme_impairs_inf(1)==1
assert somme_impairs_inf(2)==1
assert somme_impairs_inf(5)==9

def somme_premiers_impairs(n:int)->int:
    """precondition:n>0 renvoie la somme des premiers entiers impairs"""
    return n**2
assert somme_premiers_impairs(1)==1
assert somme_premiers_impairs(2)==4
assert somme_premiers_impairs(5)==25

def fibonacci(n:int)->int:
    """pre:n>0
    calcul le n-ième terme de la suite de Fibonacci."""
    if n==0:
        return 0
    if n==1:
        return 1
    F0:int=0
    F1:int=1
    res:int=0
    comp:int=0
    while comp<n-1:
        res=F0+F1
        F0=F1
        F1=res
        comp=comp+1
    return res
assert fibonacci(8)==21
assert fibonacci(7)==13

def fibo_diff(n:int)->float:
    """pre:n>0
    retourne le k-ième terme de la suite D."""
    nk:int=fibonacci(n)
    nk1:int=fibonacci(n-1)
    return nk/nk1
assert fibo_diff(5)==1.6666666666666667
assert fibo_diff(10)==1.6176470588235294
assert fibo_diff(41)==1.618033988749895

def fibo_approx(n:int)->float:
    """Pre:n>0
    utilise la formule précédente pour approcher les éléments de la suite de Fibonacci."""
    ap:float=(1+math.sqrt(5))/2
    return (ap**n)/math.sqrt(5)

assert fibo_approx(5)==4.959674775249769
assert fibo_approx(10)==55.00363612324743


def lancer_de6()->float:
    """Pre:renvoie à chaque appel une valeur entière comprise entre 1 et 6."""
    r:int=int(random.random()*6)+1
    return r
def moyenne_plusieur_lancer(n:int)->float:
    """pre:retourne la moyenne obtenue en lançant n fois un dé à 6 faces à l’aide de la fo
    ction précédente."""
    comp:int=0
    garde:float=0
    while comp!=n:
        garde=garde+lancer_de6()
        comp=comp+1
    return garde/comp

def frequence_valeur(n:int,m:int)->float:
    """pre:retourne la fréquence d’apparition de la valeur r lors de n lancers d’un dé à 6 faces à l’aide de la fonction lancer_de6"""
    comp:int=0
    res:float=0.0
    v:int=0
    while comp<=m:
        r:float=lancer_de6()
        if r==n:
            v=v+1
        comp=comp+1
    return v/m
assert frequence_valeur(1,1)==0.0

def lancer_deN(n:int)->float:
    """Pre:renvoie à chaque appel une valeur entière comprise entre 1 et 6."""
    r:int=int(random.random()*n)+1
    return r





