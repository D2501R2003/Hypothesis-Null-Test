from math import sqrt
SM = int(input('Input sample mean: \n'))
Ho = int(input('Input your Hypothetical Mean:\n'))
SD = int(input('Input your population Standard deviation: \n'))
ss = int(input('Input your sample size: \n'))
ss = sqrt(ss)

SE = SD/ss

Zs = abs(float(input('Input your Z score: \n')))

Z = abs((SM-Ho)/SE)
Z = round(Z,2)
if Z > Zs :
    print(Z,'>', Zs, "we reject the null hypothesis")
else:
    print(Z,'<', Zs, "we accept the null hypothesis")