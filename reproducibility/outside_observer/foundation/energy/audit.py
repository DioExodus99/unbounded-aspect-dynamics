"""Audit UAD 8640–9407 and compute a synthetic power balance. Python 3.10+, no packages."""
import csv
from hashlib import sha256
from itertools import product
from math import acos, degrees, isclose, log, sqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'inputs' / 'energy.tsv'
HASH = 'c9cd7d0b1636ffd2d88c814423c4c4a007d391de0a033341fd3cfc4f6aa6e5eb'
R = 8.31446261815324  # J/(mol K)
F = 96485.33212       # C/mol
GRID = list(product([4,8,12,16], [8,16,32,48], [-90,-70,-50,-30],
                    [0,40,50,60], [293.15,303.15,310.15]))

def check(ok, context):
    if not ok:
        raise ValueError(f'Failed check: {context}')

def same(a, b):
    check(isclose(float(a), float(b), rel_tol=1e-10, abs_tol=1e-9), (a, b))

def save(name, rows):
    with (HERE / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        w.writeheader()
        for row in rows:
            w.writerow({k: format(x,'.12g') if isinstance(x,float) else x for k,x in row.items()})

def audit():
    check(sha256(SOURCE.read_bytes()).hexdigest() == HASH, 'input SHA-256')
    with SOURCE.open(encoding='utf-8', newline='') as f:
        records = list(csv.DictReader(f, delimiter='\t'))
    check(len(records) == len(GRID) == 768, 'all input rows')
    output = []
    for phase, (rec, axes) in enumerate(zip(records, GRID), start=8640):
        check(int(rec['phase']) == phase, 'phase continuity')
        check(tuple(float(rec[k]) for k in ['na_ratio','k_ratio','vm_mV','ATP_kJ_mol','T_K']) == axes, phase)
        na, k, mv, atp, T = axes
        vm = mv / 1000
        # Independent computation via Nernst potentials, inside minus outside.
        e_na = R*T/F * log(na)
        e_k = R*T/F * log(1/k)
        dn = F*(e_na - vm)/1000  # free energy released by passive Na inward, kJ/mol
        dk = F*(vm - e_k)/1000   # free energy released by passive K outward, kJ/mol
        load = 3*dn + 2*dk
        a, b, e = 3*R*T*log(na)/1000, 2*R*T*log(k)/1000, -F*vm/1000
        same(a+b+e, load)
        margin = atp - load
        parts = (a, b, e)
        for label, val in zip(['sodium_work','potassium_work','electrical_work'], parts):
            same(rec[label], val)
        for label, val in zip(['root_sodium','root_potassium','root_electric'], parts):
            same(rec[label], sqrt(val/load))
        same(rec['angle_from_electric_deg'], degrees(acos(sqrt(e/load))))
        same(rec['total_work'], load)
        same(rec['margin'], margin)
        check(int(rec['forward_feasible']) == int(margin>0), phase)
        output.append(dict(phase=phase, enNa_mV=e_na*1000, enK_mV=e_k*1000,
            Na_in_drop_kJ_mol=dn, K_out_drop_kJ_mol=dk, cycle_load_kJ_mol=load,
            ATP_margin_kJ_mol=margin, forward_allowed=int(margin>0),
            Na_in_downhill=int(dn>0), K_out_downhill=int(dk>0),
            all_three_downhill=int(margin>0 and dn>0 and dk>0)))
    summary = []
    for allowed, outward in product([1,0], repeat=2):
        subset = [r for r in output if (r['forward_allowed'],r['K_out_downhill']) == (allowed,outward)]
        summary.append(dict(forward_allowed=allowed, K_out_downhill=outward, count=len(subset)))
    check([r['count'] for r in summary]==[398,109,210,51], 'joint table')
    check(all(r['Na_in_downhill'] and abs(r['K_out_drop_kJ_mol'])>1e-8 for r in output), 'strict signs')
    save('conditions.csv', output)
    save('summary.csv', summary)
    return output[9140-8640]

def examples(r):
    check(r['phase']==9140 and r['all_three_downhill'], 'example')
    dn, dk, load, margin = (r[k] for k in ['Na_in_drop_kJ_mol','K_out_drop_kJ_mol',
                                         'cycle_load_kJ_mol','ATP_margin_kJ_mol'])
    rows = []
    for c in (8,13):
        a, b = 9, 4  # fmol/s net Na outward and K inward
        n, k = 3*c-a, 2*c-b
        check(n>0 and k>0, 'passive directions')
        # (fmol/s)*(kJ/mol) = 1e-15*1e3 W = 1 pW
        source = c*50
        gross = c*load
        pump_loss = c*margin
        leak_loss = n*dn + k*dk
        retained = a*dn + b*dk
        same(source, gross+pump_loss)
        same(gross, retained+leak_loss)
        same(source, retained+leak_loss+pump_loss)
        net_i = (a-b)*1e-15*F*1e12
        pump_i = c*1e-15*F*1e12
        same(net_i, pump_i+(k-n)*F/1000)
        rows.append(dict(phase=9140, cycles_fmol_s=c, Na_net_out_fmol_s=a, K_net_in_fmol_s=b,
                         Na_leak_in_fmol_s=n, K_leak_out_fmol_s=k, pump_only_out_pA=pump_i,
                         net_out_pA=net_i, ATP_input_pW=source, gross_pump_transport_pW=gross,
                         pump_margin_pW=pump_loss, Na_leak_drop_pW=n*dn, K_leak_drop_pW=k*dk,
                         total_leak_drop_pW=leak_loss, net_transport_pW=retained,
                         total_loss_pW=pump_loss+leak_loss))
    for key in ['net_out_pA','net_transport_pW']:
        same(rows[0][key],rows[1][key])
    same(rows[1]['total_loss_pW']-rows[0]['total_loss_pW'],250)
    save('power.csv', rows)

if __name__ == '__main__':
    examples(audit())
    print('Verified 768 archive rows, 507 forward margins, 398 joint signs and both power balances.')
