default(nbthreads,1);
ps=[11,17,19,23,29,31,41,47,59,71];
for(j=1,#ps,p=ps[j];M=mfinit([p,2],1);B=mfbasis(M);write("records/p06_fresh_regenerated_basis.txt",[p,vector(#B,i,mfcoefs(B[i],1500)),Vec(charpoly(mfheckemat(M,2)))]);print("basis ",p));
write("records/p06_fresh_regenerated_coefficients.txt",ellan(ellinit([1,-1,1,-1,-14]),120000));
Ds=[7,8,15,20,23,24,31,39,40,47,52,55,56,68,79,84,87,88,103,104,116,120,127,132,136,148,152];
for(i=1,#Ds,D=Ds[i];write("records/p06_fresh_regenerated_polclass.txt",[D,Vec(polclass(-D))]));
print("exact input regeneration complete");
quit;
