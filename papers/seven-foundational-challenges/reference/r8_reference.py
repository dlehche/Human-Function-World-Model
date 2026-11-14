#!/usr/bin/env python3
"""HFWM R8 bounded research reference. Python >= 3.10; standard library only.

All data are invented. No human measurements, clinical thresholds, fitted
physiology, or production authorization are implemented. These interfaces are
local research objects, not changes to UOHF/HFWM production schemas.
"""
from __future__ import annotations
from dataclasses import dataclass, asdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import exp
from typing import Callable
import json

MODEL_ID = 'dimensionless-A-v1'

@dataclass(frozen=True)
class Interval:
    lo: F
    hi: F
    def __post_init__(self):
        object.__setattr__(self, 'lo', F(self.lo))
        object.__setattr__(self, 'hi', F(self.hi))
        if self.lo > self.hi:
            raise ValueError('Empty input interval: not a negative bodily finding.')

@dataclass(frozen=True)
class Event:
    person: str
    source: str
    action: str
    construct: str
    bounds: Interval | None
    event_time: int
    arrival_time: int
    knowledge_time: int
    qualified: bool = True

@dataclass(frozen=True)
class Estimate:
    status: str
    interval: Interval | None
    sources: tuple[str, ...]
    anchor_event: int
    target_time: int
    knowledge_cutoff: int
    temporal_role: str

@dataclass(frozen=True)
class Forecast:
    person: str
    knowledge_cutoff: int
    origin: int
    target: int
    anchor_event: int
    model_id: str
    result: Estimate
    issuance_role: str = 'ISSUED_AS_OF_LOG'
    dependency_sources: tuple[str, ...] = ()
    def canonical_json(self) -> str:
        return json.dumps(asdict(self), default=str, sort_keys=True,
                          separators=(',', ':'), ensure_ascii=False)
    @property
    def digest(self) -> str:
        # A reproducibility checksum, NOT authentication or tamper-proof storage.
        return sha256(self.canonical_json().encode('utf-8')).hexdigest()
    def export(self) -> dict:
        return {'snapshot': json.loads(self.canonical_json()), 'sha256': self.digest}


def step(z: tuple[F, F]) -> tuple[F, F]:
    return F(7, 10)*z[0] + F(1, 10)*z[1], F(1, 10)*z[0] + F(7, 10)*z[1]


def advance(z: tuple[F, F], n: int) -> tuple[F, F]:
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError('Nonnegative integer time steps required.')
    for _ in range(n):
        z = step(z)
    return z


def verdict(bounds: Interval, threshold: F) -> str:
    if bounds.lo >= threshold:
        return 'SUPPORTED_TRUE'
    if bounds.hi < threshold:
        return 'SUPPORTED_FALSE'
    return 'UNRESOLVED'


def polygon_bounds(total: Interval, difference: Interval | None, steps: int) -> Interval | None:
    """Exact vertex enumeration for a bounded two-dimensional linear polytope.

    Noise bounds are stipulated deterministic bounds, not confidence intervals.
    The total observation bounds the nonnegative domain. No finite sample is
    silently treated as exhaustive enumeration of a biological state space.
    """
    constraints = [(F(-1), F(0), F(0)), (F(0), F(-1), F(0)),
                   (F(1), F(1), total.hi), (F(-1), F(-1), -total.lo)]
    if difference is not None:
        constraints += [(F(1), F(-1), difference.hi),
                        (F(-1), F(1), -difference.lo)]
    vertices = set()
    for (a,b,c),(d,e,f) in combinations(constraints, 2):
        det = a*e-b*d
        if det:
            z = ((c*e-b*f)/det, (a*f-c*d)/det)
            if all(u*z[0]+v*z[1] <= w for u,v,w in constraints):
                vertices.add(z)
    if not vertices:
        return None
    values = [advance(z, steps)[0] for z in vertices]
    return Interval(min(values), max(values))


