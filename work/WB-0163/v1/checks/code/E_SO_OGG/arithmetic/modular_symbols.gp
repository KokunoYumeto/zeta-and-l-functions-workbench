\\ Exact modular-symbol reconstruction. Run from a directory containing
\\ local17.txt and discriminants500.txt made by exact_arithmetic.py.
\\ GP output files contain complete per-discriminant certificates.
default(parisizemax,1500000000);
default(parisize,150000000);

spanrank(v,T)={my(g=#v,R=matrix(g,g));for(i=1,g,R[i,]=v;v=v*T);matrank(R)};
polyat(P,T)={my(c=Vecrev(P),g=matsize(T)[1],R=matrix(g,g));forstep(i=#c,1,-1,R=R*T+c[i]*matid(g));R};

audit_twists()={
  my(Ds500=read("discriminants500.txt"), Ds17=read("local17.txt"));
  for(ii=1,8,
    my(p=[17,23,29,31,41,47,59,71][ii], Ds=if(p==17,Ds17,Ds500), Ms=vector(2), Ss=vector(2), Ts=vector(2), Hs=Map());
    print("BEGIN TWISTS ",p); 
    for(si=1,2,
      my(s=2*si-3,M=msinit(p,2,s),S=mscuspidal(M),T=mshecke(M,2,S),CP=charpoly(T));
      if(poldegree(gcd(CP,deriv(CP)))!=0,error("nonsquarefree T2"));
      Ms[si]=M;Ss[si]=S;Ts[si]=T;
      write("symbol_spaces.txt",p,"|",s,"|",Vec(CP),"|",T,"|",msatkinlehner(M,p,S));
    );
    forprime(q=3,43,if(q!=p,mapput(Hs,q,mshecke(Ms[2],q,Ss[2]))));
    for(j=1,#Ds,
      my(D=Ds[j],si=if(D<0,1,2),M=Ms[si],S=Ss[si],T=Ts[si],g=matsize(T)[1],v=vector(g));
      if(D==1,v=mseval(M,S[1],[oo,0]),
        for(a=1,abs(D)-1,my(ch=kronecker(D,a));if(ch,v+=ch*mseval(M,S[1],[oo,a/abs(D)])))
      );
      my(r=spanrank(v,T),sg=if(D%p,kronecker(D,-p),-sign(D)),rA=-1,rB=-1);
      if(p==71,rA=spanrank(v*polyat(x^3-5*x+3,T),T);rB=spanrank(v*polyat(x^3+x^2-4*x-3,T),T));
      write("central_symbols.tsv",p,"|",D,"|",r,"|",sg,"|",v,"|",rA,"|",rB);
      if(p!=17 && D!=1 && r==g,
        my(bound=0,steps=List());
        forprime(q=3,43,
          if(p*D%q!=0,
            my(order=matdet((q+1)*matid(g)-kronecker(D,q)*mapget(Hs,q)));
            bound=gcd(bound,order);listput(steps,[q,order,bound]);if(bound>=1 && bound<=g,break)
          )
        );
        if(bound<1 || bound>g,error("torsion gcd failed ",p," ",D," ",bound));
        write("higher_torsion.tsv",p,"|",D,"|",bound,"|",Vec(steps))
      );
    );
    print("END TWISTS ",p);
  );
};

audit_winding()={
  forprime(p=2,97,
    my(M=msinit(p,2,1),S=mscuspidal(M),g=msdim(S));
    if(g==0,write("winding.tsv",p,"|0|0|0");next);
    my(v=mseval(M,S[1],[oo,0]),R=Mat(v),Hs=List(),dim=-1);
    for(i=1,4,my(q=[2,3,5,7][i]);if(q!=p,listput(Hs,mshecke(M,q,S))));
    while(matrank(R)>dim,
      dim=matrank(R);R=mattranspose(matimage(mattranspose(R)));
      my(A=R);for(i=1,#Hs,A=matconcat([A;R*Hs[i]]));R=A
    );
    my(W=msatkinlehner(M,p,S),forced=(g+trace(W))/2);
    if(g-dim!=forced,error("winding discrepancy ",p));
    write("winding.tsv",p,"|",g,"|",dim,"|",forced)
  );
  print("WINDING PASS");
};

audit_conics()={
  my(Ds=read("discriminants500.txt"));
  for(i=1,5,
    my(p=[2,3,5,7,13][i],c=p^(12/(p-1)));
    for(j=1,#Ds,
      my(D=Ds[j],d=if(D%4,D,D/4),G=matdiagonal([1,-d,-4*c]),v=qfsolve(G));
      if(type(v)=="t_COL",
        if(v~*G*v!=0,error("conic point failure"));
        my(k=1);while(v[k]==0,k++);
        my(inds=select(a->a!=k,[1,2,3]),u=matid(3)[,inds[1]],w=matid(3)[,inds[2]],A=matrix(3,3));
        A[,1]=(u~*G*u)*v-2*(v~*G*u)*u;
        A[,2]=2*(u~*G*w)*v-2*(v~*G*u)*w-2*(v~*G*w)*u;
        A[,3]=(w~*G*w)*v-2*(v~*G*w)*w;
        if(matrank(A)!=3,error("parametrization rank"));
        my(par=A*[x^2,x,1]~);if(par~*G*par!=0,error("parametrization identity"));
        write("conic_parametrizations.tsv",p,"|",D,"|",Vec(v),"|",A)
      ,
        write("conic_obstructions.tsv",p,"|",D,"|",v)
      )
    )
  );
  print("CONICS PASS");
};
audit_winding();
audit_conics();
audit_twists();
print("ALL EXACT MODULAR SYMBOL AND CONIC COMPUTATIONS COMPLETE");
quit;
