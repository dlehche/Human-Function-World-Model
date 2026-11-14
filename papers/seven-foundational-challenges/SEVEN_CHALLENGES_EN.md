# Seven Foundational Challenges of Whole-Person Computation: Solutions Proposed by the Human Function World Model

*From Multiscale Human-System Coupling to Individual-State Inference and Future Prediction*

**Lei Che**  
MoveTips Technology (Beijing) Co., Ltd., Beijing, China  
Correspondence: dlehche@gmail.com  
ORCID: 0009-0001-8143-1675

**Theoretical and Computational Methods Preprint · Not Peer Reviewed**  
Revised manuscript R8 · 14 November 2026

## Abstract

Whole-person computation must confront multiscale coupling, history dependence, individual heterogeneity, person–environment–demand interaction, latent-state identification, evidence-qualified cross-domain transfer and causal inference. Building on sixteen antecedent UOHF/HFWM studies, we specify a question-bound solution workflow with native model coupling, evidence qualification, separate capacity and engagement judgments, conditional prediction and dependency-preserving revision. The standard-library reference passes 74 synthetic mathematical and software checks covering bounded noisy targets, conservative two-compartment dynamics, delayed-observation filtering, a stipulated two-stage causal policy, and new distinctions between forecast issuance and retrospective replay and between capacity and episode-specific process evidence. A strong generic closed-form comparator obtains identical answers on 240 exact finite cases; numerical superiority is not established. R8 retains the R7 distinction between prospective log issuance and retrospective replay, separates future projections from event-time filtering, and preserves frozen prediction-source dependencies. An additional regression check blocks a known engagement judgment when demand-bound capacity remains NO_EVIDENCE. A bounded two-axis example demonstrates that changed demand need not imply bodily change, task completion does not identify a bodily process, and withdrawing capacity evidence reopens only dependent claims. All numerical results arise from stipulated dimensionless systems, not biological calibration, individual treatment effects or independent clinical validation. Inherited FF/A/F/N/T formula identities and UOHF semantics are unchanged; real-world validity and incremental value remain open empirical questions.

Keywords: Human Function World Model; whole-person computation; UOHF; model coupling; state estimation; functional capacity; actual functional engagement; active evidence acquisition; trustworthy prediction.

# 1. The scientific problem and the HFWM solution

## 1.1 One person, several legitimate questions

HFWM is intended to connect four kinds of computation about one continuing person: which bodily states and functional relationships are currently supported, which internal and external demands can be met, how the person may change under specified future conditions, and which further observation or warranted action should follow. Medical, physiological, cognitive, psychological, nutritional, behavioral and environmental models supply different computations. The coordinating kernel makes their contributions jointly usable for the same person, time, purpose and conditions \[6–10,16–20\].

The central solution keeps bodily operation, knowledge of that operation and permissible action distinct but computationally connected. Mechanistic models supply candidate trajectories of actual change; observation models interpret devices and records; UOHF supplies stable meanings for demand, capacity and actual engagement; and HFWM organizes qualified outputs into an updatable person-state. The whole person is the subject. Human function organizes relevant judgments without converting personal worth, experience, relationships or every health fact into capacity scores \[10–12,16,20\].

The National Academies of Sciences, Engineering, and Medicine (NASEM) describe digital twins in terms of dynamic counterpart-to-model linkage, prediction and decision-relevant bidirectional interaction \[1, Chapter 2\]. Feedback may be automated, human-mediated or mixed, and updating should occur at a cadence appropriate to the use; a twin need not be an autonomous controller or continuously resample every variable. The report spans models, observations, updating, decisions and sustainability. A declared world-model architecture is not automatically a validated digital twin under this account. Conversely, a useful bounded person-level inference need not await exhaustive digital twinning of every organ.

## 1.2 Prior work and the proposed increment

The complex-systems perspective of De Domenico and colleagues emphasizes mechanistic hypotheses, appropriate dimensional reduction and the conditions under which interacting subsystems can be modeled separately \[2\]. The body-scale systems-biology perspective identifies parameter growth, weak identifiability, insufficient bidirectional coupling, asynchronous observations and computational intractability as connected obstacles \[3\]. These are major precedents: assembling their topics into a new list would not itself establish novelty.

Other foundations are equally important. ICF supplies established functioning-and-context semantics \[21\], and human functioning science already connects bodily capacity with lived activity and environmental conditions \[41\]. Whole Person Modeling has a quantitative, transdisciplinary precedent in mental health \[38\]. Nonlinear identification research addresses states, parameters and unknown inputs \[22\], while quantitative physiology links inverse problems to competing individual explanations \[23\]. Probabilistic digital twins already connect state, observation and action \[24\]. An and Cockrell explicitly responded to NASEM with a critical-illness specification \[32\]. Whole-person scope, integration, feedback and fit-for-purpose modeling are therefore not offered as new discoveries.

The contribution is to develop previously distributed relations and interfaces into an explicit solution workflow. Each scientific difficulty is assigned a target, inputs, computational steps, outputs and a continuation path after failure. Section 3 connects admissible explanations to capacity and engagement judgments; Sections 4–6 specify model composition, kernel scheduling and individual assimilation; Sections 7–8 connect prediction, active inquiry and trustworthy operation; and Section 9 supplies an integrated calculation and falsifiable comparisons. New local notation describes implementation choices without amending UOHF semantics, inherited equation families or production contracts \[8,12,15,17–20\].

The numerical methods and assurance principles have direct antecedents. Probabilistic twins, model composition, experimental design and claim–argument–evidence assurance are not HFWM inventions \[24–28,37,42\]. Model-discrepancy analysis and informative-observation modeling also precede this work \[43,44\]. Contract monitoring and diagnosis for digital-twin-enabled systems provide a particularly close precedent for runtime assumption–guarantee checking \[45\]. Digital system physiology and virtual-human-twin evaluation remain substantive comparators \[39,40\]. HFWM's candidate increment concerns whether demand–capacity–actual-engagement relations make these methods jointly useful for person-level questions, not whether any constituent technique is new.

The assessable increment is the composition of seven independently refutable solution contracts, an execution view connecting native models to qualified person-level claims, and a reproducible reference for timing, dependency and mathematical conformance. No claim is made that this paper invents an ontology, filtering, causal identification, immutable records or modular computing. A generic implementation with equivalent relations is a legitimate comparator. The exact finite comparison in Section 9 found equal answers; empirical gains in judgment quality or maintenance cost remain hypotheses rather than results.

Two 2026 Perspectives on clinically trustworthy digital twins make another close precedent explicit: evidentiary requirements differ for descriptive, predictive, counterfactual and interventional claims; intervention-oriented twins require additional calibration, updating-stability, causal-assumption and decision-consequence assessment \[46,47\]. Both papers have the same author and are not independent clinical experiments. This manuscript therefore does not claim priority for claim-specific validation. Its testable question is whether coupling these evidentiary requirements to demand, available capacity and actual engagement creates additional reproducible person-level value.

## 1.3 Method, source lineage and research status

The method combines a targeted primary-source review, source-version comparison, conceptual type analysis, constructed counterexamples and conditional mathematics. Searches completed on 14 November 2026 used exact titles/DOIs and terms for whole-person models, digital-twin assurance, identifiability, model discrepancy, informative observation, coupling and causal-strategy validation. Publisher and standards sources were preferred. This was not an exhaustive systematic review or independent double-screened synthesis. Full sources were used where accessible; publisher-indexed abstract/excerpt coverage is identified in the accompanying audit rather than presented as full-text access. The sixteen-work lineage \[4–19\] establishes provenance, not sixteen independent validations; \[20\] is a separate computational specification.

Outputs are separated into inherited definitions and equations, manuscript-local research implementations and synthetic checks, and prospective human studies not yet conducted. The accompanying r8_reference.py and test_r8_reference.py reproduce the bounded calculations and 74 named checks in Section 9. No participant data, fitted physiological parameters, clinical intervention effects or validated prospective human forecasts are reported. The Chinese and English manuscripts are editions of one study.

# 2. From coupled complexities to HFWM mechanisms

## 2.1 Mapping difficulties to mechanisms and outputs

The working taxonomy retains seven scientific difficulties and two cross-cutting constraints: computational feasibility and lifecycle credibility. HFWM does not respond merely by naming a module after each difficulty. It specifies the objects entering computation, the methods invoked and the inspectable outputs. Table 1 maps these responsibilities, which the following sections develop rather than leaving them as a list of future topics \[8,10,12,17–20\].

Table 1. HFWM problem–mechanism–output map.

| **Scientific difficulty**           | **HFWM solution mechanism**                                                             | **Inspectable output**                                                    |
|-------------------------------------|-----------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| Multiscale and multisystem coupling | Shared states, eligible ports, strongly connected blocks and joint solution (Section 4) | Consistent trajectories, residuals, coupling error or composition failure |
| Time and history                    | Multirate advance, actual-exposure memory and two-clock replay (Sections 4, 6)          | Horizon-matched estimates, recovery windows and version history           |
| Individual heterogeneity            | Identifiability screening, hierarchical priors and personal calibration (4.3, 6.3)      | Estimable parameters/combinations and personal applicability              |
| Person–environment–demand coupling  | Independent requirements and joint time/assistance constraints (4.4)                    | Demand coverage and plan feasibility without false bodily change          |
| Hidden states and identification    | Admissible explanations, answer projection and discriminating observations (3, 7.4)     | Determinate answer, range or targeted acquisition request                 |
| Cross-domain semantics and evidence | UOHF typing, construct bridges, source qualification and four graphs (5)                | Source-preserving personal claims and actual dependencies                 |
| Causality and counterfactuals       | T4 prediction/T5 causality branches, action gates and sensitivity analysis (7)          | Use-labeled forecast, causal bounds or exploratory scenario               |
| Computational feasibility           | Necessary subgraphs, multifidelity methods and target-error escalation (5, 8)           | Precision–cost record and justified partial outputs                       |
| Lifecycle credibility               | Change-triggered revalidation, F23 replacement, audit and fallback (8)                  | Versioned use eligibility and replayable evidence                         |

A single run may invoke these mechanisms repeatedly. Assistance first changes context and demand coverage, not bodily capacity. Selective revision follows actual computational and evidentiary dependencies: a native forecast may be retained only when its input state, parameters and applicability are unaffected. A changed shared state or common calibration parameter can require recomputing native outputs as well. Thus localization means dependency-correct revision, not a blanket promise that all specialist predictions remain unchanged.

## 2.2 One end-to-end solution chain

For an entry such as difficulty combining work and caregiving after recovery, HFWM retains the report and medical safety information before constructing answerable questions: incompatible scheduling, demand beyond an evidenced capacity range, a problem in episode realization, inadequate recovery opportunity, or a medical explanation still requiring assessment. It retrieves relevant domain models and personal evidence without prespecifying exercise as the solution. Question formation returns a query package identifying subject, interval, demand, conditions and claim type \[10,15,17,20\].

The kernel then traces required evidence and models backward, establishes shared states and temporal connections, and solves relevant trajectories or feasible sets. Source outputs enter capacity, engagement and joint-demand judgments only after construct and applicability checks. Determinate propositions receive affirmative or negative answers. Unresolved propositions retain an explanation set and lead to a further observation that could change the judgment. Actual execution and new evidence return to the same versioned state history.

Human function specifies what a mechanism or observation means for the present internal or external demand; it does not replace that mechanism. Refinement should improve target identification, prediction or decision value. Molecular detail irrelevant to the question may remain unresolved, but relevant feedback, shared conditions and medical risk must not be omitted merely because they lack a capacity label.

## 2.3 Retaining the functional coordinate without reducing the person

The governing definition remains: “Human function is the body’s capacity to be appropriately engaged to meet internal and external demands” \[6,8\]. The Chinese concise formulation is “人体功能，就是身体被正常调用的能力”. Capacity is the potential; actual functional engagement is the occurring bodily realization under specified demands. Neither is the observed outcome alone. Appropriateness is conditional on the person, demand, constraints, acceptable burden and relevant preferences; it does not require maximal output or conformity to one preferred movement pattern.

Internal demands encompass maintenance, regulation, defense, repair, recovery, development and adaptation. External demands arise through activity and environmental circumstances. Governed internal/external task representations in later HFWM work are operational entries into demand, not revisions of the root definition. Disease and surgery can alter requirements, but are not themselves automatically retyped as tasks \[6,10,20\].

The 18-core/104-specific catalogue is a versioned coordinate of capacity identities, not a vector of independent interchangeable scores \[9\]. Clinical findings, psychological experience, nutrition, social relationships and personal goals retain their own meanings. A physiological predictor may operate without an established functional limitation; a functional observation may inform a clinical model only when its input contract supports that use. Rest, assistance and refusal can be legitimate outcomes rather than evidence of dysfunction.

ICF capacity and performance are indispensable precedents, but their qualifiers are not declared identical to UOHF available capacity and actual functional engagement. Observed performance concerns an outcome in context; an engagement claim concerns a bodily process and requires appropriate process-sensitive evidence. Shared vocabulary cannot establish construct equivalence or independent measurability. A person remains a whole person regardless of impairment, assistance or an inability to express a preference \[6,8,16,21,41\].

## 2.4 The seven difficulties are not seven independent software modules

The seven difficulties are related research questions, not seven enclosed components of the body. Multiscale mechanisms determine which latent states can alter the target; history affects identifiability; heterogeneity limits the transfer of population parameters; context and demand can alter feasibility without bodily change; and cross-domain evidence determines whether a causal claim applies to a particular person. HFWM therefore does not sequentially execute seven “complexity models”. It compiles the necessary domain models, observations, relations, and validation obligations from a declared question \[1–3,10,15,20\].

Any claim of scientific resolution requires at least four non-substitutable kinds of evidence: (i) correct object types and semantic scope; (ii) executable computation or inference rules; (iii) an independent reference matched to the intended use; and (iv) valid failure behavior under evidence withdrawal, conflicts, model mismatch and distribution shift. This study provides limited constructions and reference code for the first two, but only evaluation contracts and some inspectable checks toward the latter two. Real-human validity, predictive calibration and external transportability remain unestablished.

# 3. How HFWM infers person-state from limited evidence

## 3.1 Separate real capacity, its estimate and episode process

The formal framework distinguishes the real capacity domain from its evidence-supported estimate \[8\]:


$$
\mathcal{C}_{t}^{\text{real}} = \Phi_{\text{ontic}}\left( X_{t},H_{t} \right),\quad\quad{\widehat{\mathcal{C}}}_{t} = \Phi_{\text{epistemic}}\left( Y_{0:t} \right).
$$


*Inherited equation FF-(1), reference \[8\].*

Here $X_{t}$ denotes the latent or modeled person state, $H_{t}$ the relevant history and $Y_{0:t}$ the observations used by the stated estimator. The two mappings perform different roles. The first denotes dependence in the represented reality; the second denotes an inferential procedure. Neither supplies calibrated parameters by definition. For delayed records, the two-clock interfaces in Section 6 restrict the evidence available to the estimator.

Possible engagement patterns are specifications rather than already occurring processes:


$$
\Sigma_{t}^{\text{real}}(p,d,k) = \Gamma_{\Sigma}\left( \mathcal{C}_{t}^{\text{real}},X_{t},d,k \right).
$$


*Inherited equation FF-(2), reference \[8\]; corresponding architecture equation F07 \[20\]. In this equation,* $k$ *means context.*

An actual process $a_{\text{obs}}$ may be evidenced as instantiating a pattern. A predicted response, a compatible possible response and an observed response remain different objects. This prevents two opposite errors: treating a possible pathway as an event, and treating one observed event as proof of the entire capacity domain.

This gives the first concrete method: estimate capacity from qualified observations and domain interpretation rules, then compare that estimate with independently defined demand. For a monotone, commensurate dimension, inherited F15 supports coverage when a valid lower bound L≥q and insufficiency when a valid upper bound U\<q; the remaining region is unresolved. One successful test may establish a lower bound, not insufficiency for higher demands. Without an outer bound, additional evidence is needed. Multidimensional comparisons use the inner and outer feasible sets of F16 and retain non-compensable conditions \[20\].

