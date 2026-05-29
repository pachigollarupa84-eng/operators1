Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Operators
#1.Arithmatic
a=2
b=4
print(a+b)
6
print(a-b)
-2
print(a*b)
8
print(a//b)
0
print(a/b)
0.5
print(a**b)
16
print(a%b)
2
#2.Assignment
c=3
d=8
print(c+=d)
SyntaxError: invalid syntax
c+=d
c
11
c-=3
c
8
c*=5
c
40
c//=6
c
6
c/=5
c
1.2
c**=7
c
3.583180799999999
c%=2
c
1.5831807999999992
d+=c
d
9.5831808
d-=3
d
6.583180799999999
d*=24
d
157.99633919999997
d//=32
d
4.0
d/=3
d
1.3333333333333333
d**=23
d
747.4651382547362
d%=45
d
27.46513825473619
#3.Comparison
g=4
h=9
g<h
True
h>g
True
g>h
False
h<g
False
g<=h
True
g>=h
False
h<=g
False
h>=g
True
g!=h
True
g==h
False
g1=30
h1=39
g1==h1
False
#Logical
k=6
l=9
k<l and l>k
True
k<=l and l>=k
True
k!=l and l==k
False
k<l or l>k
True
k>l or l<k
False
k!=l or k==l
True
not True
False
not False
True
#5.Identify
m=9
if type(m) is int:
    print("it is integer")

    
it is integer
>>> if type(m) is not int:
...     print("True")
... 
...     
>>> m1="rupa"
>>> if type(m1) is int:
...     print("yes")
... 
...     
>>> #6.Membership
...     
>>> n=2,3,4,5,6,7,8,9,10
>>> if 10 in n:
...     print(10)
... 
...     
10
>>> if 10 not in n:
...     print(10)
... 
...     
>>> if 20 in n:
...     print(20)
... 
...     
if 8 in n:
    print("yes")

    
yes
if 8 not in n:
    print("No")

    
