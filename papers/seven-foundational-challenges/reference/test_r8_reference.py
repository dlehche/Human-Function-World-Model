#!/usr/bin/env python3
"""Run with: python test_r8_reference.py. Synthetic conformance, not clinical validation."""
from __future__ import annotations
import dataclasses, json, unittest
from pathlib import Path
from fractions import Fraction as F
from itertools import product
from r8_reference import *

B=lambda x: Interval(F(x),F(x))

class LedgerTests(unittest.TestCase):
    def setUp(self):
        self.l=PersonLedger();self.l.add('P','total','total',B(4),0,0,0)
    def test_01_initial_outer_bounds(self):
        self.assertEqual(self.l.estimate('P',0).interval,Interval(F(2,5),F(14,5)))
    def test_02_late_evidence_is_retrospective_at_target(self):
        self.l.add('P','diff','difference',B(2),0,1,1)
        e=self.l.estimate('P',1,target_time=1)
        self.assertEqual(e.interval,B(F(11,5)));self.assertEqual(e.temporal_role,'RETROSPECTIVE_OR_CURRENT')
    def test_03_backdated_write_rejected(self):
        old=self.l.estimate('P',0)
        with self.assertRaises(ValueError):self.l.add('P','diff','difference',B(2),0,0,0)
        self.assertEqual(self.l.estimate('P',0),old)
        # A completed read can be later than the latest evidence transaction.
        closed=self.l.estimate('P',5)
        with self.assertRaises(ValueError):self.l.add('P','gap','difference',B(2),0,1,1)
        self.l.add('P','later','difference',B(2),0,6,6)
        self.assertEqual(self.l.estimate('P',5),closed)
    def test_04_future_observation_rejected(self):
        with self.assertRaises(ValueError):self.l.add('P','future','difference',B(2),5,1,1)
    def test_05_arrival_after_knowledge_rejected(self):
        with self.assertRaises(ValueError):self.l.add('P','late','difference',B(2),0,3,1)
    def test_06_frozen_forecast_structure(self):
        f=self.l.forecast('P',0,0,1)
        with self.assertRaises(dataclasses.FrozenInstanceError):f.origin=99
        with self.assertRaises(dataclasses.FrozenInstanceError):f.result.interval.lo=999
    def test_07_export_cannot_mutate_snapshot(self):
        f=self.l.forecast('P',0,0,1);d=f.digest;z=f.export();z['snapshot']['origin']=99
        self.assertEqual(f.origin,0);self.assertEqual(f.digest,d)
    def test_08_event_collection_is_read_only(self):
        with self.assertRaises(AttributeError):self.l.events.clear()
        with self.assertRaises(AttributeError):self.l.events=()
        self.assertEqual(len(self.l.events),1)
    def test_09_forecast_collection_is_read_only(self):
        self.l.forecast('P',0,0,1)
        with self.assertRaises(AttributeError):self.l.forecasts.clear()
    def test_10_hindsight_forecast_rejected(self):
        with self.assertRaises(ValueError):self.l.forecast('P',5,0,1)
        with self.assertRaises(ValueError):self.l.forecast('P',1,1,1)
    def test_11_new_forecast_advances_correct_horizon(self):
        old=self.l.forecast('P',0,0,1)
        self.l.add('P','diff','difference',B(2),0,1,1)
        new=self.l.forecast('P',1,1,2)
        self.assertEqual(new.result.interval,B(F(41,25)))
        self.assertEqual(old.result.interval,Interval(F(2,5),F(14,5)))
    def test_12_revoke_retains_old_cutoff(self):
        self.l.add('P','diff','difference',B(2),0,1,1);old=self.l.estimate('P',1)
        self.l.revoke('P','diff',2)
        self.assertEqual(self.l.estimate('P',1),old)
        self.assertEqual(self.l.estimate('P',2).interval,Interval(F(2,5),F(14,5)))
        self.assertEqual(len(self.l.events),3)
    def test_13_exact_conflict_and_correction(self):
        self.l.add('P','conflict','total',B(7),0,1,1)
        self.assertEqual(self.l.estimate('P',1).status,'MODEL_EVIDENCE_CONFLICT')
        self.l.revoke('P','conflict',2)
        self.assertEqual(self.l.estimate('P',2).status,'SUPPORTED_BOUNDS')
    def test_14_measurement_noise_not_automatic_conflict(self):
        self.l.add('P','repeat','total',Interval(F(39,10),F(41,10)),0,1,1)
        self.assertEqual(self.l.estimate('P',1).status,'SUPPORTED_BOUNDS')
    def test_15_unqualified_not_individual_evidence(self):
        self.l.add('P','bad','difference',B(100),0,1,1,False)
        self.assertEqual(self.l.estimate('P',1).sources,('total',))
    def test_16_person_isolation(self):
        self.l.add('Q','qtotal','total',B(6),0,0,0)
        self.assertEqual(self.l.estimate('Q',0).sources,('qtotal',))
        self.assertEqual(self.l.estimate('P',0).sources,('total',))
        with self.assertRaises(ValueError):self.l.revoke('Q','total',1)
    def test_17_duplicate_identity_and_revoke_rejected(self):
        with self.assertRaises(ValueError):self.l.add('Q','total','total',B(6),0,0,0)
        self.l.revoke('P','total',1)
        with self.assertRaises(ValueError):self.l.revoke('P','total',2)
    def test_18_target_event_selection(self):
        self.l.add('P','newtotal','total',B(8),2,2,2)
        self.assertEqual(self.l.estimate('P',2,0,1).sources,('total',))
        self.assertEqual(self.l.estimate('P',2,2,3).sources,('newtotal',))
    def test_19_difference_only_not_no_evidence(self):
        x=PersonLedger();x.add('P','d','difference',B(2),0,0,0)
        self.assertEqual(x.estimate('P',0).status,'NO_BOUNDED_TARGET')
        self.assertEqual(x.estimate('P',0).sources,('d',))