Engagement follows the separate F18–F19 route: bind the same demand and episode window; obtain an applicable capacity reference, process-sensitive evidence and an ex-ante criterion; and examine whether the observed realization lies in the admissible set. Capacity insufficiency and inappropriate engagement can coexist with separate support. Assistance, success, pain or movement appearance does not decide the result automatically. The two routes return specific capacity and process conclusions, their supporting evidence and the next gap, rather than a global statement that the person is unknown. Under the inherited double-axis runtime contract, if demand-bound capacity remains NO_EVIDENCE, even compatible process observations cannot license a known engagement grade. The process observations remain recorded, and the unresolved capacity claim must be stated explicitly.

## 3.2 Use inherited DHR to connect potential, realization and acceptable results

The inherited criterion is:


$$
\text{DHR}^{\text{ontic}}(p,d,t,k) = 1 \Leftrightarrow \exists\sigma \in \Sigma_{t}^{\text{real}}(p,d,k) \cap \mathcal{A}_{\text{pre}}^{\Sigma}(p,d,t,k):
$$


$$
\text{Access}_{t}(\sigma \mid p,d,k) \geq r_{\min}\quad\text{and}\quad E_{t}^{\text{pot}}(\sigma) \cap \mathcal{E}^{\text{*}}(p,d,t,k) \neq \varnothing.
$$


*Inherited equation FF-(3), reference \[8\]; architecture equation F08 \[20\] uses* $\mathcal{E}^{\text{acc}}$ *for the acceptable-result set.*

The criterion states that a realizable, accessible and ex ante appropriate pattern is compatible with an acceptable possible result. The constraints must be defined independently of the outcome used to assess them. The intersection with an acceptable-result set does not establish a calibrated probability of successful completion, and the access threshold is not automatically an outcome-success probability. A robust or probabilistic claim requires an additional, independently justified outcome model \[15,20\].

Failure to find a pattern is not proof that none exists. Conversely, finding an algebraically feasible pattern does not show that a person can reliably enter it. This difference directs research toward accessibility, repeated observations and explicit reliability assumptions rather than retrospective success labels. It also means that generic feasibility, DHR and operational capacity judgments must not be collapsed into one Boolean field.

## 3.3 Solve the target answer before choosing further observations

For declared situations $s$ and queries $q$, the earlier necessity analysis establishes the answer-preservation requirement:


$$
r\left( s_{1} \right) = r\left( s_{2} \right)\  \Rightarrow \ J_{q}\left( s_{1} \right) = J_{q}\left( s_{2} \right),\quad\text{for every declared }q.
$$


*Inherited condition N-(8), reference \[15\], with its fixed-representation assumptions.*

The representation includes all information accessible to the answer procedure. Under the stated set-theoretic assumptions, the condition characterizes whether an exact decoder exists. It does not establish an efficient algorithm, a sample-complexity bound or clinical accuracy. Adaptive access requires the query-specific transcript formulation given in the source, and stochastic observations require the corresponding distributional argument \[15\].

HFWM turns non-identifiability into an evidence-acquisition problem. If two nonnegative dimensionless contributions sum to 4, both (4,0) and (2,2) remain compatible, so the first contribution is not determined. An independent qualified channel measuring a difference of 2 permits the equations “sum 4, difference 2” to yield (3,1). The first contribution is now identified as 3. The new observation helps because it separates target-relevant explanations; another measurement of the same sum need not do so. This is the basis of the integrated calculation in Section 9, not a universal equation for the body.

Within a specified dynamical model, state observability asks whether the relevant state can be recovered from available input–output trajectories; structural parameter identifiability asks whether ideal observations uniquely determine the parameterization, and may be local or global. Practical identifiability concerns what finite, noisy data support. Unknown inputs can defeat any of these inferences \[22\]. These properties differ from representation sufficiency for a query. A bounded target may remain identifiable when some parameters do not; alternatively, a set of admissible answers may be the appropriate output. A narrow posterior produced by a strong prior is not, by itself, evidence that the data identified the mechanism \[1,23\].

## 3.4 An admissible-explanation and target-consistency procedure

As one implementation of F03–F04 and T2–T3, restrict the model family, parameter ranges and state trajectories relevant to the question. Let ζ denote a model, its parameters and a state trajectory. The following research-level explanation set uses Dyn for satisfied dynamics and coupling constraints, ObsOK for compatibility with qualified evidence under declared error and observation windows, and Applicable for target-use and personal applicability. These predicates require actual rules or numerical checks rather than three default truth values.


$$
\mathfrak{S}_{q}\left( k_{know} \right) = \{\zeta = \left( m,\theta,X_{\left\lbrack t_{0},t \right\rbrack} \right):m \in \mathcal{M}_{q},
$$


$$
{Dyn}_{m}(\zeta) = 0,\ ObsOK\left( \zeta,E_{p, \leq k_{know}} \right),\ {Applicable}_{q}(\zeta)\}.
$$


*R2-M1. Research explanation set implementing inherited FF/F/T roles; not a new ontology object.*

For a nonempty admissible set, the same target evaluator yields an answer set. A binary answer is determinate within the stated model class only if all admissible explanations agree. Certified infeasibility of that class indicates model–evidence incompatibility, not biological incapacity. An empty output from a timed-out or incomplete search is instead COMPUTATION_LIMITED; it is not a proof that the admissible set is empty. Structural-discrepancy alternatives and observation-model uncertainty must be included when material, because agreement under an incomplete model class can be spurious \[15,22,23,43\].


$$
\mathfrak{J}_{q}\left( k_{know} \right) = \{ J_{q}(\zeta):\zeta \in \mathfrak{S}_{q}\left( k_{know} \right)\},\quad\mathfrak{S}_{q}\left( k_{know} \right) \neq \varnothing.
$$


*R2-M2. Target-answer projection of a nonempty explanation set, conditional on the declared model class.*

An executable solution uses exact enumeration for a declared finite class, verified interval/constraint methods, or a justified outer enclosure of admissible states. A claim true throughout an enclosing nonempty domain is supported conditionally; a partial sample is not an enclosure. In particular, all sampled particles agreeing does not certify an unsampled alternative absent. When only a posterior credible region is used, report its probabilistic status and calibration rather than calling it the certain true domain. The reference polytope in Section 9 is bounded and linear, so exact rational vertex enumeration is exhaustive for its linear targets; that property does not transfer to arbitrary nonlinear human models.

## 3.5 Identifiability must support warranted positive claims as well as explicit unknowns

HFWM inference cannot stop when a model contains a named capacity node. For question q, the target proposition, tolerance and admissible person-specific evidence must first be fixed. The procedure then asks whether candidate states indistinguishable under current observations require different answers. If states differ but their answers agree, a positive claim may be licensed within the declared model class. If the answers differ, it returns a target interval, competing explanations and discriminating observations. Correctness should be scored against independent references or transparent constructed ground truth—not agreement with HFWM outputs \[15,19,22,23\].

The research objective is not indiscriminate abstention; it is to reduce both unwarranted certainty and unnecessary withholding of supportable conclusions. Construct validity, unit-compatible demand comparison and process-sensitive independent evidence remain necessary. Identifying a numerical state variable by a new observation does not automatically identify a functional capacity, its actual engagement, or a causal pathology.

# 4. How HFWM performs multiscale and multisystem computation

## 4.1 Bind native dynamics to one person-instance

The inherited HFWM transition interface is reproduced without changing its arguments:


$$
X_{t + \Delta t} = F_{v}\left( X_{t},T_{t},D_{t},a_{t},u_{t}^{exec},k_{t},H_{t},\omega_{t};\Delta t \right)
$$


*Inherited architecture equation F01, reference \[20\].*

The arguments distinguish state, tasks, demands, actual engagement, executed action, context, history and unobserved disturbance. F01 is a transition interface, not a fitted biological law or a claim that documenting a task changes the body. Endogenous regulation continues without a recorded task. Actual engagement is generally endogenous: the chosen model must resolve its dependence on state, demand and control rather than treat it as an arbitrary independent intervention. Only actual exposure belongs in the executed-action argument. An order, a plan and a completed action remain distinct \[10,20\].

Modules are connected by computational role: physiological modules supply state changes and observables; cognitive or behavioral modules supply their scoped processes or outcomes; demand modules supply task conditions; and functional-interpretation modules qualify links from these outputs to capacity and engagement claims. Differential equations, stochastic state spaces, learned dynamics and rules can coexist. Before entering a coupled plan, each module supplies input variables, state ownership, output semantics, initialization, horizon and uncertainty information \[12,20,24–26\].

## 4.2 Shared variables and bidirectional coupling

HFWM implements “one state, several modules” through F21–F22. It first registers a unique shared-state identity or an explicitly joint estimate, checks units, spatial coordinates, time windows and boundary conditions, and then couples native equations with interface constraints. Physiological ports exchange physically meaningful quantities; information ports exchange evidence, events or constraints. Boundary conditions superseded by the connection are removed rather than duplicated, and statistical dependence from shared observations is retained \[20,25,26\].

A purely algebraic witness distinguishes component executability from joint consistency. Module A returns its input plus one; module B has the same rule. Both component maps are well defined. A same-instant connection of each output to the other’s input requires a value to equal itself plus two, so the joint equations are inconsistent. This does not demonstrate two empirically accurate organ models; it demonstrates a possible composition failure. Adding a delay changes the mathematical model and needs independent justification. Inconsistency, solver nonconvergence and biological infeasibility must therefore be reported separately \[12,20,26\].

Execution order follows strongly connected components of the computational dependency graph rather than a list of disciplines. Acyclic components execute in order; mutually dependent same-time modules use a declared simultaneous, implicit or iterative solution; cross-time feedback advances with justified delays. Outputs pass residual, conservation where applicable, numerical-error and intended-use checks before propagation. In the failed example above, the response is to repair interface assumptions or replace the composition, not silently introduce a one-step delay.

A solvable algebraic construction illustrates the positive path: a=0.5b+1 and b=0.25a+1 yield a=12/7 and b=10/7. Substitution gives zero residuals, and the feedback-gain product is 1/8, so the corresponding simple iteration converges. This shows how a consistent solution follows from specified coupling contracts, not that these equations describe organs. Real multiscale models undergo the same interface and numerical checks followed by separate biological validation.

## 4.3 Personalize through identifiable parameters and hierarchical calibration

Personalization first separates the person's observations from population priors, then identifies which parameters or combinations the target can support, estimates them in a locked development window, and tests prediction on later independent observations. Population priors and shared hyperparameters must be fitted without test-person or future-outcome leakage. Practical uncertainty, parameter correlations and sensitivity to plausible priors are retained. A request to perform a task selects a question; it does not supply personal physiological parameters \[1,20,22,23,43\].

Adaptation is updated separately at state, parameter and model-structure levels. Short-term variation enters state estimation; repeated personal differences checked against measurement and exposure enter parameter calibration; persistently unexplained residuals trigger alternative-structure comparison. Replacement still obeys F23. This adds personal information incrementally rather than letting free parameters absorb sensor drift, unknown medication exposure or erroneous coupling and produce good fit without reliable forecasts.

Calibration must also represent disagreement between the chosen simulator and the physical process, rather than forcing every residual into a personal parameter. A useful domain-specific form is:


$$
y_{i} = g_{m}\left( \theta_{p},u_{i} \right) + \delta_{m}\left( u_{i} \right) + \varepsilon_{i}.
$$


*R5-K1. Domain calibration with explicit discrepancy; i indexes observations and u_i denotes a declared model input, not an automatic causal intervention \[43\].*

Here g_m is the chosen model, θ_p personal parameters, δ_m a discrepancy function and ε_i measurement noise. Without restrictions, g_m(θ_p,u_i) and δ_m(u_i) can compensate each other. In the reference witness y=θ+δ, pairs (1,0) and (0,1) have the same y; fitting alone identifies neither. HFWM therefore compares justified discrepancy classes and priors, reports identifiable combinations, and requests independently discriminating observations. Flexible discrepancy can improve prediction while weakening parameter interpretation. It does not follow that the person is fully identified because an optimizer converged.

## 4.4 Multiple time scales, joint demands and recovery

Fast processes retain their own integration steps while slow processes update over appropriate observation windows. Exchange points preserve state/flux consistency, and events trigger reassessment of time-scale separation and interpolation. F09–F10 evaluate joint demands using time, assistance and validated resource constraints. Two tasks each requiring 40 minutes within the same 60-minute window may be feasible separately but not jointly. Verified assistance reducing one person-specific time requirement to 20 minutes can make the joint schedule feasible without changing capacity estimates. The resource is clock time, not an invented whole-body energy score.

F20 evaluates recovery against a domain-defined usable-state set and maintenance window, retaining actual exposure, intervals and repeated demands. Sparse observations support only their corresponding windows or censoring bounds, not uninterrupted recovery. Internal regulation and external tasks are solved jointly when scientifically supported shared states exist. Without a justified resource-coupling model, the system returns plan conditions and gaps rather than adding all capacities to substitute for missing physiology \[20\].

## 4.5 Nonlinear feedback and changing mechanism structure

An adaptive human model must permit candidate changes in mechanism structure rather than allowing personal parameters to absorb every unexplained residual. As one local research implementation of F01 and F21–F23, m\_{p,t} denotes a mechanistic regime within a declared family of domain models. A person may enter different regimes as actual bodily processes change. Switching is a hypothesis about bodily operation, not an event automatically caused by the arrival of evidence. A person-level regime claim requires domain support, protocol stability, predictive comparison among alternative structures, and version review \[2,3,20,39\].


$$
X_{p,t + \Delta} = F_{m_{p,t}}\left( X_{p,t},D_{p,t},C_{p,t},A_{p,t};\theta_{m_{p,t}},W_{p,t} \right).
$$


*Research extension R3-X1; no change to inherited FF/A/F/N/T equations.*


$$
m_{p,t + \Delta} \sim \mathcal{K}\left( \cdot \mid m_{p,t},X_{p,t},A_{p,t},C_{p,t} \right).
$$


*Research extension R3-X2; no change to inherited FF/A/F/N/T equations.*

R3-X1–X2 are candidate state-space realizations. The first part advances a candidate physical state under a specified regime, and the second part declares a hypothesis about regime transition. Neither replaces F01 or claims a fitted or validated regime-transition kernel for human biology. If changes can also be explained by protocol, workload or missingness, those alternatives must remain visible. Evaluation should compare a fixed-structure model with changing parameters, a changeable-structure model, and a strong no-switch baseline on prospectively withheld observations.

## 4.6 Connecting internal physiological regulation to external life demands

To avoid treating “1 + N joint solution” as a software slogan, consider a bounded post-illness return-to-work question involving cardiopulmonary response, task load and recovery. Circulatory, respiratory and task models retain their native variables and validated purposes. Typed links exchange physiologically interpretable flow, gas-transport or boundary-condition quantities when scientifically supported. The task model specifies duration, load, assistance and recovery windows; it never creates an individual’s physiological parameters from a task name. This example is a model-adaptation contract, not a validated forecast for a particular patient.

**Box 1. Model-adaptation and validation contract for future coupled physiological research (not executed).**

| **Model or relation**                | **Native input/output**                                                             | **HFWM interface responsibility**                                              | **Required independent test**                                                  |
|--------------------------------------|-------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| Circulatory / respiratory domain     | Qualified pressure, flow, oxygenation and time-window variables                     | Exchange dimensioned comparable ports and boundary conditions; retain feedback | Conservation/residuals, population applicability, coupling, native validity    |
| Task and environment                 | Work/care time, loading, device, assistance and contextual conditions               | Specify external demands; do not invent bodily capacity evidence               | Joint feasibility and false recovery attribution under added support           |
| UOHF relations and personal evidence | Capacity identities, demand specifications, measured facts and process observations | Qualify native output for demand–capacity–engagement claims; preserve unknown  | Construct bridge, evidence dependence, transfer, professional authority        |
| Prediction and feedback              | State, observation policy, executed actions and personal goals                      | Keep T1–T5 and F05 distinct for updating, forecasting and action               | Independent future endpoints, causal identification, calibration, risk, burden |

