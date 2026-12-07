Ds=[7, 8, 15, 20, 23, 24, 31, 39, 40, 47, 52, 55, 56, 68, 79, 84, 87, 88, 103, 104, 116, 120, 127, 132, 136, 148, 152];
for(i=1,#Ds,D=Ds[i];write("records/p06_fresh_polclass.txt",[D,Vec(polclass(-D))]));
quit;