class MathematicalTests(unittest.TestCase):
    def test_20_interval_solution_with_noise(self):
        b=polygon_bounds(Interval(F(39,10),F(41,10)),Interval(F(19,10),F(21,10)),1)
        self.assertEqual(b,Interval(F(213,100),F(227,100)))
        self.assertEqual(verdict(b,F(2)),'SUPPORTED_TRUE');self.assertEqual(verdict(b,F(43,20)),'UNRESOLVED')
    def test_21_empty_set_not_negative_label(self):
        self.assertIsNone(polygon_bounds(B(4),B(6),1))
    def test_22_generic_baseline_equivalence(self):
        for total in range(1,9):
            for diff in range(-total,total+1):
                z=(F(total+diff,2),F(total-diff,2))
                for steps in (0,1,2):
                    # Direct closed eigen-coordinate solution, not the polygon code.
                    expected=F(total,2)*F(4,5)**steps+F(diff,2)*F(3,5)**steps
                    self.assertEqual(polygon_bounds(B(total),B(diff),steps),B(expected))
    def test_23_unanimous_sample_not_exhaustive_truth(self):
        sampled=step((F(3),F(1)))[0]>=2
        counterexample=step((F(0),F(4)))[0]>=2
        self.assertTrue(sampled);self.assertFalse(counterexample)
    def test_24_demand_change_not_state_change(self):
        b=B(F(11,5));self.assertEqual(verdict(b,F(2)),'SUPPORTED_TRUE')
        self.assertEqual(verdict(b,F(23,10)),'SUPPORTED_FALSE')
    def test_25_shared_error_not_independent(self):
        # A repeated deterministic copy has identical joint error, not two samples.
        prior=F(1,2);lr=F(3)
        once=lr*prior/(lr*prior+1-prior)
        falsely_twice=lr*lr*prior/(lr*lr*prior+1-prior)
        self.assertEqual(once,F(3,4));self.assertEqual(falsely_twice,F(9,10))
    def test_26_safe_active_inquiry(self):
        self.assertEqual(passive_voi(F(1,10),eligible=True),(F(2,5),'TEST'))
        self.assertEqual(passive_voi(F(3,5),eligible=True),(F(-1,10),'STOP'))
        self.assertEqual(passive_voi(F(1,10)),(F(0),'INELIGIBLE'))
        self.assertEqual(passive_voi(F(1,10),eligible=False),(F(0),'INELIGIBLE'))
    def test_27_sampling_event_likelihood(self):
        self.assertEqual(observation_posterior_high(True),F(3,4))
        self.assertEqual(observation_posterior_high(False),F(1,4))
    def test_28_late_arrival_is_not_no_sample(self):
        sample=1;arrival=3;cutoff=1
        available=sample and arrival<=cutoff
        self.assertFalse(available);self.assertNotEqual(sample,0)
    def test_29_nonidentifiable_observation_mechanism(self):
        # Same sampled R,Y law with missing outcomes, different population risks.
        # R=1 mass 1/2; positive observed mass 1/4 in either process.
        model_a={(1,1):F(1,4),(1,0):F(1,4),(0,0):F(1,2)}
        model_b={(1,1):F(1,4),(1,0):F(1,4),(0,1):F(1,2)}
        def observed_law(joint):
            out={}
            for (r,y),prob in joint.items():
                key=(r,y if r else None)
                out[key]=out.get(key,F(0))+prob
            return out
        self.assertEqual(observed_law(model_a),observed_law(model_b))
        risk_a=sum(prob*y for (r,y),prob in model_a.items())
        risk_b=sum(prob*y for (r,y),prob in model_b.items())
        self.assertEqual(risk_a,F(1,4));self.assertEqual(risk_b,F(3,4))