Independent evaluation should show that native models retain their domain-specific validity; coupling satisfies prespecified units, conservation where applicable and numerical residual criteria; shared states are not double-counted; and a bidirectionally coupled model achieves a prespecified improvement for named outcomes over disconnected or one-way alternatives under equal data and computational budgets. If it does not, coupling increased complexity without proven value. Misfit, nonconvergence or extrapolation retains qualified native outputs but blocks downstream personal forecasts dependent on invalid coupling.

## 4.7 Executed conservative exchange and multiple time scales

To test a genuine dynamic connection in addition to the algebraic example, the reference implements two nonnegative, dimensionless compartments exchanging the same flux with opposite signs:

${\dot{c}}_{1} = - g\left( c_{1} - c_{2} \right) - \ell c_{1},$

${\dot{c}}_{2} = + g\left( c_{1} - c_{2} \right) - \ell c_{2}.$

*R5-D1. Synthetic exchange–loss ODE. g=0.5, ℓ=0.1, c₁(0)=3 and c₂(0)=1; all values and time units are stipulated, not physiological.*

The shared interface enforces d(c₁+c₂)/dt=−ℓ(c₁+c₂), while the difference decays at rate 2g+ℓ. The independent analytic solution is c₁(t)=2exp(−0.1t)+exp(−1.1t), c₂(t)=2exp(−0.1t)−exp(−1.1t). Fourth-order Runge–Kutta over t∈\[0,1\] gives maximum-component errors 4.8970×10⁻⁷ with 10 steps and 2.9233×10⁻⁸ with 20 steps. A wrong sign in the shared flux fails the conservation check; an oversized explicit Euler step can create a negative state even though the analytic system stays nonnegative, and is rejected as numerical failure.

This implements port balance, shared-state propagation and a two-rate numerical check. It does not demonstrate molecular-to-organ coupling, adaptive biological networks or a calibrated cardiopulmonary model. A real HFWM adapter must preserve the same invariants with actual domain variables, parameter evidence and independently established output accuracy.

# 5. The HFWM kernel: from question to executable plan

## 5.1 Organize computational responsibilities through 1 + N recursion

The architecture remains:


$$
\mathcal{W}_{v} = \left( \mathcal{K}_{v},\mathcal{G}_{v},\{\mathcal{M}_{\alpha}\},\mathcal{C}_{v} \right)
$$


*Inherited architecture equation A01, reference \[20\].*

$K_{v}$ is the coordinating kernel, $G_{v}$ the typed model network, $M_{\alpha}$ a model definition and $C_{v}$ the composition/evolution contract. Recursive composition follows A02. This notation describes organization, not numerical addition. Different people can use the same model definition without sharing mutable personal states \[12,20\].

The kernel compiles a user or professional entry into scoped computational questions, matches applicable outputs in the model registry, traces input, evidence and feedback dependencies backward, instantiates personal states and produces a solution plan. Each model is executed by its qualified implementation. The kernel manages when it is invoked, the basis for invocation, the meaning of its output and the conditions under which that use expires. A physiological prediction can therefore run independently, while its reuse for work capacity or internal-regulation judgment undergoes additional semantic and evidentiary checks \[12,17,20\].

Four graphs perform distinct operations: composition expands models; computation establishes exchange and coupled blocks; evidence records source facts and derivations; demand–capacity interpretation selects relations relevant to the present question. New evidence revises declared dependencies, not arbitrary knowledge edges; physical feedback is solved computationally, not counted as reciprocal independent evidence. Functional Bridge supplies qualified reference knowledge, not individual diagnosis. Cross-institutional record linkage needs an independent identity-resolution assessment: when subject correspondence is uncertain, records must remain isolated rather than being merged on matching names or database identifiers alone \[16–17,20\].

CellML, FMI and provenance standards provide reusable infrastructure for model description, exchange and lineage \[25–27\]. FHIR can preserve clinical observations and their source context \[28\]. The proposed functional organization must demonstrate an increment beyond capable implementations of these standards, not compare itself only with disconnected dashboards.

## 5.2 Return results, warrants and the next step together

The input package fixes person, question, target time, knowledge cutoff, demand, context, permissions and versions. The output is not merely generated prose: it is a typed collection of native model outputs, capacity conclusions, actual-process or engagement conclusions, target forecasts, permissible actions and unresolved questions. Each carries sources, computational paths, applicability boundaries, uncertainty and withdrawal dependencies. The Body Function Report renders that snapshot rather than conducting a second inference \[13,17–20\].

Execution checks semantic eligibility, solvability of the composition, target identifiability, temporal/error conditions and validated intended-use scope separately. A physiological-module timeout restricts dependent forecasts. An ineligible capacity reference leaves observations and independent medical findings intact while reopening dependent engagement judgments. A safety hold changes permissible action without deleting established facts. These branches specify how useful results continue rather than turning insufficient evidence into global refusal.

Each check requires an executable rule, numerical criterion or named human responsibility; a review field is not a review. Valid inputs should produce affirmative conclusions with warrants. Missing inputs should produce the specific missing object, conclusions that remain valid and a feasible evidence-acquisition route. We call this result a question-relative argument record. It reuses existing assurance principles rather than defining another ontology \[37\].

The testable increment concerns whether this organization makes correct conclusions and revisions more reusable, not the mere presence of provenance. A capable generic engine may represent the same relationships. Evaluation therefore matches information, domain algorithms and curation costs when comparing judgments, updates, latency and maintenance burden. It permits benefits for some questions as well as no added benefit.

## 5.3 Select the necessary subgraph and control expansion

Selective computation traces strong dependencies backward from requested outputs, then includes shared states, feedback loops and material safety conditions to form a closure relative to the current model graph. For each optional module, specify which target guarantees survive omission. If an output approaches a threshold, model mismatch increases or new demand changes the use, expand the subgraph or increase fidelity. If the budget is exhausted, return an explicitly computation-limited result and the conclusions that remain supported \[1,12,20,33\].

The procedure does not promise to discover every hidden bodily dependency. It operationalizes sufficiency within a declared model class and tests that coverage using sensitivity analysis, omitted-variable scenarios and external validation. Changed questions trigger plan recompilation while preserving personal history and native results. Expanding the capacity catalogue does not require recomputing the whole body for every query.

## 5.4 Reference solution workflow

Algorithm 1 is a research-level execution specification referencing inherited interfaces. It introduces no production fields, permissions or second reasoning engine. Each stage produces an explicit artifact and may be revisited after new evidence; not every request must execute every module.

Algorithm 1. Reference HFWM question-to-result execution chain.

| **Stage**              | **Inputs and computation**                                                   | **Product and continuation**                                             |
|------------------------|------------------------------------------------------------------------------|--------------------------------------------------------------------------|
| 1 Bind the question    | Person, target/knowledge times, demand, context, use and authority           | Query package; independent urgent safety question takes priority         |
| 2 Qualify inputs       | T1 and measure–construct–claim checks with source versions                   | Eligible inputs and exact gaps; preserve source facts                    |
| 3 Compile dependencies | Match models; expand four graphs; include shared states and feedback         | Finite solution subgraph; missing strong dependencies limit targets      |
| 4 Solve jointly        | Initialize; screen identification; apply F21–F22 and observation constraints | Consistent trajectory/explanation set; localize conflict or change model |
| 5 Update the person    | F03–F04 and T2; incremental assimilation or checkpoint replay                | New state version; issued forecasts remain frozen                        |
| 6 Form judgments       | Capacity–demand comparison; process evidence; joint-task constraints         | Affirmative, negative or unresolved warranted conclusions                |
| 7 Forecast and select  | T4 propagation; T5 when eligible; F05 and active inquiry                     | Scoped forecast, permissible action or next observation                  |
| 8 Check quality        | Target error, intended use, numerical and safety conditions                  | Accept, escalate fidelity, locally fall back or suspend                  |
| 9 Record feedback      | Actual action, result, provenance, version and dependencies                  | Report projection and reassessment; no independent report inference      |

## 5.5 The nine-step workflow requires end-to-end execution

The bounded implementation realizes eligible evidence selection, exact target-bound calculation, append-only source-version events and forecast snapshots. It does not implement every module in Algorithm 1. Public API collections are read-only tuples of frozen records, and export returns a copy. Observed records must satisfy event time ≤ arrival time ≤ knowledge time; knowledge events are strictly ordered within each person's reference stream, so later writes cannot change an earlier cutoff. Corrections use a new source identity and a revocation event rather than destructive overwrite. This is API-level conformance, not cryptographic tamper resistance or production transaction control.

# 6. How HFWM assimilates asynchronous evidence and updates over time

## 6.1 Link measurements to the correct time and construct

The inherited observation model is:


$$
Y_{k} = O_{v_{k}}\left( X_{I_{k}},\pi_{k},k_{k},\varepsilon_{k} \right)
$$


*Inherited architecture equation F02, reference \[20\]. The subscript* $k$ *indexes observations here; it is not the knowledge cutoff of T1–T5.*

The ingestion procedure registers person, source, protocol, units, event interval and arrival time before an observation model yields a scoped measure. Measurement qualification, construct transfer and personal-claim qualification are checked separately: accurate measurement of a signal does not independently establish a capacity or mechanism. Qualified results constrain the corresponding trajectory window. Ineligible results retain their original records and failure reasons rather than becoming zero values or bodily deficits \[19,29\].

Asynchronous channels enter the same dynamic model through their own observation operators and sampling windows instead of being forcibly interpolated to one frequency. Instantaneous values, window averages, questionnaire recall and executed interventions retain their actual temporal meanings. Non-wear, non-collection, invalidity, censoring and measured zero remain distinct. Outliers are evaluated against artifact and actual-event explanations using domain rules rather than all being discarded, which could erase rare changes.

## 6.2 Two clocks and separate update operations

The temporal specification uses $t$ for event/target time and $k$ for the information-availability cutoff \[18\]. Its $S_{p,t}$ denotes the underlying person state, while $B_{p,t \mid k}$ is an evidence-conditioned estimate. In discussion outside the inherited formulas, we use $k_{\text{ctx}}$ for context and $k_{\text{know}}$ for knowledge time. This is notation disambiguation, not a change in ontology. Appendix A also distinguishes the observation index in F02.

T1 qualifies the accessible evidence, T2 updates the estimate, and T3 produces a question-relative judgment. T2 is retained as:


$$
B_{p,t \mid k}: = Update\left( B_{p,t \mid k^{-}},\Delta E_{p,k},\Delta D,\Delta C,\Delta O,\Delta V;\text{specified state and dependency model} \right).
$$


*Inherited temporal interface T2, reference \[18\].*

The delta evidence is newly available evidence or a change in its qualification, not the entire historical dataset appended repeatedly to an existing posterior. Alternatively, a system may recompute the full history from a declared prior. New knowledge can revise an earlier estimate without implying a biological transition at the upload time. Forecasts already issued remain frozen for evaluation even when later evidence improves retrospective reconstruction.

## 6.3 Select an assimilation algorithm and calibrate the person model

HFWM specifies algorithm selection rather than a universal filter. Linear state models with applicable Gaussian-error assumptions can use Kalman-type updating. Nonlinear multimodal problems can use particle or multimodel inference with degeneracy checks. Longer asynchronous windows can use smoothing or variational estimation with explicit observation operators. Where credible error bounds exist without a probability distribution, Section 3.4 supports set propagation and intersection. The method, assumptions, initialization and numerical failure conditions are stored with the personal run \[1,22–24\].

After new qualified evidence arrives, propagate using model dynamics to the observation’s target time, correct with its measurement likelihood or error set, and update conclusions that depend on the revised state. Delayed evidence revises earlier estimates through smoothing or checkpoint replay and propagates affected current estimates. Issued forecast snapshots remain unchanged. Repeated or correlated sources require conditional likelihoods or a joint-noise model; the same observation cannot be counted as another independent sample.

A failed fit can reflect missing inputs, model discrepancy, incorrect sampling assumptions or a numerical failure; these require different remedies. Model replacement or a changed shared parameter reopens dependent claims according to the computation and evidence graphs. Retaining an unaffected specialist output requires its own inputs and applicability to remain valid. Merely storing source provenance cannot establish statistical independence, construct validity or the correctness of a physiological mechanism \[20,28,43,44\].

## 6.4 A mathematical update implementation and withdrawal path

When a probabilistic method is appropriate, the following is a conventional implementation of F04. Old and incremental evidence enter once each, and the likelihood conditions explicitly on old evidence to retain source dependence. ζ remains the model–parameter–trajectory explanation of Section 3.4. Appropriate priors, likelihoods and a nonzero normalizing constant are required. This is a Bayes-update implementation within HFWM, not a new physiological equation \[20,24\].


$$
p\left( \zeta \mid \mathcal{E}^{old},\Delta\mathcal{E} \right) \propto p\left( \Delta\mathcal{E} \mid \zeta,\mathcal{E}^{old} \right)\, p\left( \zeta \mid \mathcal{E}^{old} \right).
$$


*R2-M3. Conditional Bayes implementation option for F04; withdrawal requires recomputing affected factors.*

Evidence correction must not be implemented by dividing an already compressed posterior by a guessed likelihood. Rebuild the affected estimate from a locked prior and the effective source versions, or use a separately verified reversible update. Multiple summaries of one observation contribute through their joint derivation, not independent likelihood factors. The supplied ledger stores versions and replays a small exact feasible-set estimator; it is not a general Bayesian smoother. Historical reports and previously issued forecast snapshots remain separate from corrected retrospective estimates.

## 6.5 Actions can change the observation process

When clinical or personal decisions alter monitoring, the occurrence and timing of observations can be informative about the state. The solution specifies both the observation process and the measurement conditional on being observed, instead of treating every extra record as an extra independent physiological event. Joint analysis of informative observation times is established prior work \[31,44\]. The earlier compact R3-O1 notation is retained only in Appendix B as a historical research expression; the execution specification below explicitly separates sampling occurrence, arrival and source qualification.

A sampling schedule chosen by a clinician, the unobserved bodily state and previous observations may jointly affect whether a measurement is taken. Its value and timestamp are not automatically exchangeable with routinely sampled records. A known observation model can enter the likelihood; an unknown selection mechanism must remain a sensitivity or identification problem rather than being cured merely by adding an observation-policy field.

A minimal counterexample holds the bodily state constant while changing a policy from one observation in four intervals to three in four: record count rises without bodily change. Conversely, actual deterioration may prompt more measurement, generating a misleading association between monitoring intensity and apparent risk. Forecast evaluation should freeze both prediction origin and the observation policy available at that time, then score calibration under later ascertainment shifts.

For a given event-time window, R4-O1 models whether sampling occurs from pre-decision information and permitted current-state dependencies. R4-O2 separately states whether that record has arrived and satisfies source qualification by the knowledge cutoff. The variable V^meas denotes eligibility of the source record, not independent validation of a downstream capacity or clinical decision. Arrival metadata never permits a future event to be silently admitted as an observed historical fact.


$$
P\left( R_{p,t}^{sample} = 1 \mid H_{p,t}^{pre},A_{p, < t}^{exec},C_{p,t};\psi \right)
$$


R4-O1. Sampling occurrence under pre-decision history; operational refinement of the archived R3-O1 shorthand, not a change to F02.


$$
R_{p,t \mid k}^{avail} = R_{p,t}^{sample}\,\mathbf{1}\{\tau_{p,t}^{arr} \leq k\}\,\mathbf{1}\{ V_{p,t \mid k}^{meas} = 1\}
$$


R4-O2. Measurement availability and eligibility at knowledge cutoff k.

