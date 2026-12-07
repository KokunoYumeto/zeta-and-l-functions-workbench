\\ Exact normalized newform coefficients, sufficient for every stated tail.
default(parisizemax,1500000000);
default(parisize,150000000);
E=ellinit([0,0,0,-891,-648810]);
if(ellglobalred(E)[1]!=17,error("wrong elliptic conductor"));
write("coefficients17.json",ellan(E,40000));
{
for(i=1,7,
 my(p=[23,29,31,41,47,59,71][i],M=mfinit([p,2],0),EF=mfeigenbasis(M),B=ceil(30*500*sqrt(p)/(2*Pi))+5);
 print("BEGIN COEFFICIENTS ",p," ",B);
 for(j=1,#EF,
   my(f=EF[j],P=mfparams(f)[4],g=poldegree(P),cf=mfcoefs(f,B),name=Str("coefficients_",p,"_",j,".txt"));
   write("newform_fields.tsv",p,"|",j,"|",Vec(P),"|",B);
   for(n=0,B,write(name,vector(g,k,polcoef(lift(cf[n+1]),k-1))));
 );
 print("END COEFFICIENTS ",p)
)
}
print("ALL FOURIER COEFFICIENTS COMPLETE");
quit;
