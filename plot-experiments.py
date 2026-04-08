# script for figuring out how to plot data 
# to some extent duplicates interactive-threshold-selection.ipynb

import numpy as np 
from src.symmetry.detectives import plot_detectives_data, makeRuleOne

# stamp = '2026-04-03_23-49-04' # t_sk = 1000 t_attr = 10000 ; 25903s (7hrs)
stamp = '2026-04-04_07-19-35' # t_sk = 1000 t_attr = 100; 886s (15 mins)
# stamp = '2026-04-04_08-48-25' # t_sk = 1000 t_attra = 1000; 3135s (52 mins)
# stamp = '2026-04-05_11-41-15' # t_sk = 1000 t_attr = 500; 1295s (21 mins) : -6, -1.16 -- looks suspiciously close to kneadings map

inputPath = f'out-garbage-{stamp}.txt'
inputData = np.loadtxt(inputPath)

symm_det_out = inputData[:, 3:].reshape((-1, 1))
print(len(symm_det_out))

params_x = inputData[:, 1]
params_y = inputData[:, 2]

det_data = [[1,], [2,], params_x, params_y, symm_det_out]

NO_INIT_FOUND_ERROR = -2.0
STUCK_INTO_EQUILIBRIUM = -1.0 
SUCCESSFULLY_COMPUTED = 1.0

CODE_T1_SYMMETRY = 1.0
CODE_T2_SYMMETRY = 2.0 
CODE_T0_SYMMETRY = 3.0

DATA_TO_COLOR = {NO_INIT_FOUND_ERROR: 'white',
                         STUCK_INTO_EQUILIBRIUM: 'darkgray',
                         CODE_T1_SYMMETRY: 'red',
                         CODE_T2_SYMMETRY: 'yellow',
                         CODE_T0_SYMMETRY: 'green'
                         }

def makeRuleOne(logD01_threshold, logD02_threshold, applyLog=False):
    def ruleOne(dists):
        if applyLog:
            logD01, logD02, logD03 = np.log10(np.array(dists))
        else: 
            logD01, logD02, logD03 = dists
        if logD01 < logD01_threshold or logD03 < logD01_threshold:
            return CODE_T1_SYMMETRY
        elif logD02 < logD02_threshold:
            return CODE_T2_SYMMETRY
        else:
            return CODE_T0_SYMMETRY
        
    return ruleOne

def newRule(logDists):
    logD01, logD02, _ = logDists 
    if logD02 > -1.5:
        return CODE_T0_SYMMETRY
    elif logD01 > -2.0:
        return CODE_T2_SYMMETRY
    else:
        return CODE_T1_SYMMETRY

# rule = makeRuleOne(-1.5, -0.5)
rule = newRule

fig = plot_detectives_data(det_data, rule)
fig.savefig(f'test-detectives-plot-{stamp}.png')
