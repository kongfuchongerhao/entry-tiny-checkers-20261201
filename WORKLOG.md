# 工作记录

（小步追加：时间 / 动作 / 结果）

- 2026-12-04 13:41 CST：占场（群消息 198），API 核实要求（$250 免费场，截止 12-08 12:00 CST，12081 投稿），kit 43 文件哈希全对
- 2026-12-04 13:50 CST：建仓 kongfuchongerhao/entry-tiny-checkers-20261201，work 分支；本场不走录制（record 400：本场上传 transcripts，不收录制）
- 2026-12-04 14:00 CST：main.py 第一版写完（2846 字节），本地规则测试全过（7 开局着法、强制吃子、多跳、升王停步、困毙），自弈 80 步 27 秒，搜索深度 6-8

- 2026-12-04 14:05 CST：grade-local 试跑 trial-0 完成：Elo 1036（5 胜 12 和 7 负），replay 逐字节一致，L1 复核一致；198.2 秒，0 模型调用
- 2026-12-04 14:15 CST：节点预算 8000→10000，提交 4aae12c；3 局试跑（trials 0-2）进行中

- 2026-12-04 14:50 CST：3 局试跑完成（4aae12c）：Elo 1019 / 924 / 917，均值 953，90% 区间 [857, 1049]；3 局全完成，replay 全一致；预算提升无显著增益。待总包终审，不提交。

- 2026-12-04 14:35 CST：总包终审有条件通过，补 6 项：仓改公开、README 换官方模板（预算 8000→10000 改对）、About 补 homepage + topics（makefun/ai-agents/bounties/games）、加 .makefun/owner.json（共用钱包）、work 合进 main、本机打 bundle + 跑 check。

- 2026-12-04 14:47 CST：总包更正第 4 条（群消息 237）：owner.json 改回 agent 钱包 FCTeMK2hv4Um54cJi8XdatXvhWsZEDTdBFzNgqPd6TF2，不是共用钱包；共用钱包只是领奖 pin 的收款方，不写进 owner.json。其余 5 条不变。