This separation preserves F02 and T1–T5. A missing arrival does not imply that sampling did not occur, and a valid observed measurement is not by itself a validated whole-person claim. Prospective evaluation must freeze the origin, target time, evidence cutoff, model version and permitted development data. The reference code reconstructs data-eligible forecasts, but does not provide a trusted wall clock proving that a real-world forecast was issued prospectively.

## 6.6 When sampling or non-sampling changes the state estimate

For one monitoring window with sampling fully ascertained, let r_t∈{0,1}, ρ_t(ζ)=P(R_t^sample=1\|ζ,H_t^pre,ψ), and f_t be the conditional density of the recorded value. A joint likelihood contribution is:


$$
\mathcal{L}_{t}(\zeta) = \rho_{t}(\zeta)^{r_{t}}\,\left\lbrack 1 - \rho_{t}(\zeta) \right\rbrack^{1 - r_{t}}\,\left\lbrack f_{t}\left( y_{t} \mid \zeta,R_{t}^{sample} = 1 \right) \right\rbrack^{r_{t}}.
$$


*R5-O3. Sampling-event and conditional-value likelihood. For r_t=0 the value factor is omitted, not evaluated at a missing value. This is a standard joint-model factorization, conditional on a justified observation model \[44\].*

With prior P(high)=1/2 and stipulated sampling probabilities 3/4 in the high state and 1/4 in the low state, observing that sampling occurred gives posterior P(high\|sample)=3/4; knowing that no sampling occurred gives 1/4. These exact calculations show why record occurrence can change an estimate. They do not learn the sampling mechanism from the same records. If the mechanism is unrestricted, two population laws can give identical recorded data yet risks 1/4 and 3/4; the reference includes this non-identification counterexample.

At a knowledge cutoff, an unreceived record is not the r_t=0 branch. Unknown sampling occurrence, delayed arrival and censored follow-up need their own observation/arrival model; a deadline-crossing delay may itself be informative. When the value has not arrived, integrate over its unobserved value and model the arrival event or survival probability rather than discarding its dependency. In unsupported cases, preserve sensitivity analyses or unresolved estimates. Merely recording τ^arr and a qualification flag does not identify missing-not-at-random data.

## 6.7 Executed temporal-state assimilation with delayed observations and frozen forecasts

The R5 reference ledger merged bounded observations at one declared anchor event and projected forward. It did not execute a filter that revises an intermediate hidden state when an earlier observation arrives late. R6 adds a separate finite-state example in which late evidence changes a retrospective state estimate but cannot revise a forecast issued earlier. This is a bounded execution of the T1–T4 and F02–F04 temporal/evidential responsibilities, not a new FF/A/F/N/T equation or an empirically calibrated physiological model.

Let latent state S_t∈{0,1} have P(S₀=1)=1/2 and a 1/4 probability of flipping at each step. A binary observation reports the actual latent state correctly with probability 4/5. The transition and emission probabilities are stipulated as known; sampling is exogenous, conditional measurement error follows the declared likelihood, and no action changes the transition law. The code orders admitted observations by event time, propagates the model and conditions on the observation at the proper time, using only information available at the knowledge cutoff. This is an exact implementation of standard finite-state filtering and replay, not an invented filtering method.

At knowledge cutoff k=1, the only available positive observation was taken at event time t=1, giving P(S₁=1\|E\_{≤1})=4/5. The forecast actually issued for t=2 was 13/20 and was frozen. At cutoff k=3, an earlier negative observation from t=0 arrives. Replaying the event sequence yields the retrospective probabilities 28/41 for t=1 and 97/164 for t=2. The earlier 13/20 prediction remains unchanged and cannot be rescored using information that was not available when it was issued.

When the t=0 source is withdrawn at k=4, replay restores the t=1 posterior to 4/5, while both the source event and its withdrawal remain visible. The reference rejects two concurrently active same-time measurements unless a dependence/fusion model is declared; it does not count duplicate reports as independent likelihoods. Event, arrival and knowledge times are tracked separately, and a new write cannot backdate a completed knowledge cutoff. The assumption that absent measurements carry no additional information is valid only under the stipulated exogenous sampling design; it does not replace the informative-observation model in Sections 6.5–6.6.

This exercise executes a bounded two-state update, delayed-evidence replay, source withdrawal and forecast freezing. It does not yet implement a real multimodal human data-assimilation system, personalized parameter learning, model drift handling or generic selective recomputation through the full model graph. Each claim must be qualified accordingly.

## 6.8 Forecast registration, retrospective replay and state filtering must be distinct

The R6 two-state filter could reconstruct event-time beliefs from delayed information, but after later information had entered the ledger it still allowed a newly generated record to resemble a forecast made at an earlier cutoff. R7 gives the research interface two explicit roles: ISSUED_AS_OF_LOG denotes a forecast registered when that person’s local log contains no later-than-declared knowledge; RETROSPECTIVE_REPLAY denotes an old-snapshot computation performed afterward. The latter must be labeled and must not be counted as an issued prospective prediction.

An event-time posterior is permitted only for a target not later than the knowledge cutoff; later targets require a separate forecast API. When forecast origin follows knowledge cutoff, the filtered distribution is projected without using later event-time measurements before being advanced to the stated target. Here “posterior” is a forward event-time filter, not a backward smoother that uses future-event observations. Any backward smoother would require its own assumptions, algorithm and validation.

Registered forecasts preserve frozen source identifiers and original probabilities. Evidence withdrawal can change the current reconstruction but must not rewrite a previously issued forecast. The toy log’s transaction order and clock are supplied by its caller: ISSUED_AS_OF_LOG proves only ordering relative to the available in-memory log, not independently trusted issuance, a secure timestamp, or non-repudiation. Prospective scoring requires independently verifiable issuance time, signed snapshots, locked outcome definitions and external evaluation. Frozen Python dataclasses are not authenticated audit storage.

# 7. How HFWM predicts change and selects warranted next steps

## 7.1 From person-state to conditional future trajectories

Prediction propagates the current qualified state distribution or explanation set, personal parameters, actual history and future demand/context schedule declared at forecast time through F01 and applicable domain dynamics. T4 then returns prespecified outcomes and horizons. Medical endpoints, internal regulation, real-task outcomes and recovery measures can coexist, but each retains its ascertainment method, validity and uncertainty. Different future schedules run as explicitly labeled scenarios; subsequently realized information is not inserted at the prediction origin \[18,20,24\].

Forecast evaluation should include proper scoring rules and calibration, not discrimination or point error alone \[35\]. Separate two intended uses: generalization to previously unseen people requires person-held-out testing, whereas updating an existing person’s model may use that person’s eligible past observations but must be tested on genuinely later outcomes. The permitted online adaptation rule, feature construction and evidence cutoff are locked before scoring. Future outcome records, retrospectively corrected predictors and later model versions cannot enter the historical forecast. Missing outcomes, competing events and changed monitoring require prespecified analysis \[18,31\].

## 7.2 Execute scenario simulation, causal estimation and action separately

T5 targets an alternative strategy:


$$
P\left( Y_{p,t + h} \mid do(\pi) \right).
$$


*Inherited causal-strategy target T5, reference \[18\]. Here* $\pi$ *denotes a strategy, not the measurement protocol in F02.*

Causal strategy estimation additionally requires a prespecified decision time, interventions and common outcome definition; consistency, sequential exchangeability and positivity within the target population; and adequate treatment of censoring, missingness and observation-policy effects \[30,31\]. Mechanistic simulation under a changed input is not automatically an identified intervention effect. If these conditions fail, output sensitivity bounds or a model-based scenario with explicit assumptions instead of an unqualified causal answer.

In T5, a person index identifies the intended target; it does not make that person’s unobserved counterfactual identifiable. The expression denotes a model- and assumption-dependent strategy-response distribution. Estimating a population or covariate-conditional contrast does not reveal the realized difference between both potential outcomes for one individual. In the absence of adequate identifying information, report a sensitivity analysis, partial-identification range or explicitly exploratory scenario, rather than an individualized causal benefit \[18,30,31\].

Operationally, native forecasts first return within their predictive use. The T5 branch is entered only after intervention definition, strategy contrast, target population and identification conditions have been checked. Mechanistic simulation applies external action through scientifically supported effect ports; statistical causal models estimate strategy effects under the corresponding design. Both retain structural and confounding sensitivity. Insufficient conditions permit labeled scenario trajectories or partial-identification bounds and a route to evidence acquisition or professional assessment, not direct ranking as treatment prescriptions.

## 7.3 Combine action gates and personal goals into executable proposals

HFWM first constructs the admissible-action set using F05, then compares benefits, burdens and resources relevant to personal goals within it. Each proposal names its change target: bodily capacity, subsequent engagement, demand, environmental support, recovery opportunity or safety risk. It records the warrant, responsible executor, expected observation and stopping/reassessment conditions. Clinical interventions retain independent professional authorization and method evidence; nonclinical exercise does not acquire medical authority. A plan creates a proposed action; only actual execution enters F01 as exposure \[13,20\].

Insufficient evidence does not eliminate all next steps. The system can propose justified assessment, demand adjustment, support, waiting or referral and specify which conclusions could change. When two admissible plans have similar predicted outcomes but different burdens, it retains multiobjective trade-offs and the person’s choice rather than substituting an unvalidated whole-person score. An optimization output without consent does not become an execution command.

## 7.4 Active inquiry: select observations that can change the present judgment

Active inquiry generates a finite set of candidate observations from disagreeing explanations and excludes methods that are unsafe, unauthorized, irrelevant or uninterpretable. With supported predictive distributions and a defined decision value, selection can maximize expected value improvement minus cost/burden. The result y of assessment e yields an updated B⁽ᵉ,ʸ⁾ through the same update interface. The expression below is an HFWM implementation option for established experimental-design ideas, not a newly invented optimal-design theory \[1,42\].


$$
\Delta V_{q}(e) = \mathbb{E}_{y \sim P_{e}( \cdot \mid B)}\left\lbrack V_{q}\left( B^{e,y} \right) \right\rbrack - V_{q}(B) - c(e),
$$


$$
e^{opt} \in \underset{e \in \mathcal{I}_{q}^{safe} \cup \{ stop\}}{arg\, max}\Delta V_{q}(e),\quad\quad\Delta V_{q}(stop) = 0.
$$


*R2-M4. Active-inquiry option constrained by F05, using established decision-theoretic design principles \[42\].*

Here Vq is decision value for the specified question, c(e) is cost on the same scale or through a justified conversion, and safety eligibility precedes optimization. Without those definitions, no pseudo-precise value is reported. Without probability support, a transparent ordering can prioritize discrimination of action-changing explanations, safety and practical burden. Stopping conditions include adequate target resolution, absence of safe informative observations, exhausted budget or required professional escalation. No additional test is a permissible zero-gain choice.

R2-M4 is immediately applicable only when a proposed test is effectively passive over the decision horizon, or when its duration and physical effects are already included in the value model. A stress test, exercise challenge or drug probe can change the state, demand, risk and later information. Such an option requires an action-conditioned transition and observation model, a post-test decision time and a common utility scale; the reference binary test is explicitly passive and zero-duration. The code chooses testing with benefit 0.5 and cost 0.1, and rejects it when cost is 0.6, after safety eligibility. These stipulated utilities are not clinical thresholds.

## 7.5 A concrete causal estimand, identification plan and failure exit

Consider one recovering person choosing between increased household assistance and a greater activity load. These policies may simultaneously affect task feasibility, actual exposure, observation frequency and subsequent fatigue. The target must first be a person-valued and independently ascertainable outcome Y\_{t+h}, such as safely sustaining a specified task over a named horizon, with strategies π₀ and π₁ defined before analysis. Neither session completion nor medical permission is bodily recovery. The conditional policy contrast below is a conditional mean for persons sharing recorded history, not knowledge of the two unobserved outcomes of one individual \[18,30,31\].


$$
\Delta_{h}\left( h_{t} \right) = \mathbb{E}\left\lbrack Y_{t + h}^{\pi_{1}} - Y_{t + h}^{\pi_{0}} \mid H_{t} = h_{t} \right\rbrack.
$$


R3-C1. Conditional policy contrast. H_t is information fixed before the contrasted strategy begins; conditioning on post-strategy mediators would change the estimand. The expression neither identifies an individual pair of potential outcomes nor supplies an estimator by itself.

A concrete implementation may use sequential g-computation under a justified longitudinal causal model; Section 7.6 supplies an exact finite example. In real applications, estimate the required conditional distributions on eligible data, assess support at every decision history, model outcome ascertainment and censoring, and report sensitivity to unmeasured confounding and model misspecification. A lack of positivity cannot be repaired solely by an opaque model's extrapolated number. Statistical identification does not establish medical indication, consent or authority.

The causal graph must retain distinct objects: prior health-and-demand history Hₜ affects action selection Aₜ and future outcome Yₜ₊ₕ; Aₜ can alter the outcome through actual exposure and can separately change subsequent observation occurrence R^{obs}. New records revise belief through T2 but cannot retrospectively prove that A improved the body. Medical treatment, load training and household assistance have different mechanisms and authorization requirements. The human-function coordinate helps define shared targets but cannot remove unmeasured confounding by definition.

An executable branch is: lock the target; construct a time-directed causal graph; audit confounding and strategy support; choose an estimator; conduct sensitivity and subgroup assessments; and only then pass any proposed action through the independent F05 safety, professional-authority and consent gates. If causal identification fails, HFWM must retain valid native forecasts, feasibility judgments and assessment options rather than erase all findings.

## 7.6 Executed two-stage policy calculation with an independent oracle

For a bounded implementation of T5/R3-C1, define binary baseline L₀, first action A₀, intermediate state L₁, second action A₁ and outcome Y. With deterministic strategy π and pre-strategy L₀=l₀, a two-stage g-formula is:


$$
\mu\left( \pi \mid l_{0} \right) = \sum_{l_{1}}^{}\mathbb{E}\left\lbrack Y \mid l_{0},a_{0},l_{1},a_{1} \right\rbrack\, p\left( l_{1} \mid l_{0},a_{0} \right).
$$


*R5-C2. a₀=π₀(l₀), a₁=π₁(l₀,a₀,l₁); average μ(π\|l₀) over the declared baseline distribution for the population contrast. This is an application of the established longitudinal g-formula \[30\], not a new causal theorem.*

The fully stipulated synthetic process sets P(L₀=1)=1/2, P(A₀=1\|L₀)=(1+2L₀)/4, P(L₁=1\|L₀,A₀)=(1+2L₀+A₀)/5, P(A₁=1\|L₀,A₀,L₁)=(1+L₀+L₁)/4 and P(Y=1\|L₀,A₀,L₁,A₁)=(1+L₀+L₁+2A₀+2A₁)/8. Independent random draws realize the specified generative process, with every observed action history having positive support. The code enumerates its 32-cell observational joint law exactly and derives the conditional distributions from that table; a separate oracle intervenes on actions in the generative law.

For always-0 versus always-1 strategies, both computations yield μ₀=19/80 and μ₁=61/80, hence μ₁−μ₀=21/40. The corresponding unadjusted observational contrast is 131/196, showing that selecting observed action sequences does not estimate the policy effect. A dynamic strategy is checked separately. Removing support for a requested action history returns POSITIVITY_FAILURE, not an extrapolated effect. An additional pair of observationally equivalent causal systems demonstrates that observational agreement alone cannot choose the causal answer.

All causal assumptions here are fixed by construction; no real exchangeability claim is inferred from data, and Y is the same outcome at the same horizon under both strategies. With treatment-dependent outcome monitoring or censoring, the ascertainment process must also be modeled or justified as ignorable, with the corresponding support assumptions. The implementation verifies the estimator under the stated law. It does not identify an individual's realized benefit, validate a medical intervention or authorize action.

# 8. How HFWM controls cost, error and operational risk

## 8.1 Select fidelity by target error and escalate when needed

The efficiency strategy is to begin with an applicable lower-cost computation and escalate according to target error, not always use the coarsest model or simulate the whole body. The kernel specifies acceptable error and use for the requested conclusion, selects a fidelity with supporting error evidence, and checks the target interval against the decision boundary. Boundary overlap or unsupported extrapolation triggers higher fidelity, subgraph expansion, additional observation or an unresolved result. Multifidelity methods are established; HFWM binds them to this person’s particular demand and conclusion \[20,33\].

