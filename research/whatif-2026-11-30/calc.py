import math
BILL_L,BILL_W,BILL_T,BILL_G=0.155956,0.066294,0.0001092,1.0   # BEP: 6.14x2.61 in, 0.0043 in, ~1 g
bv=BILL_L*BILL_W*BILL_T  # m3
coin={'penny':(0.01905,0.00152,2.5,0.01),'nickel':(0.02121,0.00195,5.0,0.05),'dime':(0.01791,0.00135,2.268,0.10),'quarter':(0.02426,0.00175,5.67,0.25),'dollar':(0.02649,0.002,8.1,1.0)}
PACK=0.64
def coins_per_m3(c): d,t,g,v=coin[c]; return PACK/(math.pi*(d/2)**2*t)
def bills_in(vol): return vol/bv
f=lambda x:f"{x:,.0f}"
print('bill vol cm3',bv*1e6,'bills/m3',f(1/bv))
# 1 Earth line $1 vs Empire State $100
earth=40075e3/BILL_L; esb=381/BILL_T
print('1 earth line $',f(earth),'t',earth/1e6,'| ESB stack $100 $',f(esb*100),'t',esb/1e6, '| earth $2', f(earth*2))
# 2 Everest pennies vs giraffe $100
ev=8849/0.00152; gi=5.5/BILL_T
print('2 everest pennies $',f(ev*0.01),'kg',f(ev*2.5/1000),'| giraffe $',f(gi*100),'kg',f(gi/1000),'| everest quarters $',f(8849/0.00175*0.25),'| everest $1 coins $',f(8849/0.002),'| everest $1 bills $',f(8849/BILL_T))
# 3 field-long line $100 vs your-height stack
line=91.44/BILL_L; st=1.75/BILL_T; kid=1.37/BILL_T
print('3 line $',f(line*100),'stack adult $',f(st*100),'kid $',f(kid*100),'line length to tie (km)',st*BILL_L/1000)
# 4 1m cube $1 vs stack
print('4 cube $',f(bills_in(1)),'kg',f(bills_in(1)/1000))
# 5 Statue of Liberty 93m $1 vs grocery bag 12x7x17in
sol=93/BILL_T; bag=(12*7*17)*1.6387e-5
print('5 SoL $',f(sol),'kg',f(sol/1000),'| bag L',bag*1000,'$',f(bills_in(bag)*100),'kg',bills_in(bag)/1000, '| SoL $5', f(sol*5))
# 6 dump truck 13.6 t pennies vs lunchbox 4 L
p=13600/0.0025; print('6 truck pennies $',f(p*0.01),'vol m3 needed',p/coins_per_m3('penny'),'| lunchbox $',f(bills_in(0.004)*100))
# 7 50 lb quarters vs 1 lb $100
print('7 quarters $',f(22680/5.67*0.25),'| $100s $',f(453.6*100),'| 50lb $1 coins $',f(22680/8.1),'| 50lb $1 bills',f(22680),'| 50 lb $5',f(22680*5))
# 8 backyard pool 15x30x4.5 ft $1 vs minivan 150 ft3 $100, payload 680 kg
pool=15*30*4.5*0.0283168; van=150*0.0283168
print('8 pool m3',pool,'$',f(bills_in(pool)),'t',bills_in(pool)/1e6,'| van $',f(bills_in(van)*100),'t',bills_in(van)/1e6,'| payload-limited $',f(680*100))
# 9 penny per second alive
for a in (9,12,40): print('9 age',a,'$',f(a*365.25*86400*0.01))
print('9 tie age yrs',1e8/(365.25*86400))
# 10 lifetime steps vs $1/mile to Moon/Sun
for s in (2000,4000,5000): print('10 steps/day',s,'lifetime 79y',f(s*365.25*79))
# 11 earth orbit 29.78 km/s for 2h
mi=29.78*7200/1.609344; print('11 miles',f(mi))
# 13 rice 50 lb
for g in (0.015,0.02,0.025,0.03): print('13 grain g',g,'grains',f(22680/g))
# 14 gallon drops 0.05 mL
print('14 drops $',3785.41/0.05*0.01,'tie L',50000*0.05/1000)
# 15 chunk
print('15 chunk',16*16*384)
# 16 robux devex
print('16 10k robux cash $',10000*0.0035,'tie robux',100/0.0035)
# 17 pizza
a=lambda d:math.pi*(d/2)**2
print('17 18in',a(18),'2x12',2*a(12),'2x13',2*a(13),'14',a(14),'16',a(16))
# 19 +50/-50
print('19 10 rounds $',100*(1.5*0.5)**10,'52 weeks',100*0.75**52)
# 20 1..n
print('20 sum365',365*366//2,'tie n',next(n for n in range(1,400) if n*(n+1)/2>=50000))
# 21 $1/min 10y
print('21',f(10*525960),'tie years',5e6/525960)
# 22 penny per person 8.2B
print('22 $',f(8.2e9*0.01),'t',8.2e9*2.5/1e6)
# 23 ants 2e16
print('23 $T',2e16*0.01/1e12)
# 25 billion pennies
print('25 $',f(1e9*0.01),'t',1e9*2.5/1e6)
# 26 picking pennies 1/s
print('26 $/h',3600*0.01)
# 27 jar nickels vs dimes per liter
for c in coin: print('27',c,'$ per liter',round(coins_per_m3(c)/1000*coin[c][3],2),'$/kg',round(coin[c][3]/coin[c][2]*1000,2))
# 28 king bed single layer $1 vs sock 0.5 L $100
print('28 bed $',f(1.93*2.03/(BILL_L*BILL_W)),'| sock $',f(bills_in(0.0005)*100))
# 29 lego world map
print('29',11695)
# 30 heartbeats year
print('30',f(80*525600))
assert earth*1 < esb*100 and ev*0.01 < gi*100 and bills_in(1) < st*100
