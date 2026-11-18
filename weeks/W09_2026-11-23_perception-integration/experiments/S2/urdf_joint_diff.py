import sys, xml.etree.ElementTree as ET
def joints(p):
    r = ET.parse(p).getroot(); out = {}
    for j in r.findall("joint"):
        o = j.find("origin"); a = j.find("axis"); l = j.find("limit"); par=j.find("parent").get("link"); ch=j.find("child").get("link")
        out[j.get("name")] = dict(type=j.get("type"), parent=par, child=ch,
            xyz=o.get("xyz") if o is not None else None, rpy=o.get("rpy") if o is not None else None,
            axis=a.get("xyz") if a is not None else None,
            lim=(l.get("lower"), l.get("upper")) if l is not None else None,
            mimic=(j.find("mimic").get("joint") if j.find("mimic") is not None else None))
    return out
A, B = joints(sys.argv[1]), joints(sys.argv[2])
print("only in A:", sorted(set(A)-set(B))); print("only in B:", sorted(set(B)-set(A)))
for n in sorted(set(A)&set(B)):
    diffs = {k:(A[n][k],B[n][k]) for k in A[n] if A[n][k]!=B[n][k]}
    print(n, "SAME" if not diffs else diffs)
