default(realprecision,60);
E=ellinit([1,-1,1,-1,-14]);
Ds=[-1636,-1412,-1124,901,1292];
for(i=1,#Ds,d=Ds[i]; Et=elltwist(E,d); print([d,ellrank(Et,5)]));
quit;