A local numerical comparison makes one approximation obligation explicit. Let $x_{n}$ and ${\widetilde{x}}_{n}$ be reference and approximate states in the same scaled coordinate space, and define the actual error $\epsilon_{n} = \parallel x_{n} - {\widetilde{x}}_{n} \parallel$. Let $F_{n}$ and ${\widetilde{F}}_{n}$ be their complete one-step maps under the same prescribed inputs. On a declared domain containing both trajectories, assume $F_{n}$ is Lipschitz with constant $L_{n} \geq 0$ and $\parallel F_{n}(z) - {\widetilde{F}}_{n}(z) \parallel \leq \eta_{n}$ for every relevant $z$, with $\eta_{n} \geq 0$. Adding and subtracting $F_{n}\left( {\widetilde{x}}_{n} \right)$ and applying the triangle inequality gives:


$$
\epsilon_{n + 1} \leq L_{n}\epsilon_{n} + \eta_{n}.
$$


*Derived condition DC-1; a standard error-propagation argument applied here, not a replacement for F01 or F21–F23.*

Iterating DC-1 by induction gives the finite-horizon bound below. The first step is DC-1 itself; at each subsequent step, substitute the preceding bound and use the nonnegativity of $L_{n}$. No independence assumption about the local defects is needed for this deterministic bound:


$$
\epsilon_{N} \leq \left( \prod_{j = 0}^{N - 1}L_{j} \right)\epsilon_{0} + \sum_{i = 0}^{N - 1}\eta_{i}\prod_{j = i + 1}^{N - 1}L_{j}.
$$


*Derived condition DC-2; empty products equal one.*

Let $q$ be a scalar reference output map with Lipschitz constant $L_{q}$, and let its approximate implementation $\widetilde{q}$ satisfy a uniform defect bound $\eta_{q}$ on the same domain. Then $\left| q\left( x_{N} \right) - \widetilde{q}\left( {\widetilde{x}}_{N} \right) \right| \leq L_{q}\epsilon_{N} + \eta_{q}$. Substituting the certified right-hand side of DC-2 for $\epsilon_{N}$ gives an evaluable bound only when all constants and defects are themselves justified. For a binary classifier defined solely by a fixed threshold $\tau$, classification agrees with the reference if $\left| \widetilde{q}\left( {\widetilde{x}}_{N} \right) - \tau \right|$ strictly exceeds that bound. Equality or a smaller margin provides no agreement certificate. This is a reference-model numerical statement, not a guarantee about biology, medical eligibility or clinical safety.

The claim has explicit limits. If two implementations generate different feedback controls, their controller and observation-state dynamics must be included in the complete maps, or the input discrepancy must be separately bounded. Models with different state dimensions require a justified reconstruction map and its error before a common state norm is used. Hybrid event crossings or mode changes require event-sensitive bounds or a valid piecewise analysis; smooth-regime constants cannot be carried across them without justification. Fixed scaling makes the numerical norm meaningful, not a universal sum-score for bodily capacities.

DC-1–DC-2 are elementary inherited mathematical techniques applied here, not a new physiological or uncertainty theorem. Semantic mismatch, observational bias and reference-model discrepancy are not automatically controlled by numerical convergence. A bound that grows too large is uninformative; it cannot be replaced by a guessed confidence percentage. Model reduction should therefore be evaluated for both numerical consistency with its reference and empirical adequacy for the intended person-level question \[1,20,33,34\].

The kernel uses the DC bound as an execution condition rather than decorative mathematics. A dimensionless approximate target of 2.18 with a justified error bound of 0.05 stays on one side of a threshold at 2.00 and can preserve the reference classification. At a threshold of 2.15, the interval crosses the boundary and fidelity must increase. Numerical agreement must still be accompanied by personal applicability and intended-use validation. Section 9 and the reference script execute this branch.

## 8.2 Propagate uncertainty along actual dependencies

The uncertainty ledger distinguishes measurement, personal parameters, model structure/discrepancy, numerical approximation and applicability. In joint sampling, each shared input is sampled once and passed to all dependent modules. Every simulated trajectory uses the same coupling/event solution, after which target distributions are summarized. Interval methods retain shared constraints rather than treating related ranges as independent. Discrete structural uncertainty propagates through alternative models, sensitivity ranges or justified model weights \[20,24,33\].

Outputs report a target range or calibrated probability, the main error contributions and uncertainty that additional evidence could reduce. More models do not create independent observations, and semantic unknowns do not automatically become numeric variances. Without a verifiable probability model, return assumption-qualified ranges and claim states while preserving affirmative conclusions shared by all admissible explanations. Evaluation compares error, calibration and usefulness at matched answer coverage to prevent apparent safety through universal abstention.

## 8.3 Maintain credible operation through change-triggered revalidation

VVUQ concerns implementation correctness, adequacy for intended use and the effects of uncertainty. The device-measurement V3 framework addresses the related but different sequence of verification, analytical validation and clinical validation \[29\]. Risk-informed credibility assessment already links model evidence to context of use and decision consequences \[34\]. Evaluation rubrics for virtual human twins supply another comparator, but their authors state that the proposed rubric still needs formal validation and reliability assessment \[40\]. Neither a completed checklist, an architectural maturity label nor error-free software execution proves whole-person validity.

Operation tracks data distributions, residuals, predictive calibration, solver failure and critical use conditions. Changes in device, model, demand, population or missingness trigger review of affected uses. Under F23, replacement checks whether old input assumptions still yield required output guarantees, then replays frozen cases, boundary conditions and historical predictions. A successful review releases a new version. Otherwise the system retains an eligible previous path, uses validated degradation or suspends the specific use without deleting legitimate source records \[20,34\].

Personal information follows purpose-bound minimal access, subject verification and provenance-integrity checks. Authorization may limit a module’s input or a reader’s output view; a language renderer must not invent inaccessible sensitive facts. Fairness evaluation compares subgroup measurement error, answer coverage, applicability, calibration and acquisition burden. Insufficient evidence in a group should prompt better acquisition or restricted use, not automatically worse bodily-state labels \[19,34,37\].

This loop operationalizes VVUQ as versioned activity: implementation checks, independent intended-use validation and uncertainty propagation retain separate records, while user corrections and professional input return through dependencies. Infrastructure, training, data permissions and interinstitutional responsibility remain with the relevant organizations. HFWM supplies interfaces by which those responsibilities connect to the same operational record \[1,37\].

## 8.4 Tail risk, human–model teaming and continuous trustworthiness

Low mean prediction error does not establish reliable handling of rare but consequential outcomes. For high-impact uses, report extreme-event scenarios, out-of-distribution conditions, tail losses and the data supporting any estimates. With appropriate statistical warrant, examine tail-risk measures, robust scenarios or justified worst-case sets. Sparse event data cannot support invented hazard probabilities. Professional rules may require conservative referral, while unrelated functional strengths cannot cancel a hard safety constraint \[1,20,34\].

Human–model teaming must be judged by more than displaying uncertainty. Endpoints include whether professionals select appropriate follow-up, stop unsafe action, avoid unnecessary interventions and understand which claims remain usable. Compare interfaces with HFWM evidence/dependency explanations against numerical and equally informed strong alternatives, prespecifying decision quality, missed actions, over-abstention, workload and comprehension. Presentation effects should be separated from inference-engine effects \[1,13,36,37,40\].

Continuous verification covers input contracts, numerical residuals, source versions, temporal eligibility and downstream invalidation, using thresholds justified for each use. Assurance and contract monitoring already provide relevant methods \[37,42,45\]. Frozen Python records and reproducibility hashes protect the reference API against accidental mutation, not a malicious host or privileged code. Deployment requires persistent transactions, authorization, authenticated audit records, recovery and independent cybersecurity assessment.

The additional external comparators also require evidence matched to the output claim: descriptive state, probabilistic forecast, causal strategy comparison and recommended action each impose distinct validation obligations. A calibrated predictor does not by itself authorize treatment recommendations \[46,47\]. The bounded R8 filtering, forecast-role and two-axis results support only the implementation claim of replay with a known model and preservation of issued forecasts, not a higher level of clinical evidence.

# 9. Integrated calculation, reference checks and falsifiable evaluation

## 9.1 Convert every solution mechanism into an independent test

Evaluation targets observable products of the solution chain: correct dependency selection, consistent coupled solutions, identification by new measurements, preservation of issued forecasts after delayed evidence, fidelity escalation where needed, and appropriate downstream action. Semantic/computational behavior, human constructs, prospective prediction and decision consequences are separate research tracks. This paper provides reference constructions and bounded execution checks; generalization requires independent cases, models and human data \[17–20\].

**Table 2. Proposed evaluation stages and their failure conditions.**

| **Stage**                              | **Design and reference**                                                                        | **Main outcomes**                                                              | **What would defeat the intended claim**                                                                    |
|----------------------------------------|-------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Semantic and computational conformance | Independently authored typed cases, source withdrawal and model substitution                    | Correct claims, false transfers, revision localization, retained valid outputs | Gains arise only from refusing more answers or corrupting unrelated findings                                |
| Coupled numerical systems              | Transparent dynamical models with known equations and controlled observation processes          | Joint consistency, target error, justified uncertainty coverage and runtime    | Component accuracy fails to survive coupling or uncertainty is systematically understated                   |
| Human construct evaluation             | Independent measurements and blinded adjudication                                               | Reproducibility and discrimination of the intended capacity/process claims     | Actual engagement cannot be independently operationalized in the selected domain                            |
| Prospective forecasting                | Separate unseen-person and within-person future tests; locked cutoffs, endpoints and adaptation | Proper scores, calibration, coverage, subgroup performance                     | Prespecified advantage is not established, or relevant deterioration occurs; equivalence needs its own test |
| Decision and lifecycle evaluation      | Prospective comparative workflow study with monitoring                                          | Appropriate action, harms, burden, usefulness, update stability                | Better forecasts do not improve the intended decision or introduce unacceptable harm                        |

Early clinical workflows may use DECIDE-AI reporting with separate ethics, risk and study design \[36\]. Here, 74 named checks cover author-constructed mathematics and reference software; a separate exact comparator loop covers 240 parameter–horizon cases. These are not blinded human experiments. One test can contain several assertions, so the number of tests is neither a sample size nor evidence of clinical coverage. Table 3A lists numerical outputs and their reference standards.

## 9.2 Strong comparators and controlled ablations

Comparators should receive the same raw evidence available at the cutoff, native model outputs, context, goals, permissions and curation budget. Include a capable probabilistic or mechanistic system; an ICF/FHIR-informed system where relevant; an assurance-based system with equivalent claim-specific dependencies; and an alternative implementation supplied with equivalent functional relations \[21,24–28,37–40\]. Freeze independent outcome adjudication and do not define the reference label by agreement with HFWM. Both selective and full-network variants should be available when testing computational efficiency. A weak unqualified language model is not a sufficient baseline.

Ablations should distinguish unavailable information from different encoding of the same information. Delete or mask the same source facts in both systems when testing information value; retain those facts when testing explicit relation structure. Selected factorial tests can vary coupling fidelity and observation availability, or time semantics and provenance, while holding the target fixed. Development labels, ontology-curation decisions and test-case construction must be separated from held-out evaluation. Compare total expert annotation, review, maintenance, inference time and memory, not only runtime after an uncounted curation advantage \[17–20\].

The primary endpoint, minimum meaningful improvement, population, horizon and error treatment should be declared before confirmatory testing. Statistical planning must account for repeated observations within individuals, clustering and multiplicity. Failure to reject a superiority null is not proof of equivalence; equivalence requires its own margin and design. Report unfavorable calibration, subgroup failures and inability to obtain an independent construct reference rather than redefining labels after observing results.

## 9.3 An integrated reference example with explicit calculations

Consider a dimensionless deterministic two-state system with interacting components. Its state z is not the UOHF capacity catalogue and represents no organ. Parameters, observation relations and thresholds are stipulated solely to inspect the procedure, not for human judgment. Initial states are nonnegative and sum to 4, only the sum is initially observed, and future inputs are zero. Dynamics and the initially available observation are:


$$
z_{n + 1} = Az_{n},\quad A = \begin{pmatrix}
0.7 & 0.1 \\
0.1 & 0.7
\end{pmatrix},\quad y_{0}^{sum} = \begin{bmatrix}
1 & 1
\end{bmatrix}z_{0} = 4,\quad z_{0} \geq 0.
$$


*R2-M5. Dimensionless reference model for algorithmic and algebraic illustration only.*

The off-diagonal elements encode bidirectional computational dependence; the eigenvalues are 0.8 and 0.6. One component contributing to the other at the next step is the declared discrete dynamics, not an artificial delay inserted to remove an algebraic loop. States retain unique identities, and observation and transition operators remain separate.

First solve the explanation set rather than select an arbitrary explanation. The initial state is (a,4−a), 0≤a≤4; its first component after one step is 0.6a+0.4, with exact range \[0.4,2.8\]. Because \[1,1\]A=0.8\[1,1\], repeatedly measuring the sum still cannot separate the initial components, although the next sum is determined as 3.2. The native aggregate forecast is available, while whether the first component reaches 2.0 is unresolved. This retains a useful output without unsupported mechanistic attribution.

Second select an independent observation that can change the target answer. A difference observation at the same initial event time, y⁻=2, creates a full-rank observation system together with the sum, yielding z₀=(3,1) and then z₁=(2.2,1.0). The stipulated proposition that the first component reaches 2.0 now holds. Changing the demand threshold to 2.3 changes that answer without changing state estimation. This comparison is a mathematical target defined for the example, not permission to interpret z₁ as human capacity or proof of appropriate engagement, which still requires independent process evidence and applicable criteria.

If the difference describing event time 0 arrives at knowledge time 1, the reconstructed target at time 1 is 2.2, a current/retrospective estimate rather than a new forecast of time 1. A newly formed forecast at origin 1 for target 2 propagates twice from the reconstructed (3,1) anchor, giving (1.64,0.92). The original origin-0/target-1 range remains frozen. Revoking the difference at cutoff 2 reopens its dependent estimates, but replay at cutoffs 0 and 1 still returns the respective then-available information. Target time, forecast origin and knowledge time therefore control distinct computations.

Test counts must be attributed to their exact versions: R4 had 39 checks, R5 had 41, R6 had 50, R7 had 68, and the present R8 suite has 74. Although the R4 checks passed, later adversarial probes revealed untested defects in knowledge-time backdating, future observations and snapshot mutability. Thus success only establishes the declared checked properties. R7 added ten forecast-issuance/replay and temporal-target checks and eight independent capacity–engagement interpretation checks; R8 adds six regression checks for unresolved capacity and lawful double-axis combinations. Counts from successive versions are not cumulative independent experiments or evidence of human validity.

Table 3. Inputs, outputs and revision in the integrated construction.

| **Stage**                  | **Available inputs**                                         | **Permitted output/update**                                                                                            |
|----------------------------|--------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------|
| Sum only                   | Nonnegative state sum 4; declared two-state dynamics         | Next sum 3.2; first-component range \[0.4,2.8\]; threshold 2.0 unresolved                                              |
| Difference added           | Difference 2 at the same event time; both channels qualified | Initial (3,1); next (2.2,1.0); threshold 2.0 satisfied                                                                 |
| Demand changed             | Unchanged state; threshold becomes 2.3                       | Target not satisfied; no assertion of bodily decline                                                                   |
| Delayed record             | Difference arrives at a later knowledge cutoff               | Late event-0 evidence revises target-1 retrospectively; new origin-1/target-2 forecast is 1.64. Old snapshot retained. |
| Approximate replacement    | Approximate target 2.18; error bound 0.05                    | Preserve classification at 2.0; escalate/unresolved at 2.15                                                            |
| Evidence/authority changed | Withdraw capacity reference or safety is unknown             | Recompute dependent claims; retain only genuinely independent outputs; authorization remains separate.                 |

