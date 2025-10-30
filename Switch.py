a,b,c,d=map(int,input().split())
start=max(a,c)
end=min(b,d)
if start<end:
    ov=end-start
    print(ov)
else:
    print(0)
