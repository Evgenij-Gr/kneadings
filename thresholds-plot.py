# a script to figure out how logs of distances are distributed 
# when the whole map is computed

import numpy as np 
import matplotlib.pyplot as plt 


# entries = [{'stamp': }]

# stamp = '2026-04-03_23-49-04' # t_sk = 1000 t_attr = 10000 ; 25903s (7hrs)
# stamp = '2026-04-04_07-19-35' # t_sk = 1000 t_attr = 100; 886s (15 mins)
stamp = '2026-04-04_08-48-25' # t_sk = 1000 t_attra = 1000; 3135s (52 mins)
# stamp = '2026-04-05_11-41-15' # t_sk = 1000 t_attr = 500; 1295s (21 mins) : -6, -1.16 -- looks suspiciously close to kneadings map

inputPath = f'out-garbage-{stamp}.txt'

inputData = np.loadtxt(inputPath)

errors = inputData[:, 3]
log10_D01= inputData[:, 4]
log10_D02 = inputData[:, 5]
print(f'{len(errors[errors != 1.0]) = }')
print(f'{len(log10_D01[log10_D01 > -0.9]) = }')

plt.scatter(log10_D01, log10_D02, s = 1.0)
plt.plot([-20, 20], [-20, 20], 'k--')
# plt.plot([-20, 20], [-40, 40], 'k--')
# plt.plot([-20, 20], [-60, 60], 'k--')

plt.plot([0, 0], [-20, 20], 'k--')
plt.plot([-20, 20], [0, 0], 'k--')

plt.plot([-20, 20], [-1, -1], 'k--')
plt.plot([-20, 20], [-0.5, -0.5], 'k--')
plt.plot([0, 0], [-20, 20],  'k--')
plt.plot([-1, -1], [-20, 20], 'k--')
plt.plot([-0.5, -0.5], [-20, 20], 'k--')
# plt.plot([-20, 20], [-1.9, -1.9], 'k--')
# plt.plot([-1.25, -1.25], [-20, 20], 'k--')
# plt.axis('equal')

# plt.xlim(min(log10_D01), max(log10_D01))
# plt.ylim(min(log10_D02), max(log10_D02))

plt.xlim([-8, 1])
plt.ylim([-14, 1])

# plt.xlim([-2, 0])
# plt.ylim([-2, 0])

plt.savefig(f'logs-scatter-{stamp}.png')

#########
# interesting entries 