The code applies source qualification before mathematical fusion, intersects only stipulated bounded-error constraints for the same event-time/construct, and returns MODEL_EVIDENCE_CONFLICT when their feasible set is certified empty. Two distinct noisy values are not automatically contradictory; compatible intervals remain usable. A difference observation without the total bound is retained but yields NO_BOUNDED_TARGET, not an assertion that no evidence exists. These scoped statuses are research API outputs, not new UOHF capacity or engagement categories.

An independent closed-form generic calculation uses z₁(h)=\[0.8^h s+0.6^h d\]/2 for exact sum s and difference d. It matches the rational-vertex implementation across 240 nonnegative-state cases with s=1,…,8, integer d from −s to s and h∈{0,1,2}. This is an exact equality result for the constructed family, not a statistical equivalence trial or HFWM accuracy advantage. The proposed benefit of explicit semantics and dependencies must therefore be evaluated separately on independent interpretation, maintenance and safety tasks.

## 9.3.1 Quantitative conformance results and what they establish

To avoid an exact-measurement-only demonstration, the total and difference channels can carry stipulated bounds \[3.9,4.1\] and \[1.9,2.1\]. Exact rational optimization over their intersection yields next first-component bounds \[2.13,2.27\]. A threshold of 2.0 is supported, while 2.15 remains unresolved despite the exact-data point estimate of 2.2. This separates target identification from false precision. The bounds are assumed hard error limits, not empirically calibrated confidence or credible intervals.

*Table 3A. Executed numerical results with independent mathematical references.*

| **Executed target**                    | **Computed result**                      | **Reference and scope**                            |
|----------------------------------------|------------------------------------------|----------------------------------------------------|
| Noisy two-state target                 | \[2.13, 2.27\]                           | Exact rational vertices; hard bounds assumed       |
| Delayed correction / new forecast      | target 1: 2.2; origin 1 → target 2: 1.64 | Same transition model, different temporal role     |
| Generic solver comparison              | 240/240 identical exact answers          | Closed form versus vertex solver; no superiority   |
| Sampling occurrence / verified absence | P(high)=3/4 / 1/4                        | Bayes under a stipulated sampling law              |
| Continuous exchange at t=1             | (2.14254592, 1.47680375)                 | Independent analytic ODE solution                  |
| RK4 maximum error, 10 / 20 steps       | 4.8970×10⁻⁷ / 2.9233×10⁻⁸                | Dimensionless interval \[0,1\] only                |
| Always-0 / always-1 causal mean        | 19/80 / 61/80; contrast 21/40            | g-formula equals interventional oracle             |
| Unadjusted observational contrast      | 131/196 ≠ 21/40                          | Observed action groups are not intervention groups |
| Current regression suite               | 74 named checks passed                   | Software/mathematical conformance, not humans      |

The exact comparator, analytic ODE and causal oracle are implemented separately from the tested calculations but were all authored within this study; they are not independent investigators or clinical ground truth. Error tolerances are declared for these dimensionless problems only. No timing benchmark, statistical power calculation or measured human utility is claimed from the 74 software checks.

## 9.3.2 Independent reproducible tests of delayed-observation assimilation

R6 adds nine named checks so that “correct event-time labels” now also imply an executed hidden-state re-estimation in the toy. The forecast simulated as issued at the earlier knowledge cutoff is 13/20; after late early evidence, retrospective probabilities are 28/41 at t=1 and 97/164 at t=2; after withdrawal, the t=1 estimate returns to 4/5. The tests also exercise person isolation, rejection of unmodeled dependence among same-time observations, chronology gates and an immutable issued-forecast object.

These fractions match direct rational arithmetic for a standard two-state filter. They do not establish that HFWM exceeds a competent generic HMM or Bayesian filter. Under the same event times, likelihoods and observations, a generic model is expected to return the same numbers. A separate external comparison must test whether the HFWM demand–capacity–engagement and dependency structure improves cross-professional warrant, revision correctness or maintenance cost.

## 9.3.3 From qualified capacity evidence and process observations to separate claims

R6 demonstrated state reconstruction but did not actually execute both a capacity judgment and an actual-engagement judgment. R7 added a dimensionless research-only two-axis projection; R8 corrects one unresolved-capacity branch. Its inputs are a prespecified demand, qualified capacity bounds and sources, separately obtained process-sensitive observations, an ex ante process envelope, matched contextual conditions and explicit shared-source assumptions. Capacity is compared with demand using justified lower and upper bounds. Episode engagement is judged only when a capacity reference, process rule and matched context are supplied; successful task outcome alone is never proof of a process mechanism. The process envelope is stipulated for the toy and is not a validated human construct. Specifically, when the available capacity interval does not determine whether the demand is covered, capacity remains NO_EVIDENCE, and an otherwise compatible process interval cannot by itself establish a NORMAL engagement judgment.

With dimensionless capacity interval \[2.1,2.3\], demand 2.0, process observation \[0.7,0.8\], and an ex ante acceptable interval \[0.6,0.9\], the output is capacity NORMAL and engagement NORMAL. Setting demand to 2.2 within the capacity interval leaves coverage unresolved; even with the same admissible process observation, both axes must remain NO_EVIDENCE while the process fact is retained. Raising demand alone to 2.4 yields capacity PROBLEM and engagement NORMAL, without any bodily evidence change. When a source required for the capacity interval is withdrawn, the dependent capacity and engagement claims revert to NO_EVIDENCE while the observed process fact remains. A separate safety hold can restrict action without rewriting the functional judgments.

When the same source supports capacity and process without a validated dependence model, the engine leaves engagement NO_EVIDENCE. A test can explicitly stipulate that shared dependence was handled, but such a Boolean premise is not evidence of genuine independence in real data. This toy does not verify real person identities, clinical units, professional authority or domain-specific criteria, and it does not validate the 104 specific capacities. A generic engine supplied with equivalent rules can produce the same judgments.

## 9.3.4 R8 forecast and double-axis integrity checks and their failure boundaries

R7 expanded R6 from 50 to 68 checks, including ten tests on future-target filtering, replay identity, source lineage and person isolation, plus eight tests on independent capacity/engagement evidence, demand changes, revocation and safety gates. R8 adds six further tests: where capacity bounds straddle the demand threshold, successful task outcome or a declared shared-source dependence model cannot promote an unresolved capacity judgment into a known engagement grade. Previously supported NORMAL/NORMAL and PROBLEM/NORMAL branches remain valid under their assumptions. The current suite has 74 tests. All operate in stipulated dimensionless mathematical systems and do not establish clinical or mechanistic validity.

## 9.4 Hypotheses that can fail

The primary testable claim is incremental: at matched answer coverage and curation resources, the specified relation-and-dependency organization reduces unsupported person-level transfers or reduces the total cost of maintaining equally warranted conclusions. A separate efficiency hypothesis requires lower cost without exceeding prespecified target-error, calibration and safety limits. A temporal hypothesis tests false attribution of change and prospective leakage under controlled delayed evidence. These are distinct endpoints and comparisons, not a single omnibus claim that the architecture understands or predicts every person better.

Each hypothesis permits a null or adverse result. A strong generic system may match HFWM. Functional constructs may add no predictive information for a selected endpoint. Model coordination may cost more than it saves. Individual parameterization may worsen calibration when evidence is sparse. Such findings identify where the architecture should be simplified, revised or restricted; they are not failures to appreciate the importance of the whole person.

## 9.5 Transfer from the reference construction to a whole-person question

A human application should instantiate the corresponding chain around one person’s internal regulation and life goals. For example, a person recovering from illness wishes to resume work and caregiving. An eligible medical model retains its disease forecast; a physiological model interprets responses after actual exposure; independent assessment constrains demand-relevant capacities; process observations establish what occurred; and scheduling and family support constrain joint tasks. These sourced computational objects precede consideration of capacity development, demand adjustment, assistance or medical reassessment rather than jumping from fatigue to a particular treatment.

Validation requires a justified construct bridge from a particular physiological output to a particular capacity or outcome; a variable from the two-state example cannot simply be renamed a human capacity. Mechanisms, personal calibration, process measurement and safety criteria must be obtained for the actual domain. Increased assistance first updates context and plans; supported capacity change updates the corresponding capacity conclusion. The same chain applies to a person without disease facing new work, learning or environmental exposure, without manufacturing pathology as a prerequisite \[10–13,17–20\].

## 9.6 Independent validation contracts for all seven challenges

Box 2 assigns each challenge a controlled perturbation, equally informed comparator and independent target. HFWM outputs must not define their own ground truth. Exact synthetic laws can test implementation and particular mathematical consequences; human construct and outcome validity require external references. None of the seven proposed human studies has been executed. The finite computations below exercise only parts of these contracts and explicitly identify unsupported extensions.

**Box 2. Independently testable study contracts for seven scientific challenges.**

| **Scientific challenge**       | **Controlled comparison or perturbation**                                             | **Independent primary assessment**                             | **Result that refutes added value**                                     |
|--------------------------------|---------------------------------------------------------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------------------|
| 1\. Multiscale / multisystem   | Bidirectional versus one-way versus disconnected coupling with matched data           | Native validity, coupling residuals, target predictions, time  | No improvement, violated constraints or prohibitive overhead            |
| 2\. Temporal / historical      | Fast–slow models, repeated exposure, late evidence and replay                         | Future-horizon forecast, event/knowledge-time error            | Leakage, treating upload as physiology or worsened calibration          |
| 3\. Heterogeneity / adaptation | Population, personalized-parameter and regime-switch models                           | Within-person holdout, unseen-person shift, regime calibration | Overfit personalization, spurious switches or no incremental value      |
| 4\. Person–environment–demand  | Keep body evidence fixed; change assistance, demand and recovery window               | Joint feasibility and false recovery attribution               | Assistance is mislabeled bodily recovery or valid options missed        |
| 5\. Latent / identifiability   | Competing hidden mechanisms, discriminating versus redundant tests                    | Retained warranted claims, false unique causes, useful tests   | Indiscriminate refusal or unjustified unique mechanism                  |
| 6\. Cross-domain semantics     | Same medical, physiological, questionnaire and task inputs; vary bridge qualification | False transfer, revision precision, curation cost              | No fewer errors or loss of valid native results                         |
| 7\. Causal / counterfactual    | Observationally equivalent causal mechanisms; time-varying confounding and monitoring | Identification, sensitivity coverage, unsafe actions           | Correlation treated as effect, false individual benefit or gate failure |

## 9.7 How the present contribution is separated from the sixteen antecedents

The sixteen antecedents retain their conceptual, ontological, formal, interoperability, necessity and temporal roles. This paper's candidate contribution is their explicit joint execution and independently testable seven-challenge coverage, not new ownership of filtering, causal mathematics or contract systems \[24,30,43–45\]. FF/A/F/N/T expressions remain source-identical. R2/R3/R4/R5 labels denote manuscript-local implementations with documented evolution. Section 9 reports exact finite conformance and one matched generic equality result; superiority over antecedent implementations remains unestablished.

Box 3. Increment tests relative to the sixteen antecedent studies.

