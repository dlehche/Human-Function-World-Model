# R8 synthetic reference and tests / R8 合成参考程序

This directory contains **author-originated, bounded research code** associated with the R8 theoretical/computational manuscript. It is *not* production HFWM, a validated clinical decision tool or a human physiological simulator.

Files:

- [r8_reference.py](r8_reference.py): dimensionless dynamics, source/event logic, bounded state calculations, and limited capacity–engagement interpretation.
- [test_r8_reference.py](test_r8_reference.py): 74 named synthetic regression/unit tests.
- [r8_reference_results.json](r8_reference_results.json): reference result snapshot.

Reproduce with Python 3.10+ (standard library only):

```sh
python -m unittest -q test_r8_reference.py
```

Expected test result: `Ran 74 tests`, `OK`.

These tests establish only the behavior of the stipulated examples. The independently calculated 240 finite cases produce the **same** answers as the reference solver; they do not demonstrate numerical superiority, human construct validity, clinically calibrated prediction, or individual treatment effects.

中文说明：这些是作者构造的无量纲数学/软件测试，不是人体真实数据、生产系统或医学有效性试验。
