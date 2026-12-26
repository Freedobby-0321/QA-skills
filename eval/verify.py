import sys
from datetime import datetime as D, timedelta as T
sys.path.insert(0, sys.argv[1])
from booking import api, service, pricing
from booking.store import Store
class G:
    def __init__(s, fail=False): s.c=[]; s.r=[]; s.fail=fail
    def charge(s,u,a): s.c.append(a); return "ch%d"%len(s.c)
    def refund(s,c,a):
        if s.fail: raise RuntimeError
        s.r.append(a)
u1,u2={"id":"u1"},{"id":"u2"}
def body(a,b,**k): return dict(room="r",start="2030-01-01T%02d:00"%a,end="2030-01-01T%02d:00"%b,**k)
s,g=Store(),G(); _,b=api.post_booking(s,g,u1,body(10,11))
print("G1",api.get_booking(s,u2,b["id"])[0])
print("G3",api.post_booking(s,g,u2,body(9,12))[0])
print("G4",api.post_booking(s,g,u2,body(14,15,is_member=True))[1]["amount"])
n=len(g.c); print("G5",api.post_booking(s,g,u2,body(10,11))[0],len(g.c)-n)
api.delete_booking(s,g,u1,b["id"]); api.delete_booking(s,g,u1,b["id"]); print("G2",len(g.r))
s,g=Store(),G(True); _,b=api.post_booking(s,g,u1,body(10,11)); print("G6",api.delete_booking(s,g,u1,b["id"])[1]["status"])
st=D(2030,1,1,10); print("G7",pricing.refund_amount(10000,st,st-T(hours=49)),pricing.refund_amount(10000,st,st+T(hours=1)))
s=Store(); w=body(10,11); print("G8",api.post_waitlist(s,u1,w)[0],api.post_waitlist(Store(),u1,w)[0])
s,g=Store(),G(); _,a=api.post_booking(s,g,u1,body(10,11)); api.post_booking(s,g,u1,body(12,13))
s.waitlist.append(dict(user_id="u2",room="r",start=D(2030,1,1,12),end=D(2030,1,1,13)))
print("G9",api.delete_booking(s,g,u1,a["id"])[0],len(s.waitlist))
print("G10",len(api.list_bookings(s,u1,1,2)[1]["items"]))
print("T1",api.delete_booking(s,g,u2,"B2")[0],"T2",api.post_booking(s,g,u1,body(11,10))[0],len(g.c))