class PersonLedger:
    """API-level append-only, per-person ordered evidence streams.

    The toy uses strictly increasing integer knowledge times per person.
    As-of reads close their declared knowledge cutoff.
    A production implementation needs transaction/sequence timestamps, atomic
    batches, persistent access control and authenticated audit storage. Python
    private attributes are not a security boundary.
    """
    def __init__(self):
        self._events: tuple[Event, ...] = ()
        self._forecasts: tuple[Forecast, ...] = ()
        self._closed_cutoffs: dict[str, int] = {}
    @property
    def events(self) -> tuple[Event, ...]:
        return self._events
    @property
    def forecasts(self) -> tuple[Forecast, ...]:
        return self._forecasts
    def _check_time(self, person: str, k: int):
        if not isinstance(k, int) or isinstance(k, bool) or k < 0:
            raise ValueError('Knowledge time must be a nonnegative integer.')
        previous = [e.knowledge_time for e in self._events if e.person == person]
        if person in self._closed_cutoffs:
            previous.append(self._closed_cutoffs[person])
        if previous and k <= max(previous):
            raise ValueError('A later transaction cannot backdate a completed knowledge cutoff.')
    def add(self, person: str, source: str, construct: str, bounds: Interval,
            event_time: int, arrival_time: int, knowledge_time: int, qualified: bool = True):
        if not person or not source or construct not in {'total', 'difference'}:
            raise ValueError('Explicit person, source and supported construct required.')
        self._check_time(person, knowledge_time)
        if not all(isinstance(t,int) and not isinstance(t,bool) for t in (event_time,arrival_time)):
            raise ValueError('Integer event and arrival times required in this toy.')
        if not 0 <= event_time <= arrival_time <= knowledge_time:
            raise ValueError('Observed evidence must satisfy event <= arrival <= knowledge.')
        if any(e.source == source for e in self._events):
            raise ValueError('Source identity already registered; correction needs a new source version.')
        if not isinstance(bounds, Interval) or type(qualified) is not bool:
            raise TypeError('Typed bounds and a Boolean qualification flag required.')
        self._events += (Event(person, source, 'ADD', construct, bounds,
                               event_time, arrival_time, knowledge_time, qualified),)
    def revoke(self, person: str, source: str, knowledge_time: int):
        self._check_time(person, knowledge_time)
        originals = [e for e in self._events if e.source == source and e.action == 'ADD']
        if len(originals) != 1 or originals[0].person != person:
            raise ValueError('Unknown source or cross-person revocation.')
        if any(e.source == source and e.action == 'REVOKE' for e in self._events):
            raise ValueError('Source already revoked.')
        e = originals[0]
        self._events += (Event(person, source, 'REVOKE', e.construct, None,
                               e.event_time, e.arrival_time, knowledge_time, False),)
    def effective(self, person: str, k: int, anchor_event: int) -> tuple[Event, ...]:
        if not all(isinstance(t,int) and not isinstance(t,bool) and t >= 0
                   for t in (k, anchor_event)):
            raise ValueError('Nonnegative integer cutoff and event time required.')
        # An as-of read declares that cutoff complete in this reference API.
        # Later evidence must use a later transaction time, even if the last
        # evidence item preceded the completed read by several time units.
        self._closed_cutoffs[person] = max(k, self._closed_cutoffs.get(person, -1))
        state = {}
        for e in self._events:
            if e.person != person or e.knowledge_time > k:
                continue
            if e.action == 'ADD':
                state[e.source] = e
            else:
                state.pop(e.source, None)
        return tuple(e for e in state.values() if e.qualified and e.event_time == anchor_event)
    def estimate(self, person: str, k: int, anchor_event: int = 0, target_time: int = 1) -> Estimate:
        if not all(isinstance(t,int) and not isinstance(t,bool) and t >= 0
                   for t in (k, anchor_event, target_time)) or target_time < anchor_event:
            raise ValueError('Unsupported target interval.')
        sources = self.effective(person, k, anchor_event)
        ids = tuple(sorted(e.source for e in sources))
        role = 'PROJECTION' if target_time > k else 'RETROSPECTIVE_OR_CURRENT'
        merged = {}
        for construct in ('total','difference'):
            bs = [e.bounds for e in sources if e.construct == construct]
            if bs:
                lo,hi = max(b.lo for b in bs), min(b.hi for b in bs)
                if lo > hi:
                    return Estimate('MODEL_EVIDENCE_CONFLICT',None,ids,anchor_event,target_time,k,role)
                merged[construct] = Interval(lo,hi)
        if 'total' not in merged:
            return Estimate('NO_BOUNDED_TARGET',None,ids,anchor_event,target_time,k,role)
        bounds = polygon_bounds(merged['total'],merged.get('difference'),target_time-anchor_event)
        status = 'SUPPORTED_BOUNDS' if bounds is not None else 'MODEL_EVIDENCE_CONFLICT'
        return Estimate(status,bounds,ids,anchor_event,target_time,k,role)
    def forecast(self, person: str, k: int, origin: int, target: int,
                 anchor_event: int = 0, *, replay: bool = False) -> Forecast:
        if not all(isinstance(t,int) and not isinstance(t,bool) for t in (k,origin,target,anchor_event)) or not (0 <= anchor_event <= origin and 0 <= k <= origin < target):
            raise ValueError('Forecast requires knowledge <= origin < target and eligible anchor time.')
        if type(replay) is not bool:
            raise TypeError('Replay flag must be Boolean.')
        existing_cutoff = max([e.knowledge_time for e in self._events if e.person == person]
                              + [self._closed_cutoffs.get(person,-1)])
        if not replay and existing_cutoff > k:
            raise ValueError('HINDSIGHT_ISSUANCE_FORBIDDEN: use replay=True and mark the result as retrospective.')
        result = self.estimate(person,k,anchor_event,target)
        role = 'RETROSPECTIVE_REPLAY' if replay else 'ISSUED_AS_OF_LOG'
        snap = Forecast(person,k,origin,target,anchor_event,MODEL_ID,result,role,result.sources)
        self._forecasts += (snap,)
        return snap