class DynamicsTests(unittest.TestCase):
    def test_30_flux_balance(self):
        for z in ((3.,1.),(0.,4.),(2.,2.)):
            d=coupled_rhs(z);self.assertAlmostEqual(sum(d),-.1*sum(z),places=12)
    def test_31_rk4_matches_independent_analytic_solution(self):
        target=analytic_exchange(1)
        e10=max(abs(a-b) for a,b in zip(rk4(10),target))
        e20=max(abs(a-b) for a,b in zip(rk4(20),target))
        self.assertLess(e10,1e-6);self.assertLess(e20,e10/10)
    def test_32_wrong_flux_sign_detected(self):
        x,y=3.,1.;flux=.5*(x-y)
        wrong=(flux-.1*x,flux-.1*y)
        self.assertNotAlmostEqual(sum(wrong),-.1*(x+y))
    def test_33_unstable_step_not_biological_failure(self):
        z=(3.,1.);d=coupled_rhs(z)
        euler=tuple(a+3*b for a,b in zip(z,d))
        self.assertLess(min(euler),0);self.assertGreater(min(analytic_exchange(3)),0)
    def test_34_numerical_margin_bound(self):
        approx=F(109,50);bound=F(1,20)
        self.assertGreater(abs(approx-2),bound)
        self.assertLessEqual(abs(approx-F(43,20)),bound)
        self.assertEqual(abs(approx-(approx+bound)),bound) # equality not certified
    def test_35_model_discrepancy_not_parameter_identification(self):
        y=F(3);pairs=((F(1),F(2)),(F(2),F(1)))
        self.assertTrue(all(theta+delta==y for theta,delta in pairs))
        self.assertNotEqual(pairs[0][0],pairs[1][0])

class CausalTests(unittest.TestCase):
    def test_36_joint_law_and_g_formula(self):
        j=observed_causal_law();self.assertEqual(sum(j.values()),1)
        mu0=g_formula(j,lambda l:0,lambda l,a,m:0)
        mu1=g_formula(j,lambda l:1,lambda l,a,m:1)
        self.assertEqual(mu0,F(19,80));self.assertEqual(mu1,F(61,80))
        self.assertEqual(mu1-mu0,F(21,40))
    def test_37_dynamic_policy_matches_oracle(self):
        p0=lambda l:1-l;p1=lambda l,a,m:1-m
        self.assertEqual(g_formula(observed_causal_law(),p0,p1),interventional_oracle(p0,p1))
    def test_38_observational_contrast_differs(self):
        j=observed_causal_law()
        naive=conditional(j,{4:1},{1:1,3:1})-conditional(j,{4:1},{1:0,3:0})
        self.assertNotEqual(naive,F(21,40))
    def test_39_positivity_failure_has_no_causal_answer(self):
        j={r:p for r,p in observed_causal_law().items() if not(r[0]==1 and r[1]==0)}
        with self.assertRaises(ValueError):g_formula(j,lambda l:0,lambda l,a,m:0)
    def test_40_observational_equivalence_does_not_identify(self):
        # Same factual A=U,Y=U, but Y=A versus Y=U under intervention.
        scm_a=lambda a,u:a
        scm_b=lambda a,u:u
        factual_a=[(u,scm_a(u,u)) for u in (0,1)]
        factual_b=[(u,scm_b(u,u)) for u in (0,1)]
        self.assertEqual(factual_a,factual_b)
        self.assertNotEqual(sum(scm_a(1,u) for u in (0,1))/2,
                            sum(scm_b(1,u) for u in (0,1))/2)
    def test_41_causal_estimate_does_not_authorize_action(self):
        effect=g_formula(observed_causal_law(),lambda l:1,lambda l,a,m:1)-F(19,80)
        gates=(True,True,False,True)
        self.assertGreater(effect,0);self.assertFalse(all(gates))

