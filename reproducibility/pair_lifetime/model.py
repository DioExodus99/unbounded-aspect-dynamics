"""Common spectral inversion and two rate-profile fits. Time in ns, frequency in GHz."""
import numpy as np
from scipy.optimize import brentq, minimize_scalar

FREQ = np.geomspace(.95,89.,48)
TAU_GRID = np.geomspace(.002,10.,321)
CONDUCTOR = 1/FREQ


def loss_shape(tau):
    u = 2*np.pi*np.asarray(tau)[...,None]*FREQ
    return u/(1+u*u)


GRID_SHAPES = loss_shape(TAU_GRID)


def fit_spectrum(observed):
    # Profile out two amplitudes using the interior least-squares solution and
    # the two nonnegative axes. Relative weights depend only on the observed data.
    wt = 1/np.maximum(abs(observed),.05)
    y, c = wt*observed, wt*CONDUCTOR
    cc, cy = c@c, c@y

    def profile(shapes, amplitudes=False):
        d = np.atleast_2d(shapes)*wt
        dd = np.sum(d*d,axis=1)
        dc, dy = d@c, d@y
        det = dd*cc-dc*dc
        a,b = (dy*cc-cy*dc)/det,(cy*dd-dy*dc)/det
        a_only = np.maximum(dy/dd,0)
        b_only = max(cy/cc,0)
        prefer_a = a_only*dy >= b_only*cy
        inside = (a>=0)&(b>=0)
        a = np.where(inside,a,np.where(prefer_a,a_only,0))
        b = np.where(inside,b,np.where(prefer_a,0,b_only))
        resid = a[:,None]*d+b[:,None]*c-y
        values = np.sum(resid*resid,axis=1)
        return (values,a,b) if amplitudes else values

    best = int(np.argmin(profile(GRID_SHAPES)))
    tau = TAU_GRID[best]
    if 0<best<len(TAU_GRID)-1:
        lower,upper = np.log(TAU_GRID[[best-1,best+1]])
        result = minimize_scalar(lambda logtau:profile(loss_shape(np.exp(logtau)))[0],
                                 bounds=(lower,upper),method="bounded",options={"xatol":1e-12})
        tau = np.exp(result.x)
    _,a,b = profile(loss_shape(tau),True)
    bad = best in (0,len(TAU_GRID)-1) or a[0] <= 1e-8
    return tau,float(a[0]),float(b[0]),bool(bad)


def rate_fit(x,rates,K,geometry):
    # p_j=(1+g*z_j)/n. Preserve total rate separately from profile direction.
    span = np.ptp(x)
    mean_x,mean_rate = x.mean(),rates.mean()
    z = (x-mean_x)/span
    n = len(rates)
    p = rates/rates.sum()
    upper = span/(mean_x+1/K)
    if geometry=="ordinary":
        g = float(np.clip((n*p-1)@z/(z@z),0,upper))
    elif geometry=="sphere":
        def derivative(g):
            return (np.sqrt(p)*z)@(1/np.sqrt(1+g*z))
        if derivative(0)<=0:
            g=0.
        elif derivative(upper)>=0:
            g=upper
        else:
            g=brentq(derivative,0,upper,xtol=1e-14)
    else:
        raise ValueError(geometry)
    slope=g*mean_rate/span
    intercept=mean_rate-slope*mean_x
    return dict(lifetime_ns=K/slope if slope>0 else np.inf,
                kon=slope, intercept=intercept, rotation_rate=intercept-slope/K,
                shape_g=g,rate_sum=rates.sum(),boundary=g<1e-10 or upper-g<1e-10)


def dual_point(rate_sum,g,n):
    # DNE with mean rate measured in units of 1/ns and dimensionless profile slope g.
    a,b=rate_sum/n,g
    s=a*a+b*b
    return np.array([2*a,2*b,s-1])/(1+s)