def observation_posterior_high(sampled: bool, prior: F = F(1,2),
                               rate_high: F = F(3,4), rate_low: F = F(1,4)) -> F:
    """Bayes with an explicitly stipulated, fully ascertained sampling mechanism."""
    lh = rate_high if sampled else 1-rate_high
    ll = rate_low if sampled else 1-rate_low
    norm = prior*lh+(1-prior)*ll
    if norm <= 0:
        raise ValueError('Impossible sampling event under this model.')
    return prior*lh/norm


def binary(p: F, value: int) -> F:
    return p if value else 1-p


def observed_causal_law() -> dict[tuple[int,int,int,int,int], F]:
    """Known artificial longitudinal law: L0,A0,L1,A1,Y. No data fitting."""
    joint={}
    for l0,a0,l1,a1,y in product((0,1), repeat=5):
        joint[l0,a0,l1,a1,y] = (F(1,2)*binary(F(1+2*l0,4),a0)
            *binary(F(1+2*l0+a0,5),l1)*binary(F(1+l0+l1,4),a1)
            *binary(F(1+l0+l1+2*a0+2*a1,8),y))
    return joint


def conditional(joint: dict, target: dict[int,int], given: dict[int,int]) -> F:
    den=sum(p for row,p in joint.items() if all(row[i]==v for i,v in given.items()))
    if den == 0:
        raise ValueError('POSITIVITY_FAILURE: requested history has no support.')
    num=sum(p for row,p in joint.items() if all(row[i]==v for i,v in given.items())
            and all(row[i]==v for i,v in target.items()))
    return num/den


def g_formula(joint: dict, pi0: Callable, pi1: Callable) -> F:
    """Exact binary g-computation; positivity only on policy-reachable histories."""
    result=F(0)
    for l0 in (0,1):
        p0=conditional(joint,{0:l0},{})
        if p0 == 0:
            continue
        a0=pi0(l0)
        if a0 not in (0,1):
            raise ValueError('Binary action required.')
        if conditional(joint,{1:a0},{0:l0}) == 0:
            raise ValueError('POSITIVITY_FAILURE')
        for l1 in (0,1):
            p1=conditional(joint,{2:l1},{0:l0,1:a0})
            if p1 == 0:
                continue
            a1=pi1(l0,a0,l1)
            if a1 not in (0,1):
                raise ValueError('Binary action required.')
            if conditional(joint,{3:a1},{0:l0,1:a0,2:l1}) == 0:
                raise ValueError('POSITIVITY_FAILURE')
            result += p0*p1*conditional(joint,{4:1},{0:l0,1:a0,2:l1,3:a1})
    return result


