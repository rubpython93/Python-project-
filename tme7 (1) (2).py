def oracle42(k:int)->str:
    """Indique si k est 'plus petit','plus grand' ou 'égal' au nombre secret."""
    if k==42:
        return 'égal'
    elif k<42:
        return 'plus petit'
    else:
        return 'plus grand'



def divination(oracle:Callable[[int],str],a:int,b:int)->int:
    """l'oracle retourne la chaîne 'plus petit','plus grand' ou 'égal' Précondition : b>a>=     0 Retourne le nombre d'étapes permettant de deviner le nombre caché,selon les réponses      données par l'oracle.Ce nombre est compris entre les bornes a et b (incluses)"""
    trouve:int=a
    i:int=0
    ora:str=oracle(trouve)
    while ora=='plus petit':
        ora=oracle(trouve+i)
        i=i+1
    return i

def divination_rec(oracle:Callable[[int],str],a:int,b:int,c:int)->int:
    """pre:..."""
    m:int=(b+a)//2
    ora:str=oracle(m)
    if ora=='égal':
        return c+1
    elif ora=='plus petit':
        return divination_rec(oracle,m+1,b,c+1)
    elif ora=='plus grand':
        return divination_rec(oracle,a,m-1,c+1)


assert divination_rec(oracle42, 1, 100, 0)==7
assert divination(oracle42, -1000, 1000)==1043
assert divination_rec(oracle42, -1000, 1000,0)==9

import math

def f_fun(x:int)->int:
    """pre:..."""
    return (x*x)-2
def f_deriv(x:int)->int:
    """pre:..."""
    return 2*x

def approx_newton(f:Callable[[float],float],df:Callable[[float],float],x0:float,n:int)->float:
    """pre:..."""
    if n==0:
        return x0
    res:float=x0
    i:int=n
    while i!=0:
        res=res-f(res)/df(res)
        i=i-1
    return res

assert approx_newton(f_fun,f_deriv, 1.0, 2)==1.4166666666666667
        
def approx_newton_rec(f:Callable[[float],float],df:Callable[[float],float],x0:float,n:int)->float:
    """pre:..."""
    if n==0:
        return x0
    res:float=x0
    res=res-f(res)/df(res)
    return approx_newton_rec(f,df,res,n-1)

assert approx_newton_rec(f_fun,f_deriv, 1.0, 2)==1.4166666666666667
assert approx_newton_rec(f_fun, f_deriv, 1.0, 5)==1.4142135623730951
assert approx_newton_rec(f_fun, f_deriv, 1.0, 6)==1.414213562373095
assert  approx_newton_rec(f_fun, f_deriv, 1.0, 10)==1.414213562373095

def oppose(n:int)->int:
    """Retourne l'opposé de n"""
    return -n
def double(n:int)->int:
    """Retourle le double de n"""
    return 2*n

def fmap(f:Callable[[T],U],lst:List[T])->List[U]:
    """pre:..."""
    res:List[U]=[]
    e:T
    for e in lst:
        res.append(f(e))
    return res
assert fmap(oppose,[1,2,3,4,5])==[-1, -2, -3, -4, -5]
assert fmap(double, [1, 2, 3, 4, 5])==[2,4,6,8,10]
assert fmap(len,["un", "deux", "trois", "quatre", "cinq"])==[2,4,5,6,4]

def fmap2(f:Callable[[T],U],lst:List[T])->List[U]:
    """pre:..."""
    return [f(e) for e in lst]
assert fmap2(oppose,[1,2,3,4,5])==[-1, -2, -3, -4, -5]
assert fmap2(double, [1, 2, 3, 4, 5])==[2,4,6,8,10]
assert fmap2(len,["un", "deux", "trois", "quatre", "cinq"])==[2,4,5,6,4]

def even(n:int)->bool:
    """Retourne True ssi n est pair"""
    return n%2==0

def odd(n:int)->bool:
    """Retourne True ssi n est impair"""
    return not(even(n))

def ffilter(pred:Callable[[int],bool],lst:List[int])->List[int]:
    """pre:..."""
    res:List[int]=[]
    e:int
    for e in lst:
        if pred(e)==True:
            res.append(e)
    return res
assert ffilter(even,[1,2,3,4,5,6,7])==[2,4,6]
assert ffilter(odd,[1,2,3,4,5,6,7])==[1,3,5,7]

def ffilter2(pred:Callable[[int],bool],lst:List[int])->List[int]:
    """pre:..."""
    return [e for e in lst if pred(e)]
assert ffilter2(even,[1,2,3,4,5,6,7])==[2,4,6]
assert ffilter2(odd,[1,2,3,4,5,6,7])==[1,3,5,7]