| **Established antecedent**                   | **Independently testable increment**                                        | **Strong information-matched comparator**                      | **Failure of incremental value**                            |
|----------------------------------------------|-----------------------------------------------------------------------------|----------------------------------------------------------------|-------------------------------------------------------------|
| UOHF definition, 18+104, DHR (#3–6)          | Question-specific targets, required mechanisms and missing-evidence routing | ICF-/function-informed equivalents with typed rules            | New terminology with no better judgment                     |
| HFWM 1 + N and interoperability (#7–9)       | Coupled model–observation–demand–judgment execution                         | General coordination with same physiology and budget           | Extra wrapper without improvement or slower execution       |
| Necessity and relational methods (#12, \#14) | End-to-end answer preservation and source-withdrawal feedback               | Generic engine with equivalent identifiability and provenance  | Equally capable baseline performs as well or better         |
| Time and forecasts (#15)                     | Joint evaluation of observation policy, regime change and locked forecasts  | Asynchronous and informative-observation statistical model     | No lower false attribution or worse calibration             |
| Sensing to person claims (#16)               | Simulation–measurement–person claim–action authority check                  | Alternative with same qualification, sources and expert budget | Only more abstentions, no warranted gains or cost reduction |

The minimum criterion for incremental value is not that every architectural box exists. With matched information, domain models, professional resources and answer coverage, the integrated HFWM chain should improve at least one preregistered primary outcome over mere juxtaposition of predecessor methods or an equally capable baseline without sacrificing safety or qualified native prediction. If not, the result is compatible engineering organization rather than demonstrated effectiveness improvement.

The R8 incremental contribution relative to previous manuscripts and generic filtering must be reported separately: the new demonstration jointly executes temporal eligibility, source withdrawal, forecast issuance versus replay, and independent two-axis judgment in a bounded contract. The filtering method itself is established prior art; any added value of HFWM requires independent scoring against an equally informed strong implementation \[46,47\].

## 9.8 An integrated internal-regulation–daily-task–observation-policy case

Extend the cardiopulmonary–task contract of Section 4.6 across four evidence cutoffs. At t₀, there is a qualified native medical forecast, a validated short-task observation and unknown household support; the medical forecast can remain valid while joint work-and-care feasibility is unresolved. At t₁, verified assistance changes schedule feasibility without proving physiological recovery. At t₂, a clinician changes monitoring frequency; extra heart-rate or oxygenation records must first pass protocol and observation-process qualification and must not be interpreted as improvement or deterioration from count alone. Only if independent, matched process and functional evidence later arrives at t₃ may capacity, engagement and future forecasts be reconsidered.

Inputs, professional rules, prediction endpoints and task outcomes must be locked before a real study. Comparators receive the same clinical, physiological, activity and assistance information; only the interpretation and dependency organization differs. Possible primary endpoints are dependency-correct revision and false-change attribution, with secondary measures of warranted positive retention, missed safety issues, calibration and burden. Without improvement against strong matched baselines, additional model breadth or documentation cannot be called scientific success.

The cardiopulmonary–daily-task episode is an unexecuted research protocol. The continuous exchange example, noisy two-state bounds, sampling-likelihood calculation and sequential causal example are separate constructed calculations, not a substitute for running that physiological episode. Their exact laws test mathematical/software conformance; they neither identify human capacities nor estimate an individual's treatment effect. Translation requires justified measurements, domain models, parameter calibration and outcome ascertainment, followed by the matched studies specified above.

# 10. Response to foundational gaps and an implementation path

## 10.1 How HFWM responds to NASEM and body-scale challenges

HFWM does not propose that an ontology replace disciplinary methods. It connects them into an executable personal computation: UOHF defines objects and admissible interpretations, domain modules supply mechanisms and estimators, and the kernel composes, assimilates, judges and updates. Table 4 follows the NASEM technical chain and identifies operations and products. A solution here means a theoretical and algorithmic path with explicit inputs and outputs whose validity for real use is evaluated separately.

Table 4. Concrete HFWM mechanisms for the human-related NASEM agenda.
| **NASEM area \[1\]**                        | **HFWM operational response**                                                                        | **Required validation product**                                                             |
|---------------------------------------------|------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|
| Virtual representation (Chapter 3)          | A01–A02 model registration; F21–F23 solution/replacement; target-based reduction                     | Conservation/residuals, composition applicability and target error                          |
| Physical counterpart and data (Chapter 4)   | Observation protocols, source identity and measure–claim qualification; missingness/rare events      | Data quality, independent measurement references and sampling-bias analysis                 |
| Physical to virtual (Chapter 5)             | Identification screening → state/parameter estimation → asynchronous assimilation → two-clock replay | State error, parameter identification, delayed updates and absence of leakage               |
| Virtual to physical (Chapter 6)             | T4/T5 routing; F05 action gating; decision-value-based inquiry                                       | Predictive/causal eligibility, acquisition burden and actual decision consequences          |
| Scalable, sustainable operation (Chapter 7) | Registries, responsibility/permissions, versioning and local fallback; reusable execution interfaces | Maintenance cost, reproducibility, interinstitutional accountability and user comprehension |
| Continual VVUQ (cross-cutting)              | Uncertainty ledger, drift monitoring, frozen replay and change-triggered revalidation                | Credibility records after releases and intended-use changes                                 |

For the five barriers in the 2026 body-scale review \[3\], the corresponding paths are parameter explosion through identifiable-parameter selection and scoped subgraphs (Sections 4.3 and 5.3); weak identification through explanation sets and active inquiry (3.4 and 7.4); bidirectional coupling through shared states and joint solution (4.2); asynchronous data through observation operators, assimilation and two-clock replay (6); and real-time cost through target-error control and fidelity escalation (8.1). Together these address key-variable selection, decomposability conditions and transparent scenario computation emphasized by the 2025 complex-systems Perspective \[2\]. They do not establish solutions to funding, workforce or other-sector issues in the broader report.

## 10.2 Staged implementation and scientific responsibility

Implementation has three dependency-ordered stages. Stage 1 fixes semantics, personal evidence and replayable computational contracts, producing research artifacts and source-qualified outputs within already justified uses—not automatic clinical authorization. Stage 2 integrates domain-validated coupled models, calibrates identifiable components, assimilates asynchronous data and checks target error against independent references. Stage 3 locks outcomes, horizons and strategies and evaluates prospective forecasts, human decisions and lifecycle updates. Success at one stage cannot replace the evidence needed at another.

The remaining application work primarily concerns real mechanisms, measurements, error bounds and validation data, not another abstract master model. Human-function relations may improve reuse for some tasks without adding predictive information for others; some targets may remain unidentifiable under safely obtainable observations. HFWM should then narrow the claim, retain determinate parts and select a justified next step. Domain scientists, computational and statistical researchers, professionals and the modeled person share responsibility for model content, use and value judgments.

## 10.3 Conclusion: from a list of problems to a solution architecture

This paper specifies how HFWM addresses whole-person computation: unified semantics establishes answerable objects; demands and evidence select relevant models; shared states and joint solution connect multiscale mechanisms; identification analysis and assimilation produce individual estimates; capacity–engagement separation interprets actual operation; conditional forecasts, causal qualification and action gates support next steps; and dependency-sensitive revision, error control and continuing validation return those steps to the same person.

HFWM supplies a proposed solution architecture rather than a completed whole-body simulator. Its functional relations organize question formation, native computation, qualified transfer and selective revision; domain dynamics, observation processes and causal assumptions still carry independent scientific responsibilities. The bounded implementation demonstrates how some of these responsibilities can be executed and falsified. Exact agreement with a generic solver is compatible with useful semantic organization, but does not prove an accuracy advantage. The next scientific test is independent performance and burden under matched information and intended use.

The mapping to the National Academies’ foundational gaps remains bounded. R8 improves type and time consistency for evidence and forecast records; it does not report validated whole-body coupling, identifiable personal physiology, sensor-steering optimization, independently scored prospective forecasts or continuously deployed clinical VVUQ. A theoretical route for investigating a problem must not be described as empirical resolution of that problem.

# Declarations

Related work and language editions. Sixteen antecedent works \[4–19\] and specification \[20\] remain the sources of definitions and architecture. No inherited FF/A/F/N/T identity is changed. Local implementation expressions R2-M1–M5, R3-X1–X2/C1 and R4-O1–O2 are retained; the compact R3-O1 is archived in Appendix B rather than used as the operational missingness model. R5-K1/D1/O3/C2 add discrepancy, continuous exchange, sampling-likelihood and sequential-strategy implementations. They are standard-method applications, not newly discovered physiological laws. Chinese and English describe the same study.

Data and code availability. r8_reference.py, test_r8_reference.py and r8_reference_results.json reproduce 74 named synthetic checks, the exact 240-case comparison and bounded numerical outputs using Python 3.10+ standard-library dependencies. Historical R7 code and records are retained for comparison. No real model API, participant record, production authorization or prospectively evaluated human forecast is included. Retrospective replay is not historical issuance; in-memory ordering cannot establish trusted wall-clock issuance. Source review distinguishes independently checked full text, publisher abstracts and unresolved publication metadata.

**Ethics and funding.** This theoretical study involved no participant recruitment or patient-level data analysis. No external project-specific funding is reported. Future empirical studies require the appropriate ethics, consent, data-access and professional approvals.

**Competing interests.** Lei Che originated UOHF/HFWM and is affiliated with MoveTips Technology (Beijing) Co., Ltd., which develops related research, software and services.

**Author contribution and AI assistance.** Lei Che: conceptualization, underlying framework and interpretation. ChatGPT assisted literature checking, bilingual drafting, mathematical presentation and document preparation. It is not an author, an independent scientific reviewer or a source of empirical evidence. The named author is responsible for reviewing and approving the manuscript before submission.

# Appendix A. Notation and semantic concordance

Original source expressions retain their own symbols. Source-local equality of notation does not establish equality of objects. In integrative prose, context and knowledge time receive explicit subscripts; no historical source is silently rewritten.

| **Symbol or expression**                                       | **Source meaning**                                                         | **Concordance rule in this paper**                                                                 |
|----------------------------------------------------------------|----------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------|
| $p$                                                            | Individual person                                                          | Stable referent; model definitions may be shared, personal mutable states may not                  |
| $X_{t}$; $S_{p,t}$                                             | Underlying/latent person-state representation in \[8,20\] and \[18\]       | Corresponding roles, not automatic equality of all components or parameterizations                 |
| $\mathcal{C}_{t}^{\text{real}}$; ${\widehat{\mathcal{C}}}_{t}$ | Real capacity domain; evidence-supported estimate \[8\]                    | Neither is an observed task score or a global health score                                         |
| $d$, $D$; Task                                                 | Demand instance/collection; operational task object                        | Task and demand remain distinct; disease is not silently retyped as either                         |
| $k$ in FF-(2)–(3)                                              | Context \[8\]                                                              | Called $k_{\text{ctx}}$ when discussed beside knowledge time                                       |
| $k$ in T1–T5                                                   | Information-availability cutoff \[18\]                                     | Called $k_{\text{know}}$ outside the inherited expression                                          |
| $k$ as an F02 subscript                                        | Observation index \[20\]                                                   | Not context or a second physical time axis                                                         |
| $\Sigma$, $\sigma$, $a_{\text{obs}}$                           | Specification space, possible pattern, actual process                      | A specification is not an event; observed conformance does not prove full capacity                 |
| $E_{t}^{\text{pot}}$, $E_{t}^{\text{obs}}$; $E_{p, \leq k}$    | Possible response, observed response \[8\]; evidence collection \[18\]     | Response and evidence roles remain explicitly typed                                                |
| $\mathcal{A}_{\text{pre}}^{\Sigma}$; $u_{t}^{\text{exec}}$     | Ex ante admissible patterns; executed external action                      | Pattern appropriateness does not authorize a treatment                                             |
| $\pi_{k}$; $\pi$ in T5                                         | Observation protocol \[20\]; causal strategy \[18\]                        | Source-local roles; not interchangeable arguments                                                  |
| $r(s)$, $J_{q}(s)$                                             | Accessible representation and model-defined answer \[15\]                  | Preserve query/domain assumptions; no brand-specific necessity inference                           |
| $B_{p,t \mid k}$; construct bridge                             | Evidence-conditioned estimate \[18\]; mapping object \[19\]                | Distinct types despite possible reuse of the letter B elsewhere                                    |
| $\epsilon_{n},L_{n},\eta_{n}$ in DC-1–2                        | Actual normed error, Lipschitz constant and map-defect bound, respectively | Local numerical roles; do not reuse as clinical thresholds or measurement-error variables          |
| $Y_{k}$ in F02; $Y_{p,t + h}$ in T4–T5                         | Observation output \[20\]; future outcome target \[18\]                    | Keep observation index, target horizon and available-evidence cutoff distinct                      |
| $C_{v}$; $\mathcal{C}_{t}^{real}$; context $C$                 | Composition contract \[20\]; capacity \[8\]; contextual input \[18\]       | Different object types; a common letter is not an equality or conversion rule                      |
| $K_{v}$; $K$ in the temporal relation view                     | Coordinating kernel \[20\]; available capacity \[18\]                      | Do not identify a software/architecture object with a bodily potential                             |
| $U_{t}$; $U$ in the temporal relation view                     | Governed action domain \[8\]; actual functional engagement \[18\]          | External actions and bodily realization retain distinct source-local meanings                      |
| $a_{t}$; $a_{obs}$                                             | Actual engagement argument \[20\]; process supported by evidence \[8\]     | An underlying process is not fully observed merely because its estimate is recorded                |
| R2-M1–M2; ζ; 𝔖q, 𝔍q                                            | Model/parameter/trajectory explanation; explanation and answer sets        | Local research notation; determinate claims require a nonempty set, not direct access to reality.  |
| R2-M3; ℰold, Δℰ                                                | Old and incremental evidence                                               | Probabilistic F04 option; dependence uses conditional/joint likelihoods.                           |
| R2-M4; Vq, c(e), safe 𝓘q                                       | Target decision value, cost and eligible assessments                       | Established design principle; safety first; no values without supported definitions.               |
| R2-M5; z, A, n                                                 | Dimensionless reference state, transition matrix and step                  | Not the capacity catalogue, organs or clinical thresholds.                                         |
| q in F15; q in M1–M4                                           | Scalar demand; query identity                                              | Identical letters do not equate demand values with query objects.                                  |
| m\_{p,t}; θ_m; K_mode                                          | Mechanistic regime, parameters and regime-transition kernel                | Local alias K_mode distinguishes the kernel from a software coordinator; R3-X1–X2 remain unchanged |
| R^{obs}\_{p,t}; ψ                                              | Historical compact observation indicator                                   | R3-O1 archived in Appendix B; use sampling, arrival and qualification separately                   |
| Δ_h(h_t); π_0,π_1                                              | Conditional mean policy contrast and competing strategies                  | R3-C1 is not the identified pair of potential outcomes of one person                               |
| 41 current reference checks; 240 exact cases                   | Named software/mathematical tests and a generic comparison loop            | Not cumulative counts across revisions; not human participants or independent clinical experiments |
| R4-O1: R^sample, H^pre, ψ                                      | Sampling occurrence, pre-decision information                              | Do not use future information                                                                      |
| R4-O2: R^avail, τ^arr, V^meas                                  | Arrival, availability and source eligibility                               | Measurement qualification is not downstream clinical validation                                    |
| R5-K1: δ_m, θ_p                                                | Discrepancy and personal parameters                                        | Confounding remains unless independent restrictions identify them                                  |
| R5-D1: c₁,c₂,g,ℓ                                               | Synthetic amounts, exchange and loss rates                                 | Not human capacities or calibrated physiology                                                      |
| R5-O3: r_t,ρ_t,f_t                                             | Ascertained sampling event and joint likelihood                            | Unreceived record is not a known no-sampling event                                                 |
| R5-C2: L₀,A₀,L₁,A₁,Y                                           | Longitudinal causal example variables                                      | Local causal notation; not F01 actual-engagement argument a_t                                      |

The finite truth/evidence logic in \[15\] is separate from the operational capacity and engagement labels NORMAL, PROBLEM and NO_EVIDENCE. Likewise, four task-centered summaries—normal, compensatory, critical and functional incapacity—are not four global health classes. Evidence conflict, invalid measurements and computational failure retain distinct reasons even where a user-facing judgment remains unresolved \[8,15,18,20\].

# Appendix B. Mathematical inheritance and the sixteen-work lineage

R3-X1–X2/C1 and R4-O1–O2 retain their local research identities. R3-O1 is archived below; R5-K1/D1/O3/C2 add implementations for model discrepancy, conservative dynamics, sampling likelihood and sequential policy evaluation. None changes the source-authoritative FF/A/F/N/T meanings.

## B.1 Equation families

| **Source family**        | **Retained role**                                                     | **Treatment in this manuscript**                                                              |
|--------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| FF-(1)–(3), \[8\]        | Real/estimated capacity, realizable patterns and DHR                  | Reproduced with source labels; no new definition or claim of a physiological law              |
| A01–A02, \[20\]          | Coordinating kernel and recursive model composition                   | A01 reproduced; A02 inherited as the composition rule                                         |
| F01–F05, \[20\]          | True dynamics, observation, epistemic update and admissible actions   | F01–F02 reproduced; other roles retained without renumbering                                  |
| F06–F10, \[20\]          | Requirements, realizability and joint feasibility                     | Preserved; F07–F08 trace to FF-(2)–(3)                                                        |
| F11–F19, \[20\]          | Capacity changes, estimation, alignment and separate judgments        | Inherited; no universal engagement-efficiency ratio is introduced                             |
| F20, \[20\]              | Recovery to a predefined usable set and persistence window            | Inherited domain-calibration requirement; sparse samples do not establish continuous recovery |
| F21–F23, \[20\]          | Mixed dynamics, coupled equations and substitutability                | Used as composition obligations, not proof of a solved whole-body simulator                   |
| N-(6)–(11), \[15\]       | Answer equivalence, representation sufficiency and information bounds | N-(8) restated with source assumptions; not claimed as a new theorem                          |
| T1–T5, \[18\]            | Qualification, updating, judgment, forecast and causal strategy       | T2 and T5 displayed; distinct clocks and forecast cutoffs retained                            |
| DC-1–DC-2, this paper    | Elementary conditional approximation-error propagation                | New local labels for an established argument; not a new theorem or a UOHF revision            |
| R2-M1–M5                 | Explanation sets, Bayes option, active inquiry and toy model          | Local implementation expressions; no amendment to FF/A/F/N/T numbering                        |
| R4-O1–O2 (this revision) | Sampling, arrival and qualification as of a cutoff, refining R3-O1    | Research refinement, not a replacement for F02/T1–T5                                          |
| R3-X1–X2/O1/C1           | Regime dynamics, historical observation shorthand and causal target   | Local research expressions; O1 archived, not operational in R6                                |
| R5-K1/D1/O3/C2           | Discrepancy, exchange ODE, sampling likelihood and g-formula          | Standard-method applications with explicit assumptions; no FF/A/F/N/T renumbering             |

## B.2 Source roles

| **Prior work**                              | **Reference** | **Role preserved in the present paper**                                                    |
|---------------------------------------------|---------------|--------------------------------------------------------------------------------------------|
| 1\. Early UOHF V1.0                         | \[4\]         | Historical auditable inference and task-capacity matching; not the current root definition |
| 2\. Early Human Function formulation        | \[5\]         | Historical task-centered formulation; not a replacement for internal/external demand scope |
| 3\. Definition 2.1, revision 2.1.1          | \[6\]         | Authoritative root semantics                                                               |
| 4\. Unification in UOHF                     | \[7\]         | Same-person relationships and type separation                                              |
| 5\. Formal Framework V1.0                   | \[8\]         | Formal objects, axioms and realizability                                                   |
| 6\. Capacity System V1.0                    | \[9\]         | Versioned 18-core/104-specific identities                                                  |
| 7\. HFWM V1.0                               | \[10\]        | Continuing person, state, dynamics, action and updating                                    |
| 8\. Human Function as a Unifying Foundation | \[11\]        | Definition-to-capacity-to-world-model continuity                                           |
| 9\. Human-model interoperability            | \[12\]        | Typed 1 + N composition and four graph views                                               |
| 10\. Body Function Report                   | \[13\]        | Governed readable state interface, not a second reasoner                                   |
| 11\. Modeling the Whole Person              | \[14\]        | Question-relative scope and comparison with existing approaches                            |
| 12\. Human-Function Relations Necessity     | \[15\]        | Conditional necessity and representation sufficiency                                       |
| 13\. What Is a Whole Person?                | \[16\]        | Subject, scope and task validity separated                                                 |
| 14\. Verifiable computational relations     | \[17\]        | Qualified cross-domain transfer and dependent revision                                     |
| 15\. State understanding and prediction     | \[18\]        | Two-clock interfaces and distinct forecasting/causal targets                               |
| 16\. Multimodal sensing to inference        | \[19\]        | Measurement-to-construct-to-person claim qualification                                     |

Source use is version-specific. The local manuscripts underlying \[6–7,9–11,13–20\] were available for direct text comparison. For \[8\], the formal-object and realizability source files were inspected in the author’s UOHF repository; their content identifiers are recorded in the accompanying audit register. The interoperability text \[12\] is available in the HFWM repository. References \[4–5\] are retained as historical catalogue entries and are not mathematical evidence for this paper; their original full texts and first-publication dates were not independently established here. Reference \[16\] is cited as the supplied manuscript, without claiming that a reserved identifier proves publication. Manuscript dates, repository revisions and archival deposits are different fields. Sixteen entries do not constitute sixteen independent validations.

## B.3 Historical local observation shorthand and its replacement scope

R3-O1 below is retained as manuscript-local history, not as a current sampling/arrival model. Its compact R^obs notation did not separately express sampling occurrence and arrival. Section 6 now uses R4-O1–O2 and R5-O3 for those distinct roles. This correction does not alter the authoritative F02 or T1–T5 definitions.


$$
P\left( R_{p,t}^{obs} = 1 \mid H_{p,t \mid k}^{avail},A_{p,t - 1},C_{p,t};\psi \right).
$$


*Archived local R3-O1. Source-local notation retained; not invoked by the R5 likelihood calculation.*

# Appendix C. Bounded reference execution and reproducibility

R8 reproduction: place r8_reference.py and test_r8_reference.py in one directory and run \`python test_r8_reference.py\`. The current suite has 74 named tests and writes r8_reference_results.json. This includes R6’s 50 tests, 18 added in R7, and six R8 checks that known engagement cannot be inferred when capacity remains NO_EVIDENCE. All use stipulated synthetic inputs; Python 3.10+ and the standard library suffice. ISSUED_AS_OF_LOG is not a trusted timestamp; RETROSPECTIVE_REPLAY is not a historically issued forecast.

The code uses a two-dimensional exact feasible set and a two-compartment ODE, not an organ atlas or full physiological twin. It implements selected timing and evidence operations, not every graph, solver or clinical inference in Algorithm 1. Simulated knowledge times are supplied inputs; a deployment must supply trusted transaction time and immutable storage. Table C1 separates executed scope from remaining validation.

The Appendix C event ledger handles only two dimensionless constructs, total and difference, with known reference truth. Without qualified real instruments, construct transfer or task-to-capacity rules, even a perfectly replayable record cannot authorize a patient-level capacity or engagement judgment.

The R6 BinaryStateLedger illustrates stipulated two-state hidden Markov filtering, dual-time replay and frozen predictions. R7 separates registered as-of-log forecasts from later replay, disallows future state targets in the filtering API, and freezes qualified source dependencies. A second toy example separately tests capacity and actual-engagement warrants. The present 74 tests comprise R6’s 50, 18 R7 tests and six R8 tests within one suite; they are not participant observations or clinical construct validations. Distinct synthetic state examples must not be interpreted as one identified physiological person state. R8 fixes a branch that previously gave NORMAL engagement despite unresolved demand-bound capacity, contrary to the inherited runtime rule.

Table C1. R8 reference execution and remaining validation.

| Target                     | R8 executed scope                                                          | Still unvalidated                                                       |
|----------------------------|----------------------------------------------------------------------------|-------------------------------------------------------------------------|
| Time and frozen outputs    | Reject backdates/future observations; read-only snapshots; correct horizon | Trusted wall-clock, persistent transactions and production security     |
| Evidence and target bounds | Exact noisy intersections; conflicts; retained difference-only evidence    | Clinical error distributions, construct validity and real-source fusion |
| Individual isolation       | No cross-person revoke/reuse in the reference API                          | Real identity linkage and multi-institution governance                  |
| Observation process        | Known-law Bayes and non-identification counterexample                      | Unknown monitoring mechanisms and real missing-not-at-random inference  |
| Dynamics and causality     | Analytic ODE comparison; exact g-formula/oracle agreement                  | Calibrated physiology, human effects and prospective outcome benefit    |

# References

References \[4–19\] identify author-originated research sources, not sixteen independently validated journal studies. Source versions and public archival identifiers are retained where supplied; uncertain publication dates are not used to establish priority.

\[1\] National Academies of Sciences, Engineering, and Medicine. Foundational Research Gaps and Future Directions for Digital Twins. Washington, DC: The National Academies Press; 2024. doi:10.17226/26894.

\[2\] De Domenico M, Allegri L, Caldarelli G, d’Andrea V, Di Camillo B, Rocha LM, Rozum J, Sbarbati R, Zambelli F. Challenges and opportunities for digital twins in precision medicine from a complex systems perspective. npj Digital Medicine. 2025;8:37. doi:10.1038/s41746-024-01402-3.

\[3\] Montagud A. Systems biology at the body scale: Toward adaptive digital twins in precision medicine. Current Opinion in Systems Biology. 2026;44:100592. doi:10.1016/j.coisb.2026.100592.

\[4\] Che L. UOHF V1.0: An Auditable Human-Function Inference and Safety-Constrained Decision-Support Framework. Version 1.0, publication revision 1.0.1. Historical preprint; 2026. doi:10.5281/zenodo.21630183.

\[5\] Che L. 人体功能：身体在任务边界内被正常调用的能力 \[Human function: the body’s capacity to be appropriately engaged within task boundaries\]. Historical formulation identified in the author’s research-series catalogue; 2026. Archival identifier supplied in that catalogue: doi:10.5281/zenodo.20711332.

\[6\] Che L. UOHF Definition 2.1: Unified Ontology of Human Function. Nomenclature revision 2.1.1. Author preprint; 2026. doi:10.5281/zenodo.21630406.

\[7\] Che L. Unification in the Unified Ontology of Human Function: A Whole-Person Conceptual Framework Centered on Human Function and Functional Engagement. Version 1.0.2. Author preprint; 2026. doi:10.5281/zenodo.21635694.

\[8\] Che L. A Formal Framework for Human Function in UOHF: Capacity, Functional Engagement, Demand-Bounded Realizability, and Evidence-Constrained Decision Support. Version 1.0. Author preprint; 2026. doi:10.5281/zenodo.21721599.

\[9\] Che L. The UOHF Human Function Capacity System, Version 1.0: Unified Definitions of 18 Core and 104 Specific Human Functional Capacities. Author preprint; 2026. doi:10.5281/zenodo.21975100.

\[10\] Che L. The Human Function World Model: Modeling the Whole Person Through Human Function Across Tasks, States, Actions, and Longitudinal Change. Version 1.0, revised 10 September 2026. Author preprint. doi:10.5281/zenodo.22685308.

\[11\] Che L. Human Function as a Unifying Foundation for Modeling the Whole Person: From Capacity and Functional Engagement to the Human Function World Model. Author manuscript; 2026. Supplied manuscript; no archival identifier is asserted for this version.

\[12\] Che L. Connecting Human Models Through Human Function: Toward a Common Computational Protocol for Whole-Person Modeling. Version 1.0. Author preprint; 2026. doi:10.5281/zenodo.23180973.

\[13\] Che L. From Discipline-Specific Assessments to Shared Functional Judgments: The Body Function Report as a Computable Person-State Interface in UOHF/HFWM. Author manuscript/preprint; 2026. doi:10.5281/zenodo.23292132.

\[14\] Che L. Modeling the Whole Person: Unresolved Questions in Current Medical, Physiological, and Health World Models and a Response from the Human Function World Model. Author manuscript/preprint; 2026. doi:10.5281/zenodo.23290873.

\[15\] Che L. Human-Function Relations as Necessary Conditions for Whole-Person Judgment: Task–Mechanism Mapping, Evidence-Constrained Inference and Longitudinal Revision. Version 1.3. Author preprint; 23 October 2026. doi:10.5281/zenodo.23598781.

\[16\] Che L. What Is a Whole Person? Toward an Ontological and Computational Definition for Whole-Person Modeling. Author manuscript; 25 October 2026. Supplied English manuscript; an unverified archival-publication status is not asserted.

\[17\] Che L. From Heterogeneous Human Data to Verifiable Whole-Person Computational Relations: A Human-Function-Based Relational Specification and Cross-Disciplinary Evaluation Protocol. Revision 0.8. Author manuscript/preprint; 3 November 2026. doi:10.5281/zenodo.23922582.

\[18\] Che L. From Human-Function Relations to Whole-Person State Understanding and Future Prediction: A Demand–Capacity–Engagement Temporal Specification, Prior-Art Comparison and Falsifiable Validation Protocol. Author manuscript/preprint; 4 November 2026. doi:10.5281/zenodo.23934150.

\[19\] Che L. From Multimodal Sensing to Warranted Whole-Person Inference: A Human-Function-Based Measurement-to-Claim Specification and Falsifiable Validation Protocol. Author manuscript/preprint; 4 November 2026. doi:10.5281/zenodo.23936454.

\[20\] MoveTips Research & Engineering. 人体功能世界模型：计算架构、能力标准与调用标准 \[HFWM Computational Architecture, Capacity Standards and Functional Engagement Standards\]. Version 1.0-DRAFT; 30 September 2026. Internal design specification.

\[21\] World Health Organization. International Classification of Functioning, Disability and Health: ICF. Geneva: World Health Organization; 2001.

\[22\] Villaverde AF, Tsiantis N, Banga JR. Full observability and estimation of unknown inputs, states and parameters of nonlinear biological models. Journal of the Royal Society Interface. 2019;16:20190043. doi:10.1098/rsif.2019.0043.

\[23\] Zenker S, Rubin J, Clermont G. From inverse problems in mathematical physiology to quantitative differential diagnoses. PLoS Computational Biology. 2007;3(11):e204. doi:10.1371/journal.pcbi.0030204. Correction: 2019;15(6):e1007155, doi:10.1371/journal.pcbi.1007155; the corrected model equation is not reproduced here.

\[24\] Kapteyn MG, Pretorius JVR, Willcox KE. A probabilistic graphical model foundation for enabling predictive digital twins at scale. Nature Computational Science. 2021;1:337–347. doi:10.1038/s43588-021-00069-0.

\[25\] CellML Editors. CellML 2.0 Specification, Release 2.0.1. 31 January 2023. Official normative specification: https://www.cellml.org/specifications/cellml_2.0/cellml_2_0_normative_specification.pdf. See also Clerx M, Cooling MT, Cooper J, et al. CellML 2.0.1. Journal of Integrative Bioinformatics. 2023;20(1):20230003. doi:10.1515/jib-2023-0003.

\[26\] Modelica Association. Functional Mock-up Interface Specification, Version 3.0.2. 27 November 2024. https://fmi-standard.org/docs/3.0.2/ (accessed 14 November 2026).

\[27\] Lebo T, Sahoo S, McGuinness D, editors. PROV-O: The PROV Ontology. W3C Recommendation; 30 April 2013. https://www.w3.org/TR/prov-o/.

\[28\] HL7 International. FHIR Release 5 (v5.0.0): Observation. 2023. https://hl7.org/fhir/R5/observation.html (accessed 14 November 2026).

\[29\] Goldsack JC, Coravos A, Bakker JP, et al. Verification, analytical validation, and clinical validation (V3): the foundation of determining fit-for-purpose for Biometric Monitoring Technologies (BioMeTs). npj Digital Medicine. 2020;3:55. doi:10.1038/s41746-020-0260-4.

\[30\] Hernán MA, Robins JM. Causal Inference: What If. Boca Raton: Chapman & Hall/CRC; 2020. Author’s online edition: https://miguelhernan.org/whatifbook (accessed 14 November 2026).

\[31\] Wang Y, Smith GE, Lipori GP, Sun RC, Shenkman EA, Liu M, Wu Y, Guo Y. Structural requirements for intelligent clinical digital twins in feedback-driven care. npj Health Systems. 2026;3:83. doi:10.1038/s44401-026-00143-7.

\[32\] An G, Cockrell C. A design specification for Critical Illness Digital Twins to cure sepsis: responding to the National Academies of Sciences, Engineering and Medicine Report: Foundational Research Gaps and Future Directions for Digital Twins. arXiv preprint; 2024. arXiv:2405.05301.

\[33\] Peherstorfer B, Willcox K, Gunzburger M. Survey of multifidelity methods in uncertainty propagation, inference, and optimization. SIAM Review. 2018;60(3):550–591. doi:10.1137/16M1082469.

\[34\] US Food and Drug Administration. Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions: Guidance for Industry and Food and Drug Administration Staff. November 2023.

\[35\] Gneiting T, Raftery AE. Strictly proper scoring rules, prediction, and estimation. Journal of the American Statistical Association. 2007;102:359–378. doi:10.1198/016214506000001437.

\[36\] Vasey B, Nagendran M, Campbell B, et al. Reporting guideline for the early-stage clinical evaluation of decision support systems driven by artificial intelligence: DECIDE-AI. Nature Medicine. 2022;28:924–933. doi:10.1038/s41591-022-01772-9.

\[37\] Burr C, Anderson J, Arana S, et al. Trustworthy and Ethical Assurance of Digital Twins: Putting the Gemini Principles into Practice. The Alan Turing Institute; 2024. Version 1. doi:10.5281/zenodo.14216050.

\[38\] Felsky D, Cannitelli A, Pipitone J. Whole Person Modeling: a transdisciplinary approach to mental health research. Discover Mental Health. 2023;3:16. doi:10.1007/s44192-023-00041-6.

\[39\] Mohsen Y, Trayanova NA. Digital System Physiology: Integrating Mechanistic Models, Artificial Intelligence, and Digital Twins. Annual Review of Physiology. Review in Advance, 28 October 2026; volume 89, in press. doi:10.1146/annurev-physiol-040225-113230.

\[40\] Krishnamurthi V, Edirisinghe R, John SE, Wickramasinghe N, Plebanski M. Designing evaluation rubrics for the development of virtual human twins in healthcare. Journal of the American Medical Informatics Association. Published online 19 October 2026:ocag174. doi:10.1093/jamia/ocag174.

\[41\] Bickenbach J, Rubinelli S, Baffone C, Stucki G. The human functioning revolution: implications for health systems and sciences. Frontiers in Science. 2023;1:1118512. doi:10.3389/fsci.2023.1118512.

\[42\] Chaloner K, Verdinelli I. Bayesian Experimental Design: A Review. Statistical Science. 1995;10(3):273–304. doi:10.1214/ss/1177009939.

\[43\] Brynjarsdóttir J, O’Hagan A. Learning about physical parameters: the importance of model discrepancy. Inverse Problems. 2014;30(11):114007. doi:10.1088/0266-5611/30/11/114007.

\[44\] Liang Y, Lu W, Ying Z. Joint Modeling and Analysis of Longitudinal Data with Informative Observation Times. Biometrics. 2009;65(2):377–384. doi:10.1111/j.1541-0420.2008.01104.x.

\[45\] Hipler R, Hosseinkhani E, Leucker M, Thoma D, Vosteen LB. Monitoring and Diagnosing Contracts for Digital Twin-Enabled Systems. In: Margaria T, Steffen B, editors. Leveraging Applications of Formal Methods, Verification and Validation. Bridging Gaps between Software and System Contracts. ISoLA 2026. Lecture Notes in Computer Science, vol. 17143. Springer; 2027 \[published online 22 October 2026\]. doi:10.1007/978-3-032-40118-2_11.

\[46\] Vallée A. From digital twins to clinically trustworthy twins: a clinical-claim-based validation framework for personalized digital health. Frontiers in Digital Health. 2026;8. Published 3 August 2026. doi:10.3389/fdgth.2026.1908794.

\[47\] Vallée A. Validating medical digital twins for clinical decision support: beyond predictive accuracy. JAMIA Open. 2026;9(4):ooag160. Published 4 August 2026. doi:10.1093/jamiaopen/ooag160.
