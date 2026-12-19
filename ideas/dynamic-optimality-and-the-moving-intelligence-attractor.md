# Appendix F — Dynamic Optimality and the Moving Intelligence Attractor

*The Intelligence Attractor Hypothesis · Vitalii Zhyliaiev · Discussion draft · 19 December 2026*

The dynamic extension of the Intelligence Attractor Hypothesis concerns convergence in the rules by which independent systems allocate limited resources to deliberation, action, and architectural modification. The relevant comparison is how these decisions vary with available information, remaining time, and the cost of transitions between architectures.

## F.1. Dynamic optimality

For a specified objective, initial state, evaluation horizon, and set of admissible transformations, a policy determines actions conditional on the information available at each decision. A dynamically optimal policy maximizes the expected value of the specified objective over the evaluation horizon, accounting for the costs of implementing the policy.

The optimal choice at a given time depends on how the current action affects the system’s future options. A temporary reduction in performance may be optimal if it enables a sufficient expected gain over the remaining horizon. Under uncertainty, a single policy may generate distinct developmental trajectories.

## F.2. Sources of variation in the optimum

The dynamic context described in Sections 3 and 12 of [IAH v0.1](https://zhyliaiev.eu/papers/intelligence-attractor-hypothesis-v0.1.pdf) admits three distinct mechanisms.

**Environmental change** alters the consequences of available actions. In multi-agent systems, adaptation by each agent may change the conditions under which other agents optimize.

**Knowledge acquisition** changes the set of solutions known to a system. Discovering a previously unknown option may improve the best known performance while the physical frontier remains fixed.

**Architectural modification** changes the operations a system can perform within its resource and time constraints. In particular, it can alter which observations the system can incorporate before a decision becomes irreversible.

When the initial specification permits these changes, the optimal action may vary over time under a fixed objective. Expanding the rules of admissibility defines a new domain for evaluating the hypothesis.

## F.3. Limits of self-optimization

Optimization costs include information acquisition, computation, delayed action, evaluation of alternatives, redesign, and the consequences of failed modifications. They also include the cost of assessing whether further deliberation is warranted. Each cost enters the objective or the relevant resource constraint once.

If no feasible continuation of deliberation or redesign yields greater expected value over the remaining horizon than immediate action, terminating optimization is optimal. This criterion does not require the system to compute the exact value of every alternative or to establish its own optimality.

## F.4. Interdependence of architecture and strategy

Architecture determines the available means of acquiring, storing, and processing information. Strategy, in turn, determines which architectural changes could improve performance. An architectural change can alter the method of solving a task while preserving its objective.

In particular, reducing action execution time may allow a system to defer commitment until additional information becomes available. Timely observation may then reduce the need for prediction. Under these conditions, greater capability is compatible with lower computational expenditure on specific functions.

## F.5. Necessity of functional properties

For a prespecified property, compare the performance frontier over all admissible systems with the frontier attainable in the absence of that property. The latter requires reoptimization over all remaining admissible characteristics.

If the gap between the two frontiers is positive, every system whose regret relative to the full frontier is smaller than that gap must possess the property. Several architectures may implement the same necessary function. The necessity of a particular architecture therefore requires a separate argument.

## F.6. Convergence hypotheses

**Convergence of resource allocation policies.** Within a prespecified near-frontier regime, independent systems are predicted to disagree less often about whether to continue deliberating, act, or initiate redesign as their performance approaches the frontier under comparable conditions. The prediction extends to how these decisions vary with available time, the informativeness of observations, and redesign costs.

**Recurrent convergence.** Consistent with B.2–B.4, independent systems may gain access to a new solution method at different times. This may temporarily increase their functional differences. The additional prediction is that divergence between decision policies subsequently decreases within a prespecified interval after the option becomes available to all systems under comparison.

**Origin attenuation.** Under comparable current conditions, admissible transformations, and transition costs, the influence of initial architecture and training history on decision policies is predicted to decline. When transition costs depend on inherited architecture, a common policy can prescribe different optimal actions.

**Strong conjecture.** Within a specified domain, there exists a unique limiting class of functionally equivalent policies for allocating resources over time. For every sequence of systems whose performance approaches the common frontier, the functional distance from their policies to this class tends to zero. Uniqueness of a developmental trajectory and uniqueness of physical realization are separate conjectures.

## F.7. Falsification and limits of inference

The descriptive level, measure of policy disagreement, admissible transformations, method of estimating the frontier, and observation interval must be specified before examining results. Agreement in states where only one action is compatible with the specified performance level does not by itself establish a shared decision policy under other conditions.

Persistent or increasing disagreement near the frontier counts against convergence in the stated domain. Failure to converge again within the specified interval counts against recurrent convergence. Persistent origin effects are assessed separately. If systems fail to approach the specified frontier, the limiting claim remains untested.

Two sequences of systems approaching the common frontier whose corresponding policies remain at least a fixed positive distance apart suffice to refute the strong conjecture. A subsequent expansion of the design space preserves the force of that result in the original domain.

## F.8. Relation to prior work

Relevant antecedents include optimal programs under architectural and environmental constraints [F1], selection of computations according to their expected contribution to decision quality [F2], and the joint evolution of morphology and control [F3]. The proposed extension of IAH concerns recurrent convergence in the rules by which independent systems determine whether and when to modify their own decision mechanisms.

## F.9. A finite separation of two predictions of Weak IAH

**Proposition.** Two optimization processes can have identical distributions of performance and functional policies at each of two successive stages, with the same decline in mean pairwise disagreement, while the effect of origin persists in one process and vanishes in the other. The distributions here are pooled over origins.

### F.9.1. Decision problem

The horizon N is drawn uniformly from {5, 6, 7} and observed before commitment. The agent either retains architecture A or converts to B for the entire horizon. The two options yield expected returns of 7 and 9 units per period, respectively. Conversion incurs a one-time cost C. These values specify the model. The only admissible decision is the initial choice of A or B conditional on N.

The returns are 7N and 9N − C. Conversion is strictly preferable when 2N > C. At C = 12 the returns are 35 and 33 for N = 5, 42 and 42 for N = 6, and 49 and 51 for N = 7. The tie is sensitive to cost. At N = 6, setting C to 11 favors B and setting it to 13 favors A.

Represent a deterministic policy by its three choices in order of increasing N. Define functional distance as the fraction of these three conditions in which two policies disagree. Define regret as the difference between the optimal expected return, 128/3, and the policy’s expected return averaged over the three horizons.

**Exact enumeration.** Of the eight admissible policies, AAB and ABB have zero regret. AAA, ABA, BAB and BBB have regret 2/3. BAA and BBA have regret 4/3. The two optima differ on a condition of positive probability and have distance 1/3. Constant sequences at the two optima violate the strong conjecture of F.6 in this domain.

### F.9.2. Two optimization processes

Let origin O be a randomly assigned initial preference for A or B, each with probability 1/2. Origin has no effect on payoffs. At the initial stage, set the decision at N = 6 equal to O. Independently and uniformly select one of the two remaining horizons at which to make the suboptimal choice. The initial distribution is uniform over the four policies with regret 2/3.

Both processes correct the single costly error. Process I preserves the initial choice at N = 6. Process II independently resamples that choice with equal probabilities during optimization. Each resulting policy is deterministic once selected. Both processes assign probability 1/2 to each optimal policy after pooling over origins.

**Functional narrowing.** Draw two runs independently, allowing identical policies. Initially, the probability of disagreement is 1/2 at each horizon. Finally it is zero at N = 5 and N = 7 and remains 1/2 at N = 6. The mean distance therefore falls from 1/2 to 1/6 in both processes.

**Origin sensitivity.** Define S as the absolute difference between the probabilities of choosing B at N = 6 under the two assigned origins. Initially S = 1. After optimization, S remains 1 in Process I and falls to 0 in Process II. This establishes the proposition.

Even the full distribution of final policies pooled over origins cannot distinguish these two processes. Measuring origin attenuation requires information linking origin to outcome. A decline in overall disagreement alone is insufficient.

### F.9.3. Scope of the result

The construction establishes logical separation for the specified distance and origin measure. It makes no frequency claim about learned systems. Values at three discrete regret levels do not establish an asymptotic trend. The example uses an attained maximum. If a supremum is unattained, convergence to a limiting class requires separate analysis under [E.3](https://github.com/vitalii87/intelligence-attractor-hypothesis/blob/main/ideas/speculative-limits.md#e3-uniqueness-and-approach-to-the-limit). Under [E.5](https://github.com/vitalii87/intelligence-attractor-hypothesis/blob/main/ideas/speculative-limits.md#e5-empirical-access), the local counterexample leaves the unrestricted physical conjecture U3 open.

## F.10. Proposed test of recurrent convergence

**Calibration.** Use the exact values in F.9 to verify that an evaluator recovers the same decline in disagreement for both processes and different changes in S. These constructed processes serve as controls. Evidence about independently learned policies requires separate runs.

**Domain and access.** In a finite extension, start with two available designs and introduce a third with a different operating return and conversion cost. Specify all options, transition rules, and costs in advance. Enumerate optimal policies before and after expansion. Include exact ties and small prespecified cost perturbations that remove them. Reserve combinations of horizons and costs for evaluation only.

**Independent runs.** Randomize initial preferences independently of the access condition. Compare scheduled simultaneous access, independent discovery, and a control with no expansion. Keep optimization budgets and observation interfaces matched. Supply no policy or tie-breaking rule. Use the simultaneous-access group for the primary test. Report time to discovery and all failures separately in the discovery group.

**Outcomes.** At fixed checkpoints evaluate each lineage on the same conditions. Estimate mean pairwise disagreement and the effect of assigned origin on prespecified decisions separately. Report tied and uniquely optimal conditions separately. For each regret band, compute the expected disagreement under independent uniform sampling from the enumerated policies in that band. This reference quantifies how much agreement the selection of high-scoring policies alone can produce under that sampling convention.

**Decision criteria.** Before collecting results, specify sample size, regret bands, observation windows, minimum meaningful declines, and uncertainty estimates based on independent lineages. Test for narrowing before expansion and again from the first post-access checkpoint to the end of the fixed adaptation window. Report the corresponding changes in the control group. An initial increase in disagreement is optional. Failure to recover the prespecified decline despite reaching the target performance band weighs against recurrence. Persistence of the assigned-origin effect weighs against attenuation even if disagreement declines. Insufficient precision or failure to reach the target band leaves the corresponding claim unresolved.

This protocol extends the [IAH experimental program](https://github.com/vitalii87/intelligence-attractor-hypothesis/blob/main/ideas/experimental-program.md). [IAH Arena](https://github.com/vitalii87/intelligence-attractor-hypothesis/blob/main/arena/README.md) is a candidate implementation environment. No Arena experiment is reported here.

## F.11. The Dynamic Optimal Balance Hypothesis

**Central conjecture.** One fundamental manifestation of the intelligence attractor may be the convergence of independent intelligent systems toward a context-dependent optimal balance among their functional, cognitive, architectural, and resource characteristics.

The optimal balance depends on the current state of the environment, available information, physical constraints, the objective, and expected future conditions. Balance permits unequal allocations, including the complete elimination of a function. Overall performance may improve as individual capabilities either expand or contract.

**Dynamics of adaptation.** In a changing environment, a system may optimize the timing, rate, and extent of its own reconfiguration while accounting for the cost of the transition. Retaining the current architecture may be optimal if the new conditions are expected to persist for too short a period to recover that cost.

**Recursion.** Assessing whether to reallocate resources itself consumes time and computation. The allocation policy therefore also governs how much the system spends on finding and revising that policy. The stopping criterion in F.3 applies to this process as well.

**Testable prediction.** Within a prespecified near-frontier regime, independent systems are expected to respond more similarly to matched changes in conditions as performance approaches the frontier. In particular, at comparable transition costs, one can measure how changes in the expected duration of new conditions affect whether and when systems initiate redesign. Agreement in resource allocation at one instant does not establish convergence of adaptation policies.

**Strong conjecture.** Under fully specified conditions, there may be a unique class of functionally equivalent optimal policies for maintaining dynamic balance. Convergence of all near-optimal systems to this class is an additional claim in the sense of F.6. As F.9 shows, distinct policies can remain equally optimal in some domains.

## References

[F1] S. J. Russell and D. Subramanian (1995). [Provably Bounded-Optimal Agents](https://arxiv.org/abs/cs/9505103). Journal of Artificial Intelligence Research, 2, 575–609.

[F2] N. Hay, S. Russell, D. Tolpin and S. E. Shimony (2012). [Selecting Computations: Theory and Applications](https://arxiv.org/abs/1207.5879). arXiv:1207.5879.

[F3] K. Sims (1994). [Evolving Virtual Creatures](https://www.karlsims.com/papers/siggraph94.pdf). Proceedings of SIGGRAPH ’94, 15–22.

*The author developed these conjectures with AI assistance in formulation, construction of the finite model, protocol design, and editing. The numerical results in F.9 are exact calculations within the stated model. This appendix reports no empirical results.*