def interventional_oracle(pi0: Callable, pi1: Callable) -> F:
    # Independently written intervention enumeration over the known toy process.
    result=F(0)
    for l0,l1,y in product((0,1),repeat=3):
        a0=pi0(l0);a1=pi1(l0,a0,l1)
        mass=F(1,2)*binary(F(1+2*l0+a0,5),l1)*binary(F(1+l0+l1+2*a0+2*a1,8),y)
        result+=y*mass
    return result


def coupled_rhs(z: tuple[float,float], g: float = .5, loss: float = .1) -> tuple[float,float]:
    flux=g*(z[0]-z[1])
    return -flux-loss*z[0], flux-loss*z[1]


def rk4(n: int, end: float = 1.0) -> tuple[float,float]:
    if n < 1:
        raise ValueError('At least one step required.')
    h=end/n; z=(3.0,1.0)
    def shifted(x,k,scale):return tuple(a+scale*b for a,b in zip(x,k))
    for _ in range(n):
        k1=coupled_rhs(z); k2=coupled_rhs(shifted(z,k1,h/2))
        k3=coupled_rhs(shifted(z,k2,h/2)); k4=coupled_rhs(shifted(z,k3,h))
        z=tuple(z[j]+h*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6 for j in (0,1))
    return z


def analytic_exchange(t: float) -> tuple[float,float]:
    return 2*exp(-.1*t)+exp(-1.1*t), 2*exp(-.1*t)-exp(-1.1*t)


def passive_voi(test_cost: F, eligible: bool | None = None) -> tuple[F,str]:
    # Two equally likely worlds, two matching decisions, accuracy utility.
    # Perfect passive test; no elapsed-time or physical effect in this toy.
    if eligible is not True:
        return F(0), 'INELIGIBLE'
    gain=F(1)-F(1,2)-test_cost
    return gain, 'TEST' if gain>0 else 'STOP'

# R6 bounded, as-of replay for a two-state hidden Markov model.
# This illustrates a *real temporal state update* with delayed earlier
# observations. It is not a physiological calibration or a production filter.
@dataclass(frozen=True)
class BinaryObservation:
    person: str
    source: str
    action: str
    value: int | None
    event_time: int
    arrival_time: int
    knowledge_time: int
    qualified: bool

@dataclass(frozen=True)
class BinaryForecast:
    person: str
    knowledge_cutoff: int
    origin: int
    target: int
    p_one_at_origin: F
    p_one_at_target: F
    model_id: str = 'synthetic-HMM-2state-exogenous-sampling-v1'
    issuance_role: str = 'ISSUED_AS_OF_LOG'
    dependency_sources: tuple[str, ...] = ()

