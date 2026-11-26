"""Finite conformance construction; no participant data or biological calibration.
Run: python open_knowledge_verify.py [output.json]
Capacity is exact within each stipulated world, not merely a measured lower bound.
Process is an independently supplied, preapproved process criterion, not a
complete human engagement trajectory. Qualification flags are stipulated inputs.
The consistency gate is separate from the inherited operational grade vocabulary.
"""
import itertools as it
import json
import sys
from collections import Counter, defaultdict

KEYS = ('capacity', 'demand', 'process', 'assistance', 'mechanism')
S = tuple(it.product((1, 2, 3), (1, 2, 3), (0, 1), (0, 1), (0, 1)))
QUERIES = ('coverage', 'process', 'completion', 'mechanism')

def require(condition):
    if not condition:
        raise AssertionError('Finite conformance check failed')

def value(s, key):
    return min(s[0] + s[3], s[1]) if key == 'outcome' else s[KEYS.index(key)]

def truth(s, query):
    c, d, a, h, m = s
    return {'coverage': c >= d, 'process': a == 1,
            'completion': c + h >= d, 'mechanism': m == 1}[query]

def qualify(e, accepted=None):
    if set(e) - set(KEYS + ('outcome',)):
        raise ValueError('Undeclared evidence key')
    accepted = set(e) if accepted is None else set(accepted)
    if not accepted <= e.keys():
        raise ValueError('Qualification refers to absent evidence')
    if any(type(v) is not int for k, v in e.items() if k in accepted):
        raise TypeError('Qualified values must be integers in this construction')
    return {k: v for k, v in e.items() if k in accepted}

def compatible(e, universe=S, accepted=None):
    active = qualify(e, accepted)
    return [s for s in universe if all(value(s, k) == v for k, v in active.items())]

def classify(values):
    values = list(values)
    if not all(type(v) is bool for v in values):
        raise TypeError('Boolean target required')
    values = set(values)
    return ('CONFLICT' if not values else 'SUPPORTED_TRUE' if values == {True} else
            'SUPPORTED_FALSE' if values == {False} else 'UNRESOLVED')

def reference(e, query, universe=S, accepted=None):
    if query not in QUERIES:
        raise ValueError('Undeclared query')
    return classify(truth(s, query) for s in compatible(e, universe, accepted))

def generic(e, query, universe=S):
    # Alternate direct constraints with exactly the same admissible worlds.
    active, allowed, answers = qualify(e), set(universe), []
    domains = [sorted({s[i] for s in universe}) for i in range(5)]
    for c, d, a, h, m in it.product(*domains):
        if (c, d, a, h, m) not in allowed:
            continue
        row = dict(zip(KEYS, (c, d, a, h, m)), outcome=min(c + h, d))
        if all(row[k] == v for k, v in active.items()):
            answers.append((c >= d, a == 1, c + h >= d, m == 1)[QUERIES.index(query)])
    return ('CONFLICT' if not answers else 'SUPPORTED_TRUE' if all(answers) else
            'SUPPORTED_FALSE' if not any(answers) else 'UNRESOLVED')

def operational(e, accepted=None, universe=S):
    active = qualify(e, accepted)
    gate = 'COMPATIBLE' if compatible(active, universe) else 'CONFLICT'
    cap = ('NO_EVIDENCE' if gate == 'CONFLICT' or
           not {'capacity', 'demand'} <= active.keys() else
           'NORMAL' if active['capacity'] >= active['demand'] else 'PROBLEM')
    eng = ('NO_EVIDENCE' if cap == 'NO_EVIDENCE' or 'process' not in active else
           'NORMAL' if active['process'] == 1 else 'PROBLEM')
    return dict(gate=gate, capacity=cap, engagement=eng,
                observed_outcome=active.get('outcome'),
                mechanism_identity=active.get('mechanism'))

# @ references an output dependency or qualification/model metadata.
deps = {'gate': set(KEYS + ('outcome', '@qualification', '@model')),
        'capacity': {'capacity', 'demand', '@qualification', '@gate'},
        'engagement': {'process', '@qualification', '@capacity', '@gate'},
        'observed_outcome': {'outcome', '@qualification'},
        'mechanism_identity': {'mechanism', '@qualification'}}

def closure(key):
    out = set()
    for item in deps[key]:
        out |= closure(item[1:]) if item.startswith('@') and item[1:] in deps else {item}
    return out

counts, unique, disagreements, retention_errors = Counter(), set(), 0, 0
for s in S:
    for mask in range(32):
        e = {k: s[i] for i, k in enumerate(KEYS) if mask & (1 << i)}
        e['outcome'] = value(s, 'outcome')
        unique.add(tuple(sorted(e.items())))
        for q in QUERIES:
            verdict = reference(e, q)
            disagreements += verdict != generic(e, q)
            retention_errors += (verdict in ('SUPPORTED_TRUE', 'SUPPORTED_FALSE') and
                                 (verdict == 'SUPPORTED_TRUE') != truth(s, q))
            counts[verdict] += 1