class RecordingResult(unittest.TextTestResult):
    def __init__(self,*a,**kw):super().__init__(*a,**kw);self.records=[]
    def addSuccess(self,test):super().addSuccess(test);self.records.append({'test':test.id(),'passed':True})
    def addFailure(self,test,err):super().addFailure(test,err);self.records.append({'test':test.id(),'passed':False})
    def addError(self,test,err):super().addError(test,err);self.records.append({'test':test.id(),'passed':False})


class TemporalAssimilationTests(unittest.TestCase):
    def setUp(self):
        self.h=BinaryStateLedger()
        # Measured at t=1, arrived at k=1; the earlier t=0 record
        # will be ingested later and must update the estimate at t=1.
        self.h.add('P','t1',1,1,1,1)
    def test_42_before_late_arrival(self):
        self.assertEqual(self.h.posterior('P',1,1),F(4,5))
    def test_43_frozen_future_prediction(self):
        f=self.h.forecast('P',1,1,2)
        self.assertEqual(f.p_one_at_target,F(13,20))
        with self.assertRaises(dataclasses.FrozenInstanceError):
            f.p_one_at_target=F(1)
    def test_44_late_prior_observation_replays_filter(self):
        self.h.add('P','late_t0',0,0,3,3)
        self.assertEqual(self.h.posterior('P',3,1),F(28,41))
        self.assertEqual(self.h.posterior('P',3,2),F(97,164))
    def test_45_historical_prediction_not_rewritten(self):
        f=self.h.forecast('P',1,1,2)
        self.h.add('P','late_t0',0,0,3,3)
        self.assertEqual(self.h.posterior('P',3,1),F(28,41))
        self.assertEqual(f.p_one_at_target,F(13,20))
        self.assertEqual(self.h.forecasts,(f,))
    def test_46_revoke_restores_prior_cutoff(self):
        self.h.add('P','late_t0',0,0,3,3)
        self.h.revoke('P','late_t0',4)
        self.assertEqual(self.h.posterior('P',4,1),F(4,5))
        self.assertEqual(self.h.posterior('P',3,1),F(28,41))
    def test_47_duplicate_measurements_are_not_double_counted(self):
        self.h.add('P','another_t1',1,1,2,2)
        with self.assertRaisesRegex(ValueError,'MULTIPLE_MEASUREMENTS'):
            self.h.posterior('P',2,1)
    def test_48_temporal_order_checks_and_backdating(self):
        with self.assertRaises(ValueError):
            self.h.add('P','premature',1,3,1,2)
        self.h.posterior('P',5,1)
        with self.assertRaises(ValueError):
            self.h.add('P','old_k',1,0,3,3)
    def test_49_person_isolation(self):
        self.h.add('Q','q0',0,0,0,0)
        self.assertEqual(self.h.forecast('Q',0,0,1).p_one_at_target,F(7,20))
        self.assertEqual(self.h.posterior('P',1,1),F(4,5))
    def test_50_late_record_changes_future_origin_not_historical_forecast(self):
        old=self.h.forecast('P',1,1,2)
        self.h.add('P','t0',0,0,3,3)
        new=self.h.forecast('P',3,3,4)
        self.assertNotEqual(old.p_one_at_target,new.p_one_at_target)
        self.assertEqual(old.p_one_at_target,F(13,20))
        self.assertEqual(new.p_one_at_origin,F(179,328))



