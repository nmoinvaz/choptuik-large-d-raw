# the D 46 node of solution 5 and its M 49 step, then solution 4's two nodes at M 41
cd ~/Source/out-1326n9
bash nd.sh 5 46 s5d --M=33,41 --nodes=2 --held=
bash ms.sh 5 49 s5_m49 46
bash ms.sh 4 41 s4_m41f 38.9488 45.6005