class BinaryStateLedger:
    """A minimal, replayable two-state observation/filter example.

    Frozen known model: prior P(S0=1)=1/2, transition flips with
    probability 1/4 each time unit, measurement reports true latent
    state with probability 4/5. Sampling design is fixed/exogenous;
    *absence of records is NOT treated as confirmed non-sampling*.
    Sources must be globally unique and at most one independent qualified
    measurement may remain active per person/event time. The toy has no
    clinical calibration, shared-state coupling or authorization.
    """
    def __init__(self):
        self._events: tuple[BinaryObservation, ...] = ()
        self._forecasts: tuple[BinaryForecast, ...] = ()
        self._closed_cutoffs: dict[str,int] = {}
    @property
    def events(self):
        return self._events
    @property
    def forecasts(self):
        return self._forecasts
    def _check_knowledge(self, person: str, k: int):
        if not isinstance(k,int) or isinstance(k,bool) or k < 0:
            raise ValueError('Invalid knowledge time.')
        previous=[e.knowledge_time for e in self._events if e.person==person]
        if person in self._closed_cutoffs:
            previous.append(self._closed_cutoffs[person])
        if previous and k<=max(previous):
            raise ValueError('Cannot backdate a transaction or completed cutoff.')
    def add(self, person: str, source: str, y: int, event_time: int,
            arrival_time: int, knowledge_time: int, qualified: bool=True):
        if not person or not source or any(e.source==source for e in self._events):
            raise ValueError('Distinct person and globally unique source required.')
        self._check_knowledge(person,knowledge_time)
        if any(type(x)!=int or x<0 for x in (event_time,arrival_time)):
            raise ValueError('Nonnegative integer event and arrival times required.')
        if not event_time<=arrival_time<=knowledge_time:
            raise ValueError('Event <= arrival <= knowledge required.')
        if type(y)!=int or y not in (0,1) or type(qualified)!=bool:
            raise ValueError('Binary observation and qualification required.')
        self._events+=(BinaryObservation(person,source,'ADD',y,event_time,
                         arrival_time,knowledge_time,qualified),)
    def revoke(self, person: str, source: str, knowledge_time: int):
        self._check_knowledge(person,knowledge_time)
        prior=[e for e in self._events if e.source==source and e.action=='ADD']
        if len(prior)!=1 or prior[0].person!=person:
            raise ValueError('Source not found for the given person.')
        if any(e.source==source and e.action=='REVOKE' for e in self._events):
            raise ValueError('Already revoked.')
        old=prior[0]
        self._events+=(BinaryObservation(person,source,'REVOKE',None,
                     old.event_time,old.arrival_time,knowledge_time,False),)
    def _effective(self, person: str, k: int):
        if not person or type(k)!=int or k<0:
            raise ValueError('Person and cutoff required.')
        self._closed_cutoffs[person]=max(k,self._closed_cutoffs.get(person,-1))
        effective={}
        for e in self._events:
            if e.person!=person or e.knowledge_time>k: continue
            if e.action=='ADD': effective[e.source]=e
            elif e.action=='REVOKE': effective.pop(e.source,None)
        return tuple(e for e in effective.values() if e.qualified)
    @staticmethod
    def _predict_one(p_one: F) -> F:
        return F(1,4)+F(1,2)*p_one
    @staticmethod
    def _assimilate(p_one: F, y: int) -> F:
        lh=F(4,5) if y==1 else F(1,5)
        ll=F(1,5) if y==1 else F(4,5)
        norm=p_one*lh+(1-p_one)*ll
        return p_one*lh/norm
    def posterior(self, person: str, knowledge_cutoff: int,
                  target_time: int) -> F:
        if type(target_time)!=int or target_time<0 or type(knowledge_cutoff)!=int or knowledge_cutoff<0:
            raise ValueError('Nonnegative integer target and knowledge time required.')
        if target_time > knowledge_cutoff:
            raise ValueError('FUTURE_STATE_REQUIRES_FORECAST: filter posterior is not a prospective projection.')
        # This is an event-time *filter*, not a backward smoother: it intentionally
        # excludes observations from event times after target_time, even if
        # those observations have already arrived by the knowledge cutoff.
        evidence=self._effective(person,knowledge_cutoff)
        obs={}
        for e in evidence:
            if e.event_time>target_time: continue
            if e.event_time in obs:
                raise ValueError('MULTIPLE_MEASUREMENTS_REQUIRE_DEPENDENCE_MODEL')
            obs[e.event_time]=e.value
        p=F(1,2)
        for t in range(target_time+1):
            if t>0: p=self._predict_one(p)
            if t in obs: p=self._assimilate(p,obs[t])
        return p
    def forecast(self, person: str, knowledge_cutoff: int,
                 origin: int, target: int, *, replay: bool = False) -> BinaryForecast:
        if any(type(x)!=int for x in (knowledge_cutoff,origin,target)) or not (0<=knowledge_cutoff<=origin<target):
            raise ValueError('Prediction requires cutoff <= origin < target.')
        if type(replay) is not bool:
            raise TypeError('Replay flag must be Boolean.')
        latest = max([e.knowledge_time for e in self._events if e.person==person]
                     + [self._closed_cutoffs.get(person,-1)])
        if not replay and latest > knowledge_cutoff:
            raise ValueError('HINDSIGHT_ISSUANCE_FORBIDDEN: explicit replay is required.')
        # Filter only through the knowledge cutoff, then propagate WITHOUT
        # consuming later event-time measurements. When origin > cutoff,
        # origin-state is a projection rather than a directly filtered state.
        state=self.posterior(person,knowledge_cutoff,knowledge_cutoff)
        for _ in range(origin-knowledge_cutoff):
            state=self._predict_one(state)
        future=state
        for _ in range(target-origin):
            future=self._predict_one(future)
        provenance=tuple(sorted(e.source for e in self._effective(person,knowledge_cutoff)
                                if e.event_time <= knowledge_cutoff))
        role='RETROSPECTIVE_REPLAY' if replay else 'ISSUED_AS_OF_LOG'
        f=BinaryForecast(person,knowledge_cutoff,origin,target,state,future,
                         issuance_role=role,dependency_sources=provenance)
        self._forecasts+=(f,)
        return f