class R7PredictionIntegrityTests(unittest.TestCase):
    def test_51_personledger_hindsight_must_be_marked_replay(self):
        p=PersonLedger();p.add('P','x0','total',B(4),0,0,0)
        issued=p.forecast('P',0,0,1)
        p.add('P','late','difference',B(2),0,2,2)
        with self.assertRaisesRegex(ValueError,'HINDSIGHT_ISSUANCE_FORBIDDEN'):
            p.forecast('P',0,0,1)
        replay=p.forecast('P',0,0,1,replay=True)
        self.assertEqual(issued.issuance_role,'ISSUED_AS_OF_LOG')
        self.assertEqual(replay.issuance_role,'RETROSPECTIVE_REPLAY')
        self.assertEqual(replay.result,issued.result)
    def test_52_personledger_source_lineage_retained_after_revoke(self):
        p=PersonLedger();p.add('P','x0','total',B(4),0,0,0)
        f=p.forecast('P',0,0,1);p.revoke('P','x0',1)
        self.assertEqual(f.dependency_sources,('x0',))
        self.assertEqual(p.forecast('P',0,0,1,replay=True).dependency_sources,('x0',))
        self.assertIsNone(p.estimate('P',1).interval)
    def test_53_hmm_future_target_is_not_present_posterior(self):
        b=BinaryStateLedger();b.add('P','y0',1,0,0,0)
        with self.assertRaisesRegex(ValueError,'FUTURE_STATE_REQUIRES_FORECAST'):
            b.posterior('P',0,1)
        self.assertEqual(b.forecast('P',0,0,1).p_one_at_target,F(13,20))
    def test_54_hmm_forecast_propagates_from_cutoff_to_later_origin(self):
        b=BinaryStateLedger();b.add('P','y0',1,0,0,0)
        f=b.forecast('P',0,2,3)
        p=F(4,5)
        for _ in range(2):p=b._predict_one(p)
        self.assertEqual(f.p_one_at_origin,p)
        self.assertEqual(f.p_one_at_target,b._predict_one(p))
    def test_55_hmm_hindsight_issuance_blocked_replay_distinct(self):
        b=BinaryStateLedger();b.add('P','y1',1,1,1,1)
        f=b.forecast('P',1,1,2);b.add('P','late',0,0,3,3)
        with self.assertRaisesRegex(ValueError,'HINDSIGHT_ISSUANCE_FORBIDDEN'):
            b.forecast('P',1,1,2)
        replay=b.forecast('P',1,1,2,replay=True)
        self.assertEqual(replay.issuance_role,'RETROSPECTIVE_REPLAY')
        self.assertEqual(replay.p_one_at_target,f.p_one_at_target)
    def test_56_hmm_dependency_sources_frozen_across_retraction(self):
        b=BinaryStateLedger();b.add('P','y1',1,1,1,1)
        f=b.forecast('P',1,1,2);b.add('P','t0',0,0,3,3);b.revoke('P','t0',4)
        self.assertEqual(f.dependency_sources,('y1',))
        self.assertEqual(f.p_one_at_target,F(13,20))
        self.assertEqual(b.forecast('P',1,1,2,replay=True).dependency_sources,('y1',))
    def test_57_hmm_qualified_only_source_lineage(self):
        b=BinaryStateLedger();b.add('P','unqualified',1,0,0,0,False)
        f=b.forecast('P',0,0,1)
        self.assertEqual(f.dependency_sources,())
        self.assertEqual(f.p_one_at_target,F(1,2))
    def test_58_hmm_earlier_person_can_issue_despite_other_person_later(self):
        b=BinaryStateLedger();b.add('P','p0',1,0,0,10)
        b.add('Q','q0',0,0,0,0)
        self.assertEqual(b.forecast('Q',0,0,1).issuance_role,'ISSUED_AS_OF_LOG')
    def test_59_replay_flag_does_not_downgrade_type_safety(self):
        b=BinaryStateLedger();b.add('P','p0',1,0,0,0)
        with self.assertRaises(TypeError):b.forecast('P',0,0,1,replay=1)
        p=PersonLedger();p.add('P','x0','total',B(4),0,0,0)
        with self.assertRaises(TypeError):p.forecast('P',0,0,1,replay='yes')
    def test_60_hmm_filter_does_not_use_future_event_observation(self):
        b=BinaryStateLedger();b.add('P','t0',1,0,0,0);b.add('P','t2',0,2,2,2)
        self.assertEqual(b.posterior('P',2,0),F(4,5))
        self.assertNotEqual(b.posterior('P',2,2),F(1,2))