require(disagreements == retention_errors == 0)
def joint_projection(s):
    # Fixed diagnosis; health outcome; retained physiological facts.
    return ('unclassified', value(s, 'outcome'), s[0], s[2], s[4])

fibers = defaultdict(Counter)
for s in S:
    fibers[joint_projection(s)][truth(s, 'coverage')] += 1
unavoidable = sum(min(v[False], v[True]) for v in fibers.values())
left, right = (2, 2, 1, 0, 0), (2, 3, 1, 0, 0)
require(joint_projection(left) == joint_projection(right))
require(truth(left, 'coverage') != truth(right, 'coverage'))
repaired = defaultdict(set)
for s in S:
    repaired[(joint_projection(s), s[1])].add(truth(s, 'coverage'))
repaired_mixed = sum(len(v) > 1 for v in repaired.values())
require(repaired_mixed == 0)
base = dict(capacity=2, demand=2, process=1, assistance=1, outcome=2)
sequence = [base, dict(base, mechanism=1),
            {k: v for k, v in dict(base, mechanism=1).items() if k != 'capacity'},
            dict(base, demand=3, assistance=0), dict(base, demand=3, assistance=1, outcome=3),
            {k: v for k, v in base.items() if k != 'process'}]
names = ('unknown_cause', 'etiological_evidence', 'capacity_evidence_withdrawn',
         'unassisted_higher_demand', 'assisted_completion', 'process_unobserved')
expanded = S + tuple((0, d, a, h, 2) for d, a, h in it.product(range(1, 4), range(2),
                                                                          range(2)))
bad = dict(base, outcome=1)
zero = dict(capacity=0, demand=1, process=1, assistance=0, outcome=0, mechanism=2)
transitions = [((a, None, S), (b, None, S)) for a, b in zip(sequence, sequence[1:])]
transitions += [((base, None, S), (bad, None, S)),
                ((base, None, S), (base, set(base) - {'capacity'}, S)),
                ((zero, None, S), (zero, None, expanded))]
reuse_checks = 0
for (old, qa, ua), (new, qb, ub) in transitions:
    changed = {k for k in set(old) | set(new) if old.get(k) != new.get(k)}
    if qa != qb:
        changed.add('@qualification')
    if ua != ub:
        changed.add('@model')
    prior, target = operational(old, qa, ua), operational(new, qb, ub)
    reused = {k: target[k] if closure(k) & changed else prior[k] for k in deps}
    require(reused == target)
    reuse_checks += 1
# Each example defeats a capacity-and-demand-only dependency certificate.
legacy_failures = 0
for left, right in transitions[-3:]:
    old, qa, ua = left
    new, qb, ub = right
    require(all(old.get(k) == new.get(k) for k in ('capacity', 'demand')))
    legacy_failures += (operational(old, qa, ua)['capacity'] !=
                        operational(new, qb, ub)['capacity'])
require(legacy_failures == 3)
conflict_inputs, conflict_query_checks = 0, 0
for s in S:
    for wrong in set(range(5)) - {value(s, 'outcome')}:
        e = dict(zip(KEYS, s), outcome=wrong)
        op = operational(e)
        require(op['gate'] == 'CONFLICT')
        require(op['capacity'] == op['engagement'] == 'NO_EVIDENCE')
        for q in QUERIES:
            require(reference(e, q) == generic(e, q) == 'CONFLICT')
            conflict_query_checks += 1
        conflict_inputs += 1
require(reference(base, 'coverage', accepted=set(base) - {'capacity'}) == 'UNRESOLVED')
require(reference(base, 'mechanism') == 'UNRESOLVED')
require(reference(sequence[2], 'coverage') == 'UNRESOLVED')
require(reference({'demand': 1}, 'coverage') == 'SUPPORTED_TRUE')
require(reference({'demand': 1}, 'coverage', expanded) == 'UNRESOLVED')
require(reference({'capacity': 2, 'demand': 1}, 'coverage', expanded) == 'SUPPORTED_TRUE')
rename_checks = 0
for e in sequence:
    locked = tuple(reference(e, q) for q in QUERIES)
    for registry in ({0: 'A', 1: 'B'}, {0: 'X', 1: 'Y'}, {0: 'unclassified', 1: 'new-name'}):
        inverse = {v: k for k, v in registry.items()}
        named = {k: registry[v] if k == 'mechanism' else v for k, v in e.items()}
        restored = {k: inverse[v] if k == 'mechanism' else v for k, v in named.items()}
        require(locked == tuple(reference(restored, q) for q in QUERIES))
        rename_checks += 1
