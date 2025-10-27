
import time
def cache(func):
    
    cached={}

    def implement_cache(*args,**kwargs):
     
     all_args=args

     if all_args in cached:
        return cached[all_args]
     else:
        cached[all_args]=func(*args,**kwargs)
        return cached[all_args]
    return implement_cache


@cache
def total(a,b,c=1):
    time.sleep(5)
    return (a+b)-c

ans1=total(1,2,c=3)
print(ans1)

ans1=total(3,4,c=5)
print(ans1)

ans1=total(2,3,c=1)
print(ans1)

ans1=total(1,2,c=3)
print(ans1)

ans1=total(2,1,c=3)
print(ans1)