\\ Compare exact Hecke Euler factors against independent finite-field curve
\\ zeta functions. The curve polynomials are read from the explicit input.
default(parisizemax,500000000);
default(parisize,100000000);
{
my(polys=read("curve_polynomials.txt"),adverse=0);
for(i=1,#polys,
 my(p=polys[i][1],F=Pol(polys[i][2]),M=msinit(p,2,1),S=mscuspidal(M),g=msdim(S));
 for(j=1,3,
  my(q=[3,5,7][j],T=mshecke(M,q,S),d=2);while(kronecker(d,q)!=-1,d++);
  for(k=1,2,
   my(a=if(k==1,1,d),sg=kronecker(a,q),CP=hyperellcharpoly(Mod(a,q)*F),n=subst(CP,x,1),hn=matdet((q+1)*matid(g)-sg*T));
   if(n!=hn,error("curve/Hecke discrepancy ",p," ",q));
   write("curve_euler_crosschecks.tsv",p,"|",q,"|",a,"|",Vec(CP),"|",n);
   if(!adverse && n!=matdet((q+1)*matid(g)+sg*T),
    write("gp_adverse_controls.tsv","wrong_twist_sign|REJECT|",p,"|",q,"|",n,"|",matdet((q+1)*matid(g)+sg*T));adverse=1
   )
  )
 )
);
if(!adverse,error("no adverse twist sign control"));
my(M=msinit(17,2,1),S=mscuspidal(M),v=[0]);
for(a=1,52,v+=kronecker(53,a)*mseval(M,S[1],[oo,a/53]));
if(v[1]==0,error("central symbol control"));
write("gp_adverse_controls.tsv","zeroed_central_symbol|REJECT|17|53|",v,"|[0]");
print("INDEPENDENT CURVE EULER CROSSCHECKS AND ADVERSE CONTROLS PASS");
}
quit;