# A coupled model: m=1 permits only c=1; m=0 permits c=2 or c=3.
coupled = tuple(s for s in S if s[4] == int(s[0] == 1))
old_coupled = tuple(s for s in coupled if s[4] == 0)
low = dict(demand=1, process=1, assistance=0, outcome=1)
high = dict(demand=2, process=1, assistance=1, outcome=2)
coupled_cases = [('low_demand_unknown_mechanism', low, coupled, 'TTTU'),
                 ('higher_demand_unknown_mechanism', high, coupled, 'UTTU'),
                 ('mechanism_zero', dict(high, mechanism=0), coupled, 'TTTF'),
                 ('mechanism_one', dict(high, mechanism=1), coupled, 'FTTT'),
                 ('independent_capacity', dict(high, capacity=2), coupled, 'TTTF'),
                 ('earlier_model_same_evidence', high, old_coupled, 'TTTF')]
short = {'T': 'SUPPORTED_TRUE', 'F': 'SUPPORTED_FALSE', 'U': 'UNRESOLVED'}
coupled_outputs = []
for name, e, universe, expected in coupled_cases:
    actual = tuple(reference(e, q, universe) for q in QUERIES)
    require(actual == tuple(short[v] for v in expected))
    require(actual == tuple(generic(e, q, universe) for q in QUERIES))
    coupled_outputs.append(dict(name=name, evidence=e, logical=dict(zip(QUERIES, actual))))
# Interval examples retain the two directions of the inherited F15 rule.
bound_cases = [(2, 3, 2, 'T'), (1, 2, 3, 'F'), (1, 3, 2, 'U')]
for lower, upper, demand, expected in bound_cases:
    worlds = [s for s in S if lower <= s[0] <= upper and s[1] == demand]
    require(classify(truth(s, 'coverage') for s in worlds) == short[expected])
# Same total heat balance, different pathways; all quantities are stipulated.
heat_worlds = ((6, 2), (2, 6))  # (dry heat loss, evaporative heat loss)
heat_production = 8
heat_joint = lambda w: ('unclassified', 0, heat_production, sum(w))
# The imposed contrast halves evaporation and holds all other fluxes fixed.
heat_storage = lambda w: heat_production - w[0] - w[1] // 2
heat_target = lambda w: heat_storage(w) > 2  # illustrative, not a safety limit
require(all(sum(w) == heat_production and w[1] % 2 == 0 for w in heat_worlds))
require(heat_joint(heat_worlds[0]) == heat_joint(heat_worlds[1]))
require(tuple(heat_storage(w) for w in heat_worlds) == (1, 3))
require(classify(heat_target(w) for w in heat_worlds) == 'UNRESOLVED')
for w in heat_worlds:
    inferred = classify(heat_target(v) for v in heat_worlds
                        if heat_joint(v) == heat_joint(w) and v[1] == w[1])
    require(inferred == ('SUPPORTED_TRUE' if heat_target(w) else 'SUPPORTED_FALSE'))

results = dict(
    heat_storage_after_contrast=[heat_storage(w) for w in heat_worlds],
    heat_pathway_verdicts=['UNRESOLVED', 'SUPPORTED_FALSE', 'SUPPORTED_TRUE'],
    situations=len(S), availability_masks=32,
    situation_mask_configurations=len(S)*32, unique_evidence_configurations=len(unique),
    target_comparisons=len(S)*32*len(QUERIES), verdict_counts=dict(counts),
    generic_disagreements=disagreements, truth_retention_violations=retention_errors,
    restored_demand_mixed_classes=repaired_mixed,
    restricted_projection_fibers=len(fibers),
    mixed_coverage_fibers=sum(len(v)>1 for v in fibers.values()),
    restricted_mandatory_binary_minimum_errors=unavoidable,
    restricted_uniform_population=len(S), dependency_reuse_transitions=reuse_checks,
    detected_legacy_dependency_failures=legacy_failures,
    conflict_inputs=conflict_inputs, conflict_query_checks=conflict_query_checks,
    vocabulary_invariance_profiles=rename_checks, expanded_universe_situations=len(expanded),
    coupled_situations=len(coupled), earlier_coupled_situations=len(old_coupled),
    coupled_query_checks=len(coupled_cases)*len(QUERIES), coupled_examples=coupled_outputs,
    interval_bound_checks=len(bound_cases),
    examples=[dict(name=n, evidence=e, operational=operational(e),
                   logical={q: reference(e,q) for q in QUERIES})
              for n,e in zip(names,sequence)],
    scope='Finite code conformance with stipulated qualification and model assumptions.')
text = json.dumps(results, ensure_ascii=False, indent=2)
if len(sys.argv) > 1:
    with open(sys.argv[1], 'w', encoding='utf-8') as f:
        f.write(text + '\n')
print(text)
