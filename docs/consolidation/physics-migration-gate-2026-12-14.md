# 物理译著迁移放行清单（2026-12-14）

源基线 `aaaaa7b0d60e7b3b49318e1dc432e7ad7f4207e0`。本轮仅记录仓库结构及拟议路由，不复制译稿。源与两个目标均为私有仓库，但协作者及邀请列表 API 在当前连接中不可用，无法证明访问范围不扩大。四本书的原著或现代译本权利声明必须保留；未经授权不得公开发行或扩大分发范围。路由仅为建议，真实迁移需复核目标既有分类、依赖及书目索引。

| 项目ID | 目标 | 目标基线 | 源文件数 | 同哈希候选 | 目标路径已有文件 |
|---|---|---|---:|---:|---:|
| cicogna-mathematical-methods | jackxiang0329-source/ruoshui_math_tran / `books/cicogna-mathematical-methods/` | `eed6848b028aeb3422a6c0fbe396063fa10da73e` | 89 | 1 | 0 |
| mccluskey-mcmaster-integration-complex | jackxiang0329-source/ruoshui-complex-analysis / `04-integral-transforms/mccluskey-mcmaster-integration-complex/` | `f8938b42f1ed553001870a2a0a34f1ed6effa340` | 162 | 0 | 0 |
| ron-gordon-complex-integration | jackxiang0329-source/ruoshui-complex-analysis / `04-integral-transforms/ron-gordon-complex-integration/` | `f8938b42f1ed553001870a2a0a34f1ed6effa340` | 171 | 0 | 0 |
| newton-principia-zh | jackxiang0329-source/ruoshui_math_tran / `books/newton-principia-zh/` | `eed6848b028aeb3422a6c0fbe396063fa10da73e` | 1018 | 0 | 0 |

跨书管理文件 31 个，另行逐项迁移或复用，不计入四个书级目录。模板同哈希不等于可删除局部类文件。

## 权限关卡

在已登录并具有两个私有仓库管理员访问权的本地 GitHub CLI 环境执行 `python docs/consolidation/check_migration_access.py 源仓库 目标仓库`，结果只涵盖当时的协作者权限与目标待接受邀请。必须另查 GitHub Apps、Actions、部署密钥、分叉与授权条款，重新确认后才可迁移。测试文件 `test_check_migration_access.py` 在本地运行 4 个单元测试通过，远端代码 blob 与实测源码相同。当前真实账户 ACL 检查未通过（接口不支持），不可伪造通过结果。

## 当前 CI 障碍

数学综合题库 PR #3、#5、#6 最新 CI 运行 ID 49230830253、49231437605、49232574188 均为 failure；均约 3 秒结束，任务步骤未返回。未取得 TeX 执行证据，不能定位为具体编译错误，也不算验收通过。原仓库不删除、不提前归档。
