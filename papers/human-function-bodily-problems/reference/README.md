# Finite construction / 有限构造复现

This is the exact 249-line Appendix D code of the two manuscripts, not the HFWM production engine. It uses only the Python 3 standard library.

```bash
python open_knowledge_verify.py
python open_knowledge_verify.py results.json
```

Verification during repository integration reproduced the manuscript's reported results: 72 base situations, 32 availability masks per situation, 2,304 configurations, 9,216 query comparisons, 0 generic-comparator disagreements, 0 truth-retention violations, 288 contradictory inputs with 1,152 conflict query checks, 8 dependency-revision transitions, 36 mechanism-coupled situations and 24 corresponding checks. The joint projection has 8 mixed classes out of 32; restoring demand leaves 0 mixed coverage classes. The stipulated two-situation heat-balance contrast produces storage values 1 and 3, with verdicts UNRESOLVED, SUPPORTED_FALSE and SUPPORTED_TRUE as pathway evidence is supplied.

All results concern stipulated finite assumptions. They do not validate a human mechanism, prove clinical superiority, establish biological thresholds or demonstrate new disease discovery. See [English manuscript](../HUMAN_FUNCTION_BODILY_PROBLEMS_EN.md) and [中文论文](../HUMAN_FUNCTION_BODILY_PROBLEMS_ZH.md).