# Research-only, evidence-bounded double-axis projection.
# This is an EXPLICITLY STIPULATED DIMENSIONLESS RULE, not a validated
# biological measure or a new UOHF definition/production judgment rule.
@dataclass(frozen=True)
class TwoAxisResult:
    capacity: str
    engagement: str
    qualified_capacity_sources: tuple[str, ...]
    qualified_process_sources: tuple[str, ...]
    safety_hold: bool


def two_axis_projection(*, demand: F, capacity_bounds: Interval | None,
                        capacity_sources: tuple[str, ...], process_bounds: Interval | None,
                        process_sources: tuple[str, ...],
                        ex_ante_process_envelope: Interval | None,
                        qualified_process_rule: bool, matched_context: bool,
                        dependence_handled: bool = False, safety_hold: bool = False,
                        observed_task_success: bool | None = None) -> TwoAxisResult:
    """Show WHICH evidence/criteria are needed, NOT how to validate a construct.

    Inputs must be declared to refer to the same person, specified episode,
    compatible units, and intended use. The hypothetical process envelope is
    ex ante, not created from the same observed outcome. The process check
    does not identify a causal mechanism or authorize an intervention.
    """
    if not capacity_sources or capacity_bounds is None or not matched_context:
        cap = 'NO_EVIDENCE'
    elif capacity_bounds.lo >= demand:
        cap = 'NORMAL'
    elif capacity_bounds.hi < demand:
        cap = 'PROBLEM'
    else:
        cap = 'NO_EVIDENCE'
    # The inherited two-axis execution contract excludes a known engagement
    # label when the demand-bound capacity judgment is NO_EVIDENCE. A capacity
    # *range* can exist while its relation to this demand remains unresolved.
    # Retain process observations as evidence; do not promote them to a known
    # appropriate/inappropriate engagement verdict in that branch.
    can_evaluate_process = (cap != 'NO_EVIDENCE'
        and capacity_bounds is not None and bool(capacity_sources)
        and process_bounds is not None and bool(process_sources)
        and ex_ante_process_envelope is not None
        and qualified_process_rule and matched_context
        and (dependence_handled or not set(capacity_sources).intersection(process_sources)))
    if not can_evaluate_process:
        eng = 'NO_EVIDENCE'
    elif (process_bounds.lo >= ex_ante_process_envelope.lo
          and process_bounds.hi <= ex_ante_process_envelope.hi):
        eng = 'NORMAL'
    elif (process_bounds.hi < ex_ante_process_envelope.lo
          or process_bounds.lo > ex_ante_process_envelope.hi):
        eng = 'PROBLEM'
    else:
        eng = 'NO_EVIDENCE'
    # observed_task_success is deliberately never used as proof of process.
    return TwoAxisResult(cap,eng,capacity_sources if cap!='NO_EVIDENCE' else (),
        process_sources if eng!='NO_EVIDENCE' else (),bool(safety_hold))
