from mnp.physics import *
import numpy as np
import matplotlib.pyplot as plt
from mnp.data import bundle_dir
import yaml
import pytest


PATH = bundle_dir()

with open(PATH / "schema" / "columns.yaml", encoding="utf-8") as fh:
    _CONST = yaml.safe_load(fh)["constants"]

##Constants
K_B = _CONST["kB_J_per_K"]
MU_0 = _CONST["mu0_T_m_per_A"]
#Example Values:
K = 1
d = 1
T = 300
Ms = 1
H0 = 1
alpha = 1
f = 1


#tests

#test that checks array in, array out rule

#test that checks if chi_L and chi_L_alt are identical? maybe not

#scaling
def scaling_sigma_d():
    d = np.linspace(0,10,100)
    y = sigma(K,d,T)
    plt.plot(y,d,label="sigma")
    plt.plot(d**3,d,label="ref(d^3)")
    plt.legend()
    plt.show()
    
def scaling_sigma_T():
    T = np.linspace(0,10,100)
    y = sigma(K,d,T)
    plt.plot(y,T,label="sigma")
    plt.plot(1/T,T,label="ref(1/T)")
    plt.legend()
    plt.show()
    

def scaling_xi_H_H0():
    H0 = np.linspace(0,10,100)
    y = xi_H(Ms,d,H0,T)
    plt.plot(y,H0,label="xi_H")
    plt.plot(H0,H0,label="ref(H0)")
    plt.legend()
    plt.show()

def scaling_tau_B_eta():
    eta = np.linspace(0,10,100)
    y = tau_B(eta,d,T)
    plt.plot(y,eta,label="tau_B")
    plt.plot(eta,eta,label="ref(eta)")
    plt.legend()
    plt.show()

#limit of equ. 8 -> check if tau_N tends to tau_D for sigma towards 0... plot
#sigma goes towards 0 when K goes towards 0, no other part in tau_N or tau_D uses K
def limit_tau_N_tau_D():
    K = np.linspace(0,10,100)
    sig = sigma(K,d,T)
    tauN = tau_N(Ms,K,d,T,alpha)
    tauD = tau_D(Ms,d,T,alpha)
    plt.plot(tau_N,sig,label="tau_N")
    plt.plot(tau_D,sig,label="tau_D")
    plt.legend()
    plt.show()
    
def gap_tau_N_tau_D():
    K = np.linspace(0,10,100)
    sig = sigma(K,d,T)
    tauN = tau_N(Ms,K,d,T,alpha)
    tauD = tau_D(Ms,d,T,alpha)
    plt.plot(tau_N-tau_D,sig,label="gap")
    plt.legend()
    plt.show()
    


#empty in, empty out

def core_vol_empty():
    h = core_volume(np.nan)
    print("core vol:", h.isnan())

def ilp_empty():
    sar = np.nan 
    h = ilp(sar,H0,f)
    print("ILP:",h.isnan())

def chi_L_empty():
    h = chi_L(np.nan,Ms,d,T)
    print("chi_L:", h.isnan())

# scaling_sigma_d()
# scaling_sigma_T()
# scaling_xi_H_H0()
# scaling_tau_B_eta()
