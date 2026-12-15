# 嵌套工作流归档索引

旧子项目的 `.github/workflows/` 在合并仓库中不是 GitHub Actions 自动执行入口。本次只进行原样迁移，保留完整 Git blob 与原始路径映射；不恢复或启用历史工作流，不改变现有根工作流。恢复专项 CI 时须适配仓库根路径、逐项核验触发规则、权限与真实运行结果。

整理前提交：`d85abc03f67980f9a46316f4960ade00f8a07643`。

| 原路径 | 归档文件 | 原始 Git blob SHA |
|---|---|---|
| `delivery-packs/.github/workflows/ens-ulm-archive.yml` | [delivery-packs/ens-ulm-archive.yml ](delivery-packs/ens-ulm-archive.yml) | `550f828c68713a58ccc0cde0f993d224db122e78` |
| `delivery-packs/.github/workflows/landau-siegel-2026.yml` | [delivery-packs/landau-siegel-2026.yml ](delivery-packs/landau-siegel-2026.yml) | `5feb9850bd49a0880f9e3ba704c00ccaff687f5f` |
| `highschool/.github/workflows/build.yml` | [highschool/build.yml ](highschool/build.yml) | `5e15eb40fd86c66aea187a93fd7abfdc15c612c9` |
| `highschool/.github/workflows/international-tfjm-v2.yml` | [highschool/international-tfjm-v2.yml ](highschool/international-tfjm-v2.yml) | `9d8310dfd2390f762d12225b18379cf43c2e938f` |
| `university/.github/workflows/elegant-math-books.yml` | [university/elegant-math-books.yml ](university/elegant-math-books.yml) | `7b8077ddf533f00b2e9309261232fea07ff7cded` |
| `university/.github/workflows/math-books-static-qc.yml` | [university/math-books-static-qc.yml ](university/math-books-static-qc.yml) | `82ee5184e62792b8d56144de07b5c0b455af3d44` |
| `university/.github/workflows/pu-heping-elegantbook.yml` | [university/pu-heping-elegantbook.yml ](university/pu-heping-elegantbook.yml) | `a9dc567df9b0eff1d3f7500c096868c7103e86ff` |
| `university/.github/workflows/soviet-russian-tex.yml` | [university/soviet-russian-tex.yml ](university/soviet-russian-tex.yml) | `f240622eeb7231ec3028f20ccf4d03ff11a03edb` |
