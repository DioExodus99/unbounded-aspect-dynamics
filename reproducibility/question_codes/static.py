"""Optimal finite codebooks for one scalar reading and optional exact categorical questions."""
from collections import defaultdict
from decimal import Decimal

from records import save


def codebook(records, epsilon, preserve_label):
    groups = defaultdict(list)
    for record, value, label in records:
        center = Decimal(value)
        groups[label if preserve_label else "*"].append((center, record))
    codes, assignments = [], []
    for label, items in sorted(groups.items()):
        last = None
        witnesses = []
        for value, record in sorted(items):
            if last is None or value-epsilon > last:
                last = value+epsilon
                witnesses.append((value-epsilon, last))
                code = len(codes)
                codes.append(dict(code=code, label=label, decoder_value=str(last), witness_record=record))
            error = abs(value-last)
            assert error <= epsilon
            assignments.append((record,code,error))
        assert all(a[1]<b[0] for a,b in zip(witnesses,witnesses[1:]))
    # Check membership again using the exported decoder and the original records.
    original = {key:(Decimal(v),lab) for key,v,lab in records}
    assert len(original) == len(assignments) == len(records)
    for record, code, _ in assignments:
        v, lab = original[record]
        row = codes[code]
        assert abs(v-Decimal(row["decoder_value"])) <= epsilon
        assert not preserve_label or lab==row["label"]
    return codes, assignments


def assess(sheets, out):
    summaries, code_tables, assignments = [], [], []
    for name,(data, tol) in sheets.items():
        for multiplier in (0,1,2):
            eps = Decimal(tol)*multiplier
            for labeled in (False,True):
                codes, pairs = codebook(data, eps, labeled)
                summary = dict(dataset=name, tolerance=str(eps), exact_label=int(labeled),
                               rows=len(data), minimum_codes=len(codes), fixed_bits=(len(codes)-1).bit_length(),
                               max_abs_error=str(max(err for _,_,err in pairs)))
                summaries.append(summary)
                if multiplier == 1:
                    setting = dict(dataset=name, exact_label=int(labeled))
                    code_tables.extend(dict(**setting, **r) for r in codes)
                    assignments.extend(dict(**setting, record=r, code=c, abs_error=str(e)) for r,c,e in pairs)
    save(out/"static_scores.tsv", summaries)
    save(out/"primary_decoders.tsv.gz", code_tables)
    save(out/"primary_assignments.tsv.gz", assignments)
