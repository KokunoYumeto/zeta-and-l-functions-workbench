default(realprecision,60);
E=ellinit([0,30,0,289,0]);
Ds=[-1636,-1412,-1124,901,1292];
for(i=1,#Ds,d=core(Ds[i]); Et=ellinit([0,30*d,0,289*d^2,0]); rr=ellrank(Et,5); GG=ellsaturation(Et,rr[4],3); G=GG[1]; nf=nfinit(z^2-d); zz=Mod(z,z^2-d); Q=[G[1]/d,G[2]*zz/d^2]; A=elladd(E,Q,[17,136]); f=(x^2-289)^2-4*A[1]*x*(x^2+30*x+289); fac=nffactor(nf,f); print([Ds[i],d,rr[1..3],G,ellisoncurve(Et,G),A[1],f,fac]));
quit;