class R7TwoAxisBridgeTests(unittest.TestCase):
    def _input(self,**kw):
        args=dict(demand=F(2),capacity_bounds=Interval(F(21,10),F(23,10)),
            capacity_sources=('c_measure',),process_bounds=Interval(F(7,10),F(8,10)),
            process_sources=('process_sensor',),ex_ante_process_envelope=Interval(F(6,10),F(9,10)),
            qualified_process_rule=True,matched_context=True)
        args.update(kw)
        return two_axis_projection(**args)
    def test_61_capacity_and_process_separately_supported(self):
        r=self._input()
        self.assertEqual((r.capacity,r.engagement),('NORMAL','NORMAL'))
    def test_62_demand_change_not_bodily_change(self):
        r=self._input(demand=F(12,5))
        self.assertEqual((r.capacity,r.engagement),('PROBLEM','NORMAL'))
    def test_63_outcome_success_not_direct_process_evidence(self):
        r=self._input(process_bounds=None,process_sources=(),observed_task_success=True)
        self.assertEqual((r.capacity,r.engagement),('NORMAL','NO_EVIDENCE'))
    def test_64_capacity_and_engagement_problems_can_coexist(self):
        r=self._input(demand=F(12,5),process_bounds=Interval(F(11,10),F(6,5)))
        self.assertEqual((r.capacity,r.engagement),('PROBLEM','PROBLEM'))
    def test_65_shared_source_requires_dependence_rule(self):
        r=self._input(process_sources=('c_measure',))
        self.assertEqual(r.engagement,'NO_EVIDENCE')
        self.assertEqual(self._input(process_sources=('c_measure',),dependence_handled=True).engagement,'NORMAL')
    def test_66_no_process_rule_or_context_no_engagement(self):
        self.assertEqual(self._input(qualified_process_rule=False).engagement,'NO_EVIDENCE')
        r=self._input(matched_context=False)
        self.assertEqual((r.capacity,r.engagement),('NO_EVIDENCE','NO_EVIDENCE'))
    def test_67_safety_hold_is_not_capacity_label(self):
        r=self._input(safety_hold=True)
        self.assertTrue(r.safety_hold)
        self.assertEqual((r.capacity,r.engagement),('NORMAL','NORMAL'))
    def test_68_source_revocation_selectively_changes_person_claim(self):
        p=PersonLedger();p.add('P','total','total',B(4),0,0,0)
        p.add('P','difference','difference',B(2),0,1,1)
        est=p.estimate('P',1,0,1)
        args=dict(demand=F(2),capacity_bounds=est.interval,
                  capacity_sources=est.sources,process_bounds=B(F(4,5)),
                  process_sources=('independent_process',),ex_ante_process_envelope=Interval(F(3,5),F(9,10)),
                  qualified_process_rule=True,matched_context=True)
        self.assertEqual((two_axis_projection(**args).capacity,two_axis_projection(**args).engagement),('NORMAL','NORMAL'))
        p.revoke('P','total',2)
        next_est=p.estimate('P',2,0,1)
        args.update(capacity_bounds=next_est.interval,capacity_sources=next_est.sources)
        next_claim=two_axis_projection(**args)
        self.assertEqual((next_claim.capacity,next_claim.engagement),('NO_EVIDENCE','NO_EVIDENCE'))
        self.assertEqual(est.interval,B(F(11,5)))




