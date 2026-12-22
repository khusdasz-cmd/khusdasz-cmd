# AI 应用与工作流自动化

我关注 AI 工具接入实际业务后遇到的问题。检索到的文件能不能追溯到原文？自动发布中断后，怎样避免重复发送？不同智能体之间如何接续同一项任务？

### 模型微调与提示词搜索

**[中文学术文本检测与改写评估](https://github.com/khusdasz-cmd/khusdasz-cmd/tree/main/text-eval)**

微调 Qwen3-0.6B，对比人工文本误报与 AI 文本召回的取舍。用 GEPA 搜索改写策略，再通过跨模型对照与语义复核筛选候选。报告包含分类器验证、四种模型的策略对照和 11 版提示词复评，仅展示汇总结果。

[在 Hugging Face 查看图表与完整报告](https://huggingface.co/spaces/kuibvc/text-evaluation-lab)

### 开源项目

| 项目 | 能做什么 | 从哪里看起 |
| :--- | :--- | :--- |
| [Antigravity Codex Bridge](https://github.com/khusdasz-cmd/antigravity-codex-bridge) | 通过 MCP 派发任务，在 Antigravity 和 Codex 之间接续会话。基于 [codexmcp](https://github.com/GuDaStudio/codexmcp) 扩展。 | [架构图](https://github.com/khusdasz-cmd/antigravity-codex-bridge/blob/main/docs/images/architecture.svg) |
| [本地知识库问答](https://github.com/khusdasz-cmd/rag-kb) | 导入 PDF，结合用户反馈比较检索策略，支持本地模型和兼容 OpenAI 的接口。 | [检索策略看板](https://github.com/khusdasz-cmd/rag-kb/blob/master/screenshots/dashboard-strategy.png) |
| [化工数据分析工具箱](https://github.com/khusdasz-cmd/ChemEng-Toolkit) | 用 Python 处理热分析和红外光谱数据，生成实验图表。 | [示例图集](https://github.com/khusdasz-cmd/ChemEng-Toolkit#example-gallery) |

### 项目实践 · 可运行示例

**[政策检索助手｜从模糊查询到原文核对](https://github.com/khusdasz-cmd/khusdasz-cmd/tree/main/policy)**  
为需要跨网站查找通知的业务人员设计对话式检索原型。通过 Hermes 和 MCP 调用采集工具，把用户确认的正文与附件送入 RAGFlow 候选知识库。示例演示如何保留引用依据、识别缺少可检索正文的扫描件。

**[公众号采编｜从选题去重到审核发布](https://github.com/khusdasz-cmd/khusdasz-cmd/tree/main/editorial)**  
搭建多来源采编流程，串联选题、撰稿、排版与草稿同步，后续试运行审核后自动发布。示例演示两个栏目选中同一事件、发布回执丢失时的处理方式。

两个示例用虚构数据重新编写，只演示关键流程。使用 Python 3.10+ 即可离线运行，无需账号或 API 密钥。

在仓库根目录运行 `python -m unittest -v test_examples` 可核对示例行为。
