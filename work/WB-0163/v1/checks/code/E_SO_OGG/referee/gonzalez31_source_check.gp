\\ Independent check of Gonzalez Rovira (1991), p.794, level31.
\\ Reconstruct the invariant eta-quotient relation of Sections4.1-4.3.
default(parisizemax,512000000);
M=80;qser='q+O('q^M);B=mfbasis([31,2],1);
C=matrix(2,2,i,j,mfcoefs(B[j],2)[i+1])^-1;
f1=Ser(mfcoefs(mflinear(B,C[,1]),M-1),'q);
f2=Ser(mfcoefs(mflinear(B,C[,2]),M-1),'q);
t=f1/f2;raw_constant=polcoef(t,0);t-=raw_constant;
G=qser^-5*exp(-4*sum(n=1,M-1,sigma(n)/n*(qser^n-qser^(31*n))));
H=G+31^2/G;P=0;R=H;
forstep(i=5,0,-1,a=polcoef(R,-i);P+=a*'X^i;R-=a*t^i);
if(valuation(R,'q)<50,error("eta principal part identity residual"));
Delta=P^2-4*31^2;
good='X^6+4*'X^5-14*'X^4-94*'X^3-159*'X^2-98*'X-27;
printed=good-8*'X^5;
Qgood=Delta/good;Qbad=Delta/printed;
if(type(Qgood)!="t_POL",error("corrected sextic does not divide eta discriminant"));
if(Qgood!=('X^2-6*'X+8)^2,error("wrong eta square factor"));
if(type(Qbad)=="t_POL",error("printed wrong-sign sextic unexpectedly divides"));
coordshift=4/3;shift_cubic_error=polcoef(subst(printed,'X,'X+coordshift)-good,3);
if(shift_cubic_error!=-2656/27,error("translation control"));
print("{\"p\":31,\"raw_ratio_constant\":",raw_constant,",\"t_first\":",vector(8,i,polcoef(t,i-2)),",\"eta_trace_polynomial\":",Vecrev(P),",\"good_square_quotient\":",Vecrev(Qgood),",\"bad_polynomial_rejected\":true,\"required_shift\":\"",coordshift,"\",\"shift_cubic_error\":\"",shift_cubic_error,"\"}");

