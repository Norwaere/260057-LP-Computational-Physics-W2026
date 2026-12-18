import numpy as np
from mnp.data import bundle_dir
import yaml
from pathlib import Path

#task 2.1
PATH = bundle_dir()

with open(PATH / "schema" / "columns.yaml", encoding="utf-8") as fh:
    _CONST = yaml.safe_load(fh)["constants"]

##Constants
K_B = _CONST["kB_J_per_K"]
MU_0 = _CONST["mu0_T_m_per_A"]

#note for future ref: do not implement nan check... 
# NaN should propagate by itself, error is also not desired

def core_volume(d):
    """Equation 1, section 3

    Args:
        d (_type_): magnetite or maghemite core diameter d_c

    Raises:
        NotImplementedError: _description_

    Returns:
        Vc (_type_): in m^3
    """
    d_c = d**3
    helper = np.pi /6
    Vc = helper*d_c
    return Vc
def moment(Ms, d):
    """Equation 1, section 3

    Args:
        Ms (_type_): saturation magnetizattion of the material
        d (_type_): _description_

    Returns:
        m (_type_): moment in {A m^2}
    """
    V = core_volume(d)
    m = Ms*V
    return m

def sigma(K, d, T):
    """Equation 2, section 3

    Args:
        K (_type_): _description_
        d (_type_): _description_
        T (_type_): _description_

    Raises:
        NotImplementedError: _description_

    Returns:
        sigma (_type_): _description_
    """
    KV = K * core_volume(d)
    kT = K_B * T
    return KV/kT

def xi_H(Ms, d, H0, T):
    """Equation 3, section 3

    Args:
        Ms (_type_): _description_
        d (_type_): _description_
        H0 (_type_): _description_
        T (_type_): _description_

    Raises:
        NotImplementedError: _description_

    Returns:
        _type_: _description_
        xi_H
    """    
    m = moment(Ms,d)
    num = MU_0*m*H0
    denomnom = K_B*T
    return num/denomnom
def tau_D(Ms, d, T, alpha):
    """Equation 6, section 4
    gamma_c = 1.76 * 10^11 rad s^-1 T^-1

    Args:
        Ms (_type_): _description_
        d (_type_): _description_
        T (_type_): _description_
        alpha (_type_): _description_

    Raises:
        NotImplementedError: _description_

    Returns:
        tau_D (_type_): in s
    """    
    m = moment(Ms,d)
    gamma_c = 1.76*(10**11)
    num = m(1+(alpha**2))
    denomnom = 2*alpha*gamma_c
    return num/denomnom
def tau_N(Ms, K, d, T, alpha):
    """Equation 8, section 4

    Args:
        Ms (_type_): _description_
        K (_type_): _description_
        d (_type_): _description_
        T (_type_): _description_
        alpha (_type_): _description_

    Raises:
        NotImplementedError: _description_

    Returns:
        _type_: _description_
        tau_N in s
    """    
    tau = tau_D(Ms, d, T, alpha)
    
    sig = sigma(K, d, T)#**(-3/2)
    mod = sig/(tau*(np.exp(sig)-1))
    flat = 2**(-sig)
    num = 2*sig(3/2)
    denomnom = np.sqrt(np.pi)(1+sig)
    res = flat + num/denomnom    
    return mod * res

def tau_B(eta, dh, T):
    """Equation 9, section 4

    Args:
        eta (_type_): _description_
        dh (_type_): _description_
        T (_type_): _description_

    Raises:
        NotImplementedError: _description_

    Returns:
        tau_B (_type_): in s
    """
    nom = 3 * eta * core_volume(dh)
    denomnom = K_B*T
    return nom/denomnom

def ilp(sar, H0, f) :
    """Equation 18, section 5.2

    Args:
        sar (_type_): _description_
        H0 (_type_): _description_
        f (_type_): _description_

    Raises:
        NotImplementedError: _description_

    Returns:
        _type_: _description_
        ILP in H m^2/kg
    """
    denomnom = (H0**2) * f
    return sar/denomnom

def chi_L(phi, Ms, d, T):
    """Equation 24, section 6.3

    Args:
        phi (_type_): _description_
        Ms (_type_): _description_
        d (_type_): _description_
        T (_type_): _description_

    Returns:
        _type_: _description_
        chi_L
    """
    m = moment(Ms,d)
    nom = MU_0*(m**2)
    denomnom = 4 * np.pi * d * K_B * T
    return 8*(nom/denomnom)*phi

def chi_L_alt(phi, Ms, d, T):
    """Equation 24, section 6.3

    Args:
        phi (_type_): _description_
        Ms (_type_): _description_
        d (_type_): _description_
        T (_type_): _description_

    Returns:
        _type_: _description_
        chi_L
    """
    m = moment(Ms,d)
    V_c = core_volume(d)
    vol_fraction = phi*(Ms**2)*V_c
    nom = MU_0*vol_fraction
    denomnom = 3 * K_B * T
    return nom/denomnom