def func409(a,b,c,d,e,f):
    import math 
    g=math.sqrt((a-c)*(a-c)+(b-d)*(b-d))
    h=math.sqrt((a-e)*(a-e)+(b-f)*(b-f))
    i=math.sqrt((e-c)*(e-c)+(f-d)*(f-d))
    j=g+h+i
    k=j/2
    l=math.sqrt(k*(k-h)*(k-i)*(k-g))
    if (g+h)>i and (g+i)>h and (h+i)>g:
        return (l,j)
    else:
        return "不能构成三角形"
if __name__ == "__main__":
    print(func409(-2, 1, -3, 1, 3, 1))