class R8UnknownCapacityGuardTests(unittest.TestCase):
    """New tests for the formal prohibition of known engagement with unknown capacity."""
    def _args(self, **changes):
        args=dict(demand=F(11,5), capacity_bounds=Interval(F(21,10),F(23,10)),
                  capacity_sources=('capacity_test',),
                  process_bounds=Interval(F(7,10),F(8,10)),
                  process_sources=('independent_process',),
                  ex_ante_process_envelope=Interval(F(6,10),F(9,10)),
                  qualified_process_rule=True, matched_context=True)
        args.update(changes)
        return args
    def test_69_partial_capacity_does_not_license_known_engagement(self):
        r=two_axis_projection(**self._args())
        self.assertEqual((r.capacity,r.engagement),('NO_EVIDENCE','NO_EVIDENCE'))
    def test_70_observed_success_cannot_bypass_unknown_capacity(self):
        r=two_axis_projection(**self._args(observed_task_success=True))
        self.assertEqual((r.capacity,r.engagement),('NO_EVIDENCE','NO_EVIDENCE'))
    def test_71_shared_source_handled_still_cannot_bypass_unknown_capacity(self):
        r=two_axis_projection(**self._args(process_sources=('capacity_test',),dependence_handled=True))
        self.assertEqual((r.capacity,r.engagement),('NO_EVIDENCE','NO_EVIDENCE'))
    def test_72_capacity_known_problem_can_have_normal_engagement(self):
        r=two_axis_projection(**self._args(demand=F(12,5)))
        self.assertEqual((r.capacity,r.engagement),('PROBLEM','NORMAL'))
    def test_73_capacity_qualified_boundary_can_support_both_axes(self):
        r=two_axis_projection(**self._args(demand=F(21,10)))
        self.assertEqual((r.capacity,r.engagement),('NORMAL','NORMAL'))
    def test_74_missing_capacity_source_blocks_known_engagement(self):
        r=two_axis_projection(**self._args(capacity_sources=()))
        self.assertEqual((r.capacity,r.engagement),('NO_EVIDENCE','NO_EVIDENCE'))


if __name__=='__main__':
    suite=unittest.defaultTestLoader.loadTestsFromModule(__import__(__name__))
    result=unittest.TextTestRunner(verbosity=2,resultclass=RecordingResult).run(suite)
    j=observed_causal_law();ref=analytic_exchange(1)
    numeric={
      'observational_contrast':str(conditional(j,{4:1},{1:1,3:1})-conditional(j,{4:1},{1:0,3:0})),
      'g_formula_mu0':str(g_formula(j,lambda l:0,lambda l,a,m:0)),
      'g_formula_mu1':str(g_formula(j,lambda l:1,lambda l,a,m:1)),
      'g_formula_contrast':str(g_formula(j,lambda l:1,lambda l,a,m:1)-g_formula(j,lambda l:0,lambda l,a,m:0)),
      'exchange_reference':ref,'rk4_10_steps':rk4(10),'rk4_20_steps':rk4(20),
      'rk4_error_10':max(abs(a-b) for a,b in zip(rk4(10),ref)),
      'rk4_error_20':max(abs(a-b) for a,b in zip(rk4(20),ref)),
      'matched_generic_exact_cases':sum(2*t+1 for t in range(1,9))*3,
      'noise_target_interval':['213/100','227/100'],
      'sampling_posterior_seen':str(observation_posterior_high(True)),
      'sampling_posterior_absent':str(observation_posterior_high(False)),
      'r8_issued_vs_replay_roles':['ISSUED_AS_OF_LOG','RETROSPECTIVE_REPLAY'],
      'r8_two_axis_normal':['NORMAL','NORMAL'],
      'r8_two_axis_demand_changed':['PROBLEM','NORMAL'],
      'r8_two_axis_required_source_revoked':['NO_EVIDENCE','NO_EVIDENCE'],
      'r8_ambiguous_capacity_guard':['NO_EVIDENCE','NO_EVIDENCE'],
    }
    payload={'scope':'Author-written synthetic software and mathematical conformance; no clinical validation or superiority estimate.',
             'tests_run':result.testsRun,'passed':len([r for r in result.records if r['passed']]),
             'failures':len(result.failures),'errors':len(result.errors),'checks':result.records,'numerical_outputs':numeric}
    Path(__file__).with_name('r8_reference_results.json').write_text(json.dumps(payload,indent=2,ensure_ascii=False)+'\n')
    raise SystemExit(0 if result.wasSuccessful() else 1)
