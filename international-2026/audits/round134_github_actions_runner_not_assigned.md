# Round134 · GitHub Actions runner-level failure diagnosis (not a TeX test failure)

Observed at 2026-11-11, from the **connected GitHub repository REST API**, without guessing from source:
- TFJM² 2026 full build: [run 43021289305](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43021289305), job `tfjm_source_and_pdf` ID **130524842364**. Result `failure`; `runner_id=0`, empty `runner_name`, `steps=[]`. Job timestamp 2026-11-11T12:32:58Z → 12:33:00Z.
- Nationwide Chinese math league original build: [run 43021289653](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43021289653), job `questions_only` ID **130524843063**. Identical `failure`, `runner_id=0`, empty `runner_name`, `steps=[]`, ~2 sec.
- Previous TFJM run [43015794973](https://github.com/jackxiang0329-source/ruoshui-highschool-math/actions/runs/43015794973) was also unsuccessful. The requested job logs returned `BlobNotFound` and no executed step list.

## Diagnosis supported by API data
Both **independent workflows**, one for `international-2026/` and one for the original nationwide math pipeline, failed **before a runner was recorded as assigned and with zero steps recorded**. Therefore there is **no evidence that any Python source checker, dependency installation, or XeLaTeX command ran or failed**. Do not misattribute this to an incorrect TFJM LaTeX formula. The current script and source-check logic were separately reviewed and executed for selected examples against GitHub source text in the assistant environment; that is not equivalent to successful GitHub Actions execution.

Possible reasons include repository/account-side runner availability, an Actions usage/budget or billing block, or a GitHub platform issue. **The REST fields do not expose an unambiguous root cause.**

Official GitHub troubleshooting: https://docs.github.com/en/actions/how-tos/troubleshoot-workflows and billing/usage: https://docs.github.com/en/billing/concepts/product-billing/github-actions .

## Zero-cost user-side checks
1. Visit one of the above GitHub Actions run pages signed in and inspect any top banner/annotation, especially a spending-limit or payment message. That message is not included in the available REST response.
2. In GitHub account Settings → Billing and licensing → Usage, inspect the Actions allowance/budget and account restrictions; also review repository Settings → Actions permissions.
3. If included usage is available and no local restriction is visible, contact GitHub Support with the two run IDs, job IDs, and `runner_id=0/steps=[]` evidence. **Do not add a paid plan/payment method merely because this report exists**; the user prefers free hosting.

Until a new run is **actually assigned a runner and executes steps**, we cannot call the TFJM latest full paper "two-pass GitHub XeLaTeX compiled". No strict whole-paper certification is added; existing **14/50** remains unchanged. The current job runs are left untouched and existing domestic scheduled jobs are preserved.
