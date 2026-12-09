"""Geometric certificates for the equal-radius extension on the unit two-sphere."""
from itertools import combinations
import math
import numpy as np
from scipy.spatial import ConvexHull
from records import save


def candidate_quality(points):
    # For a positive feasible cap an optimal supporting face uses 1, 2, or 3 sites.
    candidates = list(points)
    candidates.extend(p+q for p,q in combinations(points,2))
    for p,q,r in combinations(points,3):
        normal = np.cross(p-q, p-r)
        candidates.extend((normal,-normal))
    arr = np.array(candidates)
    arr = arr[np.linalg.norm(arr,axis=1)>1e-12]
    arr = arr/np.linalg.norm(arr,axis=1)[:,None]
    return np.max(np.min(arr@points.T,axis=1))


def run(out):
    tetra = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/math.sqrt(3)
    assert np.max(abs(tetra.sum(0)))<1e-12
    for vertex in range(4):
        tri = np.delete(tetra,vertex,axis=0)
        assert np.allclose(tri @ -tetra[vertex],1/3)
        assert abs(candidate_quality(tri)-1/3)<1e-12
    axes = np.vstack((np.eye(3),-np.eye(3)))
    for i,p in enumerate(axes):
        assert min(np.delete(axes,i,axis=0)@(-p))==0 and p@(-p)==-1
    rng = np.random.default_rng(19171)
    rows = []
    for tau in (5.,60.,70.,71.,80.,89.):
        a = math.cos(math.radians(tau))
        limit = 3 if a>1/3 else 4
        successes = failures = 0
        for i in range(48):
            points = rng.normal(size=(7,3))
            if i%2:
                points[:,2] += 3
            points /= np.linalg.norm(points,axis=1)[:,None]
            full = candidate_quality(points)>=a
            local = all(candidate_quality(np.array(subset))>=a for subset in combinations(points,limit))
            assert full==local
            successes += full
            failures += not full
            # If the origin is inside the hull, no radius strictly smaller than 90° is feasible.
            if np.max(ConvexHull(points).equations[:,-1]) < -1e-10:
                assert not full
        rows.append(dict(tolerance_deg=tau,test="small_cap_seeded",parameter=limit,
                         feasible=int(successes),infeasible=int(failures)))
    rows.append(dict(tolerance_deg=math.degrees(math.acos(1/3)),test="tetrahedron_at_boundary",
                     parameter=4, feasible=4,infeasible=1))
    rows.append(dict(tolerance_deg=90,test="axes_at_hemisphere",parameter=6,feasible=6,infeasible=1))
    save(out/"sphere_checks.tsv",rows)
    rings = []
    r = math.radians(60)
    for delta in (2.,1.,.1,.01,.001):
        latitude = r-math.radians(delta)
        halfwidth = math.acos(math.cos(r)/math.cos(latitude))
        lower = math.ceil(math.pi/halfwidth)
        n = lower+1
        # In each hemisphere the nearest ring center has dot product at least
        # sin(t)*sin(latitude)+cos(t)*cos(latitude)*cos(pi/n). Its minimum
        # over t in [0,pi/2] is attained at an endpoint by concavity.
        margin = min(math.sin(latitude), math.cos(latitude)*math.cos(math.pi/n))-math.cos(r)
        assert margin>0 and lower>1
        rings.append(dict(tolerance_deg=120,offset_deg=delta,open_complement_radius_deg=60,
                          rings=2,sites_per_ring=n,largest_equator_arc_deg=math.degrees(2*halfwidth),
                          minimum_required_in_any_subcover=lower,coverage_dot_margin=margin))
    save(out/"sphere_large_witnesses.tsv",rings)
