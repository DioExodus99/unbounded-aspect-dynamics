"""Follow-up theorem check for closed circular tolerances and recorded pump angles."""
import csv
from decimal import Decimal

from records import ROOT, save
from static import codebook


def conflict_table(grid, tau):
    # For these integer-degree grids, all arc endpoints and centers are integer degrees.
    # Represent every integer degree and every midpoint between them. Each open cell
    # between successive integer angles has constant membership for every closed arc.
    assert 360 % grid == 0
    elements = (1<<720)-1
    masks = []
    for i in range(grid):
        center = 720*i//grid
        masks.append(sum(1<<candidate for candidate in range(720)
                         if min((candidate-center)%720,(center-candidate)%720)<=2*tau))
    intersections = [elements]*(1<<grid)
    highest = 0
    minimal = 0
    for m in range(1,1<<grid):
        bit = m & -m
        intersections[m] = intersections[m^bit] & masks[bit.bit_length()-1]
        if not intersections[m] and all(intersections[m^(1<<j)] for j in range(grid) if m&(1<<j)):
            highest = max(highest,m.bit_count())
            minimal += 1
    return highest, minimal


def run(out):
    results = []
    for tau in (5,30,60,90,120,150,170):
        radius = 180-tau
        bound = 360//radius
        # The angular gap of a regular extremal arrangement is 360/bound.
        # A strict inequality covers the circle with open complements. Removing
        # one of the complements doubles a gap so that it fails to cover.
        assert 360 < 2*radius*bound and 720 >= 2*radius*bound
        highest, minimal = conflict_table(12,tau)
        assert highest<=bound
        if 12%bound==0:
            assert highest==bound
        results.append(dict(tolerance_deg=tau,sharp_continuous_bound=bound,grid_centers=12,
                            nonempty_subsets_checked=4095,grid_minimal_conflicts=minimal,
                            max_observed_on_grid=highest))
    save(out/"fixed_angle_bounds.tsv",results)

    with (ROOT/"results/pump_state/phases.tsv").open() as f:
        data = [(r["phase"],r["angle_deg"],r["endpoint"]) for r in csv.DictReader(f, delimiter="\t")]
    values = [Decimal(v) for _,v,_ in data]
    midpoint = (max(values)+min(values))/2
    span = max(values)-min(values)
    assert span < 90
    output = []
    for tau in (5,10,20,25):
        eps = Decimal(tau)
        # A single chart contains all candidate arcs, so the ordered interval solver is exact.
        assert span+2*eps<180
        codes, _ = codebook(data,eps,False)
        output.append(dict(tolerance_deg=tau,rows=len(values),minimum_angle_codes=len(codes),
                           min_deg=min(values),max_deg=max(values),one_code_center_deg=midpoint,
                           smallest_one_code_radius_deg=span/2))
    save(out/"pump_angle_codes.tsv",output)
