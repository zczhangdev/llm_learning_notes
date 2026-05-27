# 大模型（LLM）发展史与关键技术演进研究
核验日期：2026-03-19（America/Los_Angeles）

## 第一部分：研究说明

- **纳入标准**
  - 只纳入“代表性迭代”：开启新范式、改变竞争焦点、持续影响产品形态、技术上构成里程碑、被同行普遍对标/回应、或能代表某一阶段能力边界变化。
  - 降权“营销命名大于技术变化”的版本；若只是常规刷新、局部 benchmark 提升、或无清晰技术/产品拐点，不作为主节点。

- **时间范围**
  - 主体覆盖 2017 年 Transformer 之后，到 2025 年末已公开、可验证的关键节点。
  - 重点覆盖四段历史：`预训练规模化 -> 指令微调/对齐 -> ChatGPT 产品化 -> 推理/多模态/Agent/长上下文/高性价比/开源竞赛`

- **资料来源优先级**
  - 1. 官方发布页、官方博客、技术报告、system card、官方文档
  - 2. 论文 / arXiv / 机构研究主页
  - 3. 官方 API / 开发者文档 / GitHub 仓库
  - 4. 高质量第三方技术解析与研究机构
  - 5. 关键人物的公开主页、Scholar、GitHub、博客、机构页

- **重要性判断方法**
  - 看它是否改变了行业的“主优化目标”。
  - 看它是否改变了“产品接口形态”。
  - 看它是否改变了“成本-能力曲线”。
  - 看它是否触发了同行的集体跟进。
  - 看今天回看时，它是“分水岭”还是“过渡版本”。

- **不确定性处理原则**
  - 对 OpenAI、Anthropic、Google、Meta 等信息较透明厂商，优先采用官方页面和技术报告。
  - 对 DeepSeek、Seed、MiniMax、智谱等披露不均衡厂商，优先用“官方首次公开发布时间 + 官方仓库/文档/技术报告”；若细节不足，明确写“信息透明度不足”。
  - 对 2025 H2 之后部分国内节点，少数时间点来自官方 release notes / GitHub 首次公开时间，可能与媒体报道的“内部完成时间”不同。

---

## 第二部分：高质量时间轴总表（按季度对齐）

说明：为保证可读性，**仅列有代表性节点的季度**；空白季度省略。表中每格只保留该季度该厂商最值得记录的一个关键节点。

| 季度 | OpenAI | Claude | Google | DeepSeek | Seed | Meta | MiniMax / Zhipu | 其他 |
|---|---|---|---|---|---|---|---|---|
| 2017 Q2 | - | - | **Transformer**<br>2017-06<br>改动：提出自注意力主架构<br>资料：[论文](https://arxiv.org/abs/1706.03762)<br>影响：奠定 LLM 全行业底座 | - | - | - | - | - |
| 2018 Q4 | - | - | **BERT**<br>2018-10<br>改动：双向预训练 encoder 范式<br>资料：[论文](https://aclanthology.org/N19-1423/)<br>影响：把“预训练+微调”推成 NLP 标配 | - | - | - | - | - |
| 2019 Q4 | - | - | **T5**<br>2019-10<br>改动：统一为 text-to-text 接口<br>资料：[论文](https://jmlr.org/papers/v21/20-074.html)<br>影响：为后来的 instruction tuning 提供接口观 | - | - | - | - | - |
| 2020 Q1 | - | - | - | - | - | - | - | **Scaling Laws**<br>2020-01<br>改动：参数/数据/算力的幂律关系<br>资料：[论文](https://arxiv.org/abs/2001.08361)<br>影响：把“规模化”从经验变成路线图 |
| 2020 Q2 | **GPT-3**<br>2020-05<br>改动：175B、few-shot/in-context learning<br>资料：[论文](https://arxiv.org/abs/2005.14165)<br>影响：把 prompt 变成接口 | - | - | - | - | - | - | - |
| 2022 Q1 | **InstructGPT**<br>2022-01/03<br>改动：SFT+RLHF，较小模型也可更“可用”<br>资料：[论文](https://arxiv.org/abs/2203.02155)<br>影响：把“对齐”变成主赛道 | - | - | - | - | - | - | - |
| 2022 Q2 | - | - | **PaLM**<br>2022-04<br>改动：超大规模 dense 路线 + Pathways 叙事<br>资料：[论文](https://arxiv.org/abs/2204.02311)<br>影响：Google 重回大模型主舞台 | - | - | - | - | - |
| 2022 Q4 | **ChatGPT**<br>2022-11<br>改动：对话式产品化<br>资料：[官方](https://openai.com/blog/chatgpt)<br>影响：引爆独立 LLM 赛道 | **Constitutional AI**<br>2022-12<br>改动：RLAIF/自我批评式对齐<br>资料：[官方/论文](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)<br>影响：给 RLHF 提供替代路线 | - | - | - | - | - | **FLAN** 同期成熟<br>资料：[论文](https://jmlr.org/papers/v25/23-0870.html)<br>影响：instruction tuning 普及 |
| 2023 Q1 | **GPT-4**<br>2023-03<br>改动：能力、可靠性、多模态输入、安全系统化<br>资料：[官方](https://openai.com/research/gpt-4)<br>影响：定义第一代“真正通用”闭源前沿模型 | **Claude**<br>2023-03<br>改动：对齐优先的对话助手公开化<br>资料：[官方](https://www.anthropic.com/news/introducing-claude)<br>影响：安全/企业路线成型 | - | - | - | **LLaMA**<br>2023-02<br>改动：高质量开源权重起点<br>资料：[论文](https://arxiv.org/abs/2302.13971)<br>影响：开源生态爆发 | **ChatGLM-6B**<br>2023-03<br>改动：中文低门槛开源对话模型<br>资料：[GitHub](https://github.com/THUDM/ChatGLM-6B)<br>影响：中国本土开源生态起量 | **Alpaca**<br>2023-03<br>资料：[Stanford](https://crfm.stanford.edu/2023/03/13/alpaca.html)<br>影响：低成本指令微调浪潮 |
| 2023 Q2 | - | - | **PaLM 2 / Bard 升级**<br>2023-05<br>改动：更强多语与更轻部署<br>资料：[官方](https://blog.google/technology/ai/google-palm-2-ai-large-language-model/)<br>影响：Google 从研究转向产品追赶 | - | - | - | - | - |
| 2023 Q3 | - | **Claude 2**<br>2023-07<br>改动：100K context，企业长文档能力突出<br>资料：[官方](https://www.anthropic.com/news/claude-2)<br>影响：长上下文成为新战场 | - | - | - | **Llama 2**<br>2023-07<br>改动：开放商业使用许可 + chat 版本<br>资料：[论文](https://arxiv.org/abs/2307.09288)<br>影响：开源进入“可商用”阶段 | - | - |
| 2023 Q4 | - | - | **Gemini 1.0**<br>2023-12<br>改动：Google 统一“原生多模态”品牌<br>资料：[官方](https://blog.google/technology/ai/google-gemini-ai/)<br>影响：多模态从附加能力变成主叙事 | **DeepSeek-Coder**<br>2023-11<br>改动：代码专项开源模型<br>资料：[GitHub](https://github.com/deepseek-ai/deepseek-coder)<br>影响：垂直专业模型开始发力 | - | - | - | **Mixtral 8x7B**<br>2023-12<br>资料：[官方](https://mistral.ai/news/mixtral-of-experts)<br>影响：MoE 开始广泛产品化 |
| 2024 Q1 | **Sora（预览）**<br>2024-02<br>改动：世界模拟式视频生成叙事<br>资料：[官方](https://openai.com/index/video-generation-models-as-world-simulators/)<br>影响：多模态竞争从“看图”走向“生成世界” | **Claude 3**<br>2024-03<br>改动：Opus/Sonnet/Haiku 三层产品线 + 视觉理解<br>资料：[官方](https://www.anthropic.com/news/the-claude-3-model-family)<br>影响：Anthropic 重返前沿性能第一梯队 | **Gemini 1.5 Pro**<br>2024-02<br>改动：1M context（后扩到 2M）<br>资料：[官方](https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/)<br>影响：长上下文进入百万 token 时代 | - | - | - | **GLM-4**<br>2024-01<br>改动：向 GPT-4 级通用助手靠拢<br>资料：[文档](https://docs.bigmodel.cn/cn/guide/models/text/glm-4)<br>影响：中国闭源商业模型升级 | - |
| 2024 Q2 | **GPT-4o**<br>2024-05<br>改动：omni，统一文本/图像/音频，低延迟低成本<br>资料：[官方](https://openai.com/index/hello-gpt-4o/)<br>影响：多模态从“能做”变成“可实时交互” | **Claude 3.5 Sonnet**<br>2024-06<br>改动：中档模型超越旧旗舰，代码/文档能力强<br>资料：[官方](https://www.anthropic.com/news/claude-3-5-sonnet)<br>影响：性价比和 coding 成为新主战场 | **Gemini 1.5 Flash**<br>2024-05<br>改动：更便宜、更快的长上下文模型<br>资料：[官方](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-gemma-developer-updates-may-2024/)<br>影响：Google 把长上下文下沉到更广产品层 | **DeepSeek-V2**<br>2024-05<br>改动：MoE + MLA，高性价比训练/推理<br>资料：[论文](https://arxiv.org/abs/2405.04434)<br>影响：成本曲线被重写 | - | **Llama 3**<br>2024-04<br>改动：开源质量大幅跃升<br>资料：[技术报告](https://arxiv.org/abs/2407.21783)<br>影响：开源再次逼近闭源 | - | - |
| 2024 Q3 | **o1**<br>2024-09<br>改动：reasoning training + test-time compute<br>资料：[官方](https://openai.com/index/learning-to-reason-with-llms/)<br>影响：行业主优化目标从“直接答”转向“先想再答” | - | - | **DeepSeek-V2.5**<br>2024-09<br>改动：统一通用/代码能力<br>资料：[更新](https://api-docs.deepseek.com/updates/)<br>影响：高性价比模型走向通用化 | - | **Llama 3.1**<br>2024-07<br>改动：405B、128K、开放前沿级权重<br>资料：[官方](https://about.fb.com/br/news/2024/07/apresentando-o-llama-3-1-nossos-modelos-mais-capazes-ate-o-momento/)<br>影响：开源首次真正逼近顶级闭源 | - | **Qwen2.5** 同季成熟<br>影响：中国产业链开源竞争升温 |
| 2024 Q4 | - | **Claude 3.5 Sonnet（新）+ Computer Use**<br>2024-10<br>改动：工具使用/桌面操作能力增强<br>资料：[官方](https://www.anthropic.com/news/3-5-models-and-computer-use)<br>影响：Agent 从函数调用走向环境操作 | **Gemini 2.0**<br>2024-12<br>改动：agentic 叙事强化，原生工具/多模态实时交互<br>资料：[官方页](https://deepmind.google/technologies/gemini/)<br>影响：Google 明确押注“代理时代” | **DeepSeek-V3**<br>2024-12<br>改动：大规模 MoE、FP8 训练、低成本高性能<br>资料：[GitHub](https://github.com/deepseek-ai/DeepSeek-V3)<br>影响：训练成本优势成为行业震源 | - | **Llama 3.2**<br>2024-09<br>改动：小模型+视觉<br>资料：[官方](https://about.fb.com/news/2024/09/llama-3-2-revolutions-open-small-and-multimodal-ai/)<br>影响：Meta 把开源扩展到端侧/视觉 | **AutoGLM**<br>2024-10<br>改动：Agent 化产品前置<br>资料：[官方](https://docs.bigmodel.cn/cn/guide/agents/introduction)<br>影响：智谱将 Agent 作为差异化方向 | - |
| 2025 Q1 | - | **Claude 3.7 Sonnet**<br>2025-02<br>改动：hybrid reasoning，可控思考时长；同季另有 Claude Code<br>资料：[官方](https://www.anthropic.com/news/claude-3-7-sonnet)<br>影响：把“推理预算”做成产品控制项 | **Gemini 2.0 系列扩展**<br>2025-02<br>改动：Flash/Pro/实时多模态更完整<br>资料：[官方页](https://deepmind.google/technologies/gemini/)<br>影响：Google 从模型转向平台化交付 | **DeepSeek-R1**<br>2025-01<br>改动：推理 RL + 开源蒸馏链<br>资料：[GitHub](https://github.com/deepseek-ai/DeepSeek-R1)<br>影响：开源推理模型进入主舞台 | - | - | **MiniMax-01 / Text-01 / VL-01**<br>2025-01<br>改动：超长上下文与产品化 API<br>资料：[官方](https://platform.minimaxi.com/docs/release-notes/models)<br>影响：长上下文与多模态结合加速 | **QwQ-32B** 同季开源推理升温 |
| 2025 Q2 | **GPT-4.1**<br>2025-04<br>改动：1M context、代码能力和 API 友好性增强<br>资料：[官方](https://openai.com/index/gpt-4-1/)<br>影响：OpenAI 把重点压到开发者与生产落地 | **Claude 4**<br>2025-05<br>改动：更强代理式编码与工具使用<br>资料：[官方](https://www.anthropic.com/news/claude-opus-4-and-sonnet-4)<br>影响：Anthropic 强化“企业编码代理”定位 | - | - | **Seed-Thinking-v1.5**<br>2025-04<br>改动：200B MoE/20B 激活，推理强化且成本压低；同季另有 Seed1.5-VL<br>资料：[官方](https://seed.bytedance.com/zh/blog/%E5%AD%97%E8%8A%82%E8%B7%B3%E5%8A%A8%E6%9C%80%E6%96%B0%E6%80%9D%E8%80%83%E6%A8%A1%E5%9E%8B-seed-thinking-v1-5%E6%8A%80%E6%9C%AF%E7%BB%86%E8%8A%82%E5%85%AC%E5%BC%80)<br>影响：字节正式进入高端推理竞争 | **Llama 4**<br>2025-04<br>改动：MoE、多模态、Meta AI 一体化<br>资料：[官方](https://about.fb.com/news/2025/04/introducing-llama-4/)<br>影响：Meta 继续押注开放权重+产品入口 | **MiniMax-M1**<br>2025-06<br>改动：超长思维链、百万级输入；同季智谱继续推进 AutoGLM 路线<br>资料：[GitHub](https://github.com/MiniMax-AI/MiniMax-M1)<br>影响：推理与上下文结合成新差异点 | - |
| 2025 Q3 | - | - | - | **DeepSeek-V3.1**<br>2025-08<br>改动：思考/非思考混合模式进一步产品化<br>资料：[更新](https://api-docs.deepseek.com/updates/)<br>影响：推理模型开始“模式可切换” | - | - | **GLM-4.5**<br>2025-07<br>改动：智谱把 reasoning/coding/agent 继续整合到 GLM 系列<br>资料：[GitHub](https://github.com/zai-org/GLM-4.5)<br>影响：中国闭源/开源混合路线继续收敛 | - |
| 2025 Q4 | - | - | - | **DeepSeek-V3.2**<br>2025-12<br>改动：thinking in tool-use + Sparse Attention<br>资料：[官方](https://api-docs.deepseek.com/news/news251201)<br>影响：推理与工具调用开始深度耦合 | - | - | - | - |

---

## 第三部分：按厂商展开解读

### 3.1 OpenAI

**总体路线**
- `规模化预训练 -> RLHF 对齐 -> Chat 产品化 -> 原生多模态 -> 推理模型 -> 开发者平台化`
- OpenAI 最关键的历史作用不是“先发了很多版本”，而是**连续三次改写了行业优化目标**：
  - GPT-3：把“规模化 + prompting”推上主舞台
  - ChatGPT / GPT-4：把“可用性 + 通用助手”做成产品事实
  - o1：把“test-time compute / reasoning training”做成主战场

**代表版本**

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| GPT-3（2020-05） | 175B，few-shot/in-context learning | [论文](https://arxiv.org/abs/2005.14165) | Tom Brown, Alec Radford, Ilya Sutskever | 里程碑；第一次让“提示词工程”有现实意义 |
| InstructGPT（2022-01/03） | SFT+RLHF，小模型可优于更大原始模型 | [论文](https://arxiv.org/abs/2203.02155) | Long Ouyang, John Schulman | 真正改变后续行业路线的关键节点 |
| ChatGPT（2022-11） | 把 LLM 从 API/研究品变成大众产品 | [官方](https://openai.com/blog/chatgpt) | 产品上是 OpenAI 全栈团队；技术上承接 InstructGPT | 历史性分水岭；改变行业融资、算力、人才流向 |
| GPT-4（2023-03） | 更强泛化、视觉输入、安全 system card、工具集成能力增强 | [官方](https://openai.com/research/gpt-4) | OpenAI 多团队；公开细节相对克制 | 定义第一代“前沿闭源通用模型” |
| GPT-4o（2024-05） | 原生 omni，多模态实时交互，成本/延迟显著改善 | [官方](https://openai.com/index/hello-gpt-4o/) | Mira Murati, Mark Chen 等产品/研究线协同 | 把多模态从演示能力推向产品接口 |
| o1（2024-09） | 推理训练、思维预算、先想后答 | [官方](https://openai.com/index/learning-to-reason-with-llms/) | Noam Brown, OpenAI reasoning 团队 | 与 GPT-3/ChatGPT 并列的第三次范式转折 |
| GPT-4.1（2025-04） | 1M context、代码能力、开发者接口导向 | [官方](https://openai.com/index/gpt-4-1/) | Mark Chen 等 | 更像平台深化，不是新范式，但很重要 |

**相对同行的差异**
- OpenAI 最强的是**把研究拐点迅速变成大规模产品事实**。
- 弱点是技术透明度逐步下降，外界更难直接复盘其训练细节。
- 今天回看，OpenAI 最有历史意义的节点不是 GPT-4，而是 **InstructGPT、ChatGPT、o1**。前者定义“可用性”，后者定义“推理”。

---

### 3.2 Anthropic / Claude

**总体路线**
- `安全与对齐优先 -> 长上下文 -> 企业助手 -> coding/agent -> hybrid reasoning`
- Anthropic 的价值不在“追 OpenAI 的每一版”，而在于它持续把**对齐方法、长上下文、企业场景可靠性**做成差异化主线。

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| Constitutional AI（2022-12） | 用 AI feedback 替代大量人工偏好数据 | [官方/论文](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback) | Dario Amodei, Amanda Askell | 不是产品爆点，但对齐方法上极重要 |
| Claude（2023-03） | 对齐优先的通用对话模型 | [官方](https://www.anthropic.com/news/introducing-claude) | Anthropic founding team | 证明“安全公司”也能做强产品 |
| Claude 2（2023-07） | 100K context | [官方](https://www.anthropic.com/news/claude-2) | Anthropic research/product | 把长上下文拉到行业焦点 |
| Claude 3（2024-03） | 视觉、多档位产品线、性能回到顶级 | [官方](https://www.anthropic.com/news/the-claude-3-model-family) | Anthropic 全栈团队 | 真正意义上的“第二次起势” |
| Claude 3.5 Sonnet（2024-06） | 中档模型超旧旗舰，代码和文档任务极强 | [官方](https://www.anthropic.com/news/claude-3-5-sonnet) | Anthropic 模型与产品团队 | 影响极大；推动“中档高性价比模型”成为主流 |
| Claude 3.7 Sonnet（2025-02） | hybrid reasoning；同季推出 Claude Code | [官方](https://www.anthropic.com/news/claude-3-7-sonnet) | Anthropic reasoning/coding 团队 | 表明 Anthropic 把“推理+代理编码”视为核心产品 |
| Claude 4（2025-05） | 更长时代理任务和编码能力 | [官方](https://www.anthropic.com/news/claude-opus-4-and-sonnet-4) | Anthropic | 当前阶段的重要延展，但历史地位仍次于 3.5 Sonnet |

**相对同行的差异**
- Anthropic 并非总是最先，但经常最早把某一能力做成**可靠企业产品**。
- `Claude 2 -> Gemini 1.5 -> GPT-4.1` 这条线里，Anthropic 是最早把“长上下文”做成实际感知差异的一家。
- 今天回看，历史意义最大的节点是 **Constitutional AI** 和 **Claude 3.5 Sonnet**。

---

### 3.3 Google

**总体路线**
- `提出基础架构 -> 主导预训练范式 -> 规模化 dense -> 原生多模态 -> 长上下文 -> agentic platform`
- Google/DeepMind 的特点是：**很多基础方法先来自它，但产品节奏不总是最强**。

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| Transformer（2017-06） | 统一注意力架构 | [论文](https://arxiv.org/abs/1706.03762) | Ashish Vaswani, Noam Shazeer 等 | 全行业底座 |
| BERT（2018-10） | 双向预训练 | [论文](https://aclanthology.org/N19-1423/) | Jacob Devlin 等 | 预训练 NLP 时代核心节点 |
| T5（2019-10） | text-to-text 统一任务接口 | [论文](https://jmlr.org/papers/v21/20-074.html) | Colin Raffel 等 | 指令化接口思想的重要前身 |
| PaLM（2022-04） | 大规模 dense 模型与 Pathways 叙事 | [论文](https://arxiv.org/abs/2204.02311) | Aakanksha Chowdhery, Jeff Dean, Quoc Le | 研究强，产品转化偏慢 |
| PaLM 2（2023-05） | 多语/轻量化/产品导向 | [官方](https://blog.google/technology/ai/google-palm-2-ai-large-language-model/) | Google Brain/DeepMind | 跟进意义大于范式意义 |
| Gemini 1.0（2023-12） | 原生多模态整合 | [官方](https://blog.google/technology/ai/google-gemini-ai/) | Demis Hassabis, Koray Kavukcuoglu 等 | 重新定义 Google 大模型品牌 |
| Gemini 1.5 Pro（2024-02） | 1M context | [官方](https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/) | Google DeepMind | 历史地位很高；长上下文真正进入新阶段 |
| Gemini 2.0（2024-12） | 更强工具、实时多模态、agentic 叙事 | [官方页](https://deepmind.google/technologies/gemini/) | DeepMind 团队 | 把 Google 的重点从“模型”转向“代理平台” |

**相对同行的差异**
- Google 对行业的最大贡献仍是**基础范式和训练方法**，不是单一某个商业版本。
- 从历史贡献看，Google 的最高地位节点是 **Transformer**；从现代 LLM 竞争看，则是 **Gemini 1.5 Pro**。

---

### 3.4 Meta

**总体路线**
- `开放权重 -> 商用许可 -> 开源逼近闭源 -> 开源系统化 -> 产品入口（Meta AI）`
- Meta 的核心作用是：**把开源模型从研究圈玩具推到产业底座**。

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| LLaMA（2023-02） | 高质量开源权重起点 | [论文](https://arxiv.org/abs/2302.13971) | Hugo Touvron, Meta GenAI | 开源时代的起爆点 |
| Llama 2（2023-07） | 商业许可 + chat 版本 | [论文](https://arxiv.org/abs/2307.09288) | Meta GenAI | 让开源真正进入企业采用 |
| Llama 3（2024-04） | 质量明显跃升 | [技术报告](https://arxiv.org/abs/2407.21783) | Meta GenAI | 开源质量追赶加速 |
| Llama 3.1（2024-07） | 405B、128K、开放前沿级权重 | [官方](https://about.fb.com/br/news/2024/07/apresentando-o-llama-3-1-nossos-modelos-mais-capazes-ate-o-momento/) | Zuckerberg + Meta GenAI | 开源第一次真正拥有“前沿教师模型”地位 |
| Llama 4（2025-04） | MoE、多模态、Meta AI 一体化 | [官方](https://about.fb.com/news/2025/04/introducing-llama-4/) | Meta GenAI | 是路线延续，不是第一次分水岭 |

**相对同行的差异**
- Meta 的真正护城河不是 API，而是**开放权重+生态分发+硬件伙伴协同**。
- 最有历史意义的节点是 **LLaMA** 和 **Llama 3.1 405B**。

---

### 3.5 DeepSeek

**总体路线**
- `代码专项 -> MoE/MLA 高性价比 -> 通用化 -> 开源推理 -> 工具内生化`
- DeepSeek 的历史地位来自两点：**把成本打下来**，以及**把 reasoning 开源化**。

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| DeepSeek-Coder（2023-11） | 代码专项模型 | [GitHub](https://github.com/deepseek-ai/deepseek-coder) | DeepSeek 团队 | 起点，不是分水岭 |
| DeepSeek-V2（2024-05） | MoE + MLA，高性价比 | [论文](https://arxiv.org/abs/2405.04434) | DeepSeek 团队 | 关键拐点；“低成本高性能”真正成型 |
| DeepSeek-V2.5（2024-09） | 通用与代码路线合并 | [更新](https://api-docs.deepseek.com/updates/) | DeepSeek 团队 | 重要过渡版 |
| DeepSeek-V3（2024-12） | 超大 MoE、FP8、低训练成本叙事 | [GitHub](https://github.com/deepseek-ai/DeepSeek-V3) | DeepSeek 团队 | 产业冲击极大；重写“算力堆法”讨论 |
| DeepSeek-R1（2025-01） | 推理强化学习、蒸馏链公开 | [GitHub](https://github.com/deepseek-ai/DeepSeek-R1) | DeepSeek 团队 | 与 o1 共同定义 reasoning 时代 |
| DeepSeek-V3.2（2025-12） | thinking 与 tool-use 耦合 | [官方](https://api-docs.deepseek.com/news/news251201) | DeepSeek 团队 | 说明下一步是“会想也会调用工具” |

**相对同行的差异**
- DeepSeek 的领先点不是最强产品体验，而是**极具破坏性的成本-能力比**。
- 最有历史意义的节点是 **DeepSeek-V2 / V3** 和 **R1**。

---

### 3.6 字节跳动 Seed

**总体路线**
- `内部大规模产品服务 -> 2025 年后增强公开透明 -> 多模态 + RL 推理 + MoE 成本控制`
- Seed 的问题不是能力弱，而是**公开资料长期少于同级对手**；因此更难被外界完整理解。

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| Seed1.5-VL（2025） | 视觉理解、GUI/视频等多模态能力增强 | [GitHub](https://github.com/ByteDance-Seed/Seed1.5-VL) | Seed 团队 | 说明字节把多模态与 agent 结合看得很重 |
| Seed-Thinking-v1.5（2025-04） | 200B MoE/20B 激活，推理性能/成本兼顾 | [官方](https://seed.bytedance.com/zh/blog/%E5%AD%97%E8%8A%82%E8%B7%B3%E5%8A%A8%E6%9C%80%E6%96%B0%E6%80%9D%E8%80%83%E6%A8%A1%E5%9E%8B-seed-thinking-v1-5%E6%8A%80%E6%9C%AF%E7%BB%86%E8%8A%82%E5%85%AC%E5%BC%80) | Seed 团队 | 这是字节公开技术路线真正“上桌”的节点 |

**相对同行的差异**
- 字节的潜在优势是**分发入口、产品数据闭环、多模态实际使用场景**。
- 但从公开研究影响力看，Seed 到 2025 年才真正开始系统进入行业主叙事。
- 历史意义最大的公开节点目前是 **Seed-Thinking-v1.5**；但需继续观察其后续持续性。

---

### 3.7 MiniMax

**总体路线**
- `消费产品驱动 -> 多模态与长上下文 -> API/开源并进 -> reasoning + 超长思维链`
- MiniMax 的路线更偏**产品和系统工程导向**，而不是单纯追求单点 benchmark 第一。

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| MiniMax-Text-01 / VL-01（2025-01） | 新一代文本/视觉 API | [官方](https://platform.minimaxi.com/docs/release-notes/models) | MiniMax 团队 | 平台化升级 |
| MiniMax-01（2025-01） | 超长上下文能力成为卖点 | [官方](https://platform.minimaxi.com/docs/release-notes/models) | MiniMax 团队 | 是其主路线成型的标志 |
| MiniMax-M1（2025-06） | 80K 思维链、1M 输入 | [GitHub](https://github.com/MiniMax-AI/MiniMax-M1) | MiniMax 团队 | 把“长推理+长上下文”合并为差异化方向 |

**相对同行的差异**
- MiniMax 更像“系统产品公司做模型”，而不是“先研究后产品”。
- 最重要的历史意义在于：它代表了一类中国公司对 LLM 的不同押注，即**上下文、生成式多媒体、部署成本、消费场景**一体推进。

---

### 3.8 Zhipu / 智谱

**总体路线**
- `GLM 学术路线 -> ChatGLM 开源普及 -> GLM-4 商业化 -> AutoGLM Agent 化 -> 新一代理由/代码路线`
- 智谱的历史地位主要来自：**中国最早持续把学术大模型、开源落地和商业 API 连起来的一批公司之一**。

| 节点 | 主要变化 | 关键资料 | 关键人物 | 回看判断 |
|---|---|---|---|---|
| GLM-130B（2022） | 中英双语大模型学术基座 | [论文](https://arxiv.org/abs/2210.02414) | Jie Tang 团队 | 学术意义高 |
| ChatGLM-6B（2023-03） | 单卡可部署的中文对话模型 | [GitHub](https://github.com/THUDM/ChatGLM-6B) | THUDM / 智谱生态 | 中国开源生态里程碑 |
| GLM-4（2024-01） | 更强通用能力与商业 API | [文档](https://docs.bigmodel.cn/cn/guide/models/text/glm-4) | 智谱团队 | 商业化升级节点 |
| AutoGLM（2024） | 将 Agent 作为产品差异化方向 | [官方](https://docs.bigmodel.cn/cn/guide/agents/introduction) | 智谱团队 | 说明其路线重点不只在基础模型 |
| GLM-4.5（2025-07） | 更重 reasoning/coding/agent 整合 | [GitHub](https://github.com/zai-org/GLM-4.5) | 智谱/Z.ai 团队 | 是当前路线延续，但公开细节仍有限 |

**相对同行的差异**
- 智谱是中国少数长期坚持**模型+Agent+开发平台**三线并行的玩家。
- 真正最有历史意义的节点不是 GLM-4，而是 **ChatGLM-6B**，因为它改变了国内开发者与研究者的可进入门槛。

---

## 第四部分：技术主线提炼

| 技术主线 | 何时变重要 | 谁推上主舞台 | 代表模型/事件 | 今天仍重要吗 | 学习者应学到什么深度 |
|---|---|---|---|---|---|
| 1. 预训练规模化 | 2020 前后 | OpenAI、Google | GPT-3、PaLM、Llama 3.1、DeepSeek-V3 | 仍重要，但不再充分 | 读懂 scaling laws、数据配比、tokenizer、compute/data/params 权衡 |
| 2. 指令微调与对齐 | 2021-2022 | Google FLAN、OpenAI | FLAN、InstructGPT | 极重要 | 理解 SFT 数据构造、instruction schema、偏好数据来源 |
| 3. RLHF / RLAIF / Constitutional AI | 2022-2023 | OpenAI、Anthropic | InstructGPT、Constitutional AI、Claude | 极重要，且已进化到 reasoning RL | 学到 PPO/DPO/偏好优化、AI feedback、reward hacking 风险 |
| 4. In-context learning 与 promptability | 2020 | GPT-3 | GPT-3、GPT-4、Claude、Llama 系列 | 基础能力，已从“护城河”变“标配” | 理解 few-shot、CoT、system prompt、上下文编排 |
| 5. 长上下文 | 2023-2024 | Anthropic、Google | Claude 2、Gemini 1.5、GPT-4.1、MiniMax-01 | 很重要，但常被高估 | 不只看 token 数；要学位置编码、检索、cache、lost-in-the-middle |
| 6. 多模态 | 2023-2024 | Google、OpenAI、Anthropic | Gemini 1.0、GPT-4o、Claude 3、Seed1.5-VL | 会越来越重要 | 理解 vision-language 对齐、音频/视频接口、实时交互 |
| 7. 工具调用与 Agent 化 | 2023 起 | OpenAI、Anthropic、智谱 | function calling、Computer Use、Claude Code、AutoGLM | 非常重要 | 学到 tool schema、规划/执行闭环、状态管理、失败恢复 |
| 8. 推理能力强化 | 2024 起 | OpenAI、DeepSeek、Anthropic、Seed | o1、R1、Claude 3.7、Seed-Thinking | 当前最核心主战场 | 学到 test-time compute、verifier、过程监督、reasoning RL |
| 9. MoE 与高性价比路线 | 2023-2024 | Mistral、DeepSeek、Meta、Seed | Mixtral、DeepSeek-V2/V3、Llama 4 | 极重要 | 学到专家路由、激活参数、吞吐/延迟、训练成本结构 |
| 10. 开源生态与闭源产品化分化 | 2023 起 | Meta | LLaMA、Llama 2/3.1、DeepSeek-R1 | 结构性重要 | 学到权重开放、license、生态、蒸馏、部署与商业边界 |
| 11. 小模型高性能化 / 蒸馏 / 部署优化 | 2023 起 | Meta、Microsoft、DeepSeek、Google | Alpaca、Phi、Gemma、R1 distills、Llama 3.2 | 很重要 | 学到蒸馏、量化、KV cache、端侧部署 |
| 12. 数据、评测、安全与对齐方法演进 | 一直重要，2022 后加速 | OpenAI、Anthropic、Stanford CRFM 等 | InstructGPT、Constitutional AI、HELM | 越来越重要 | 学到数据治理、benchmark 污染、system card、安全评测 |
| 13. 其他关键点：系统工程 | 2024 后更关键 | DeepSeek、Google、OpenAI、Anthropic | FP8、context caching、sparse attention、tool-use thinking | 极重要但常被低估 | 学到训练/推理栈、并行策略、显存/带宽瓶颈 |

**一句话判断**
- 2020-2023 的主变量是：`规模化 + 对齐 + 产品化`
- 2024-2025 的主变量是：`推理 + 多模态 + Agent + 成本`
- 2026 之后最可能的主变量是：`高质量数据/验证器 + 系统工程 + 可靠执行`

---

## 第五部分：行业演进的关键转折点

1. **Transformer（2017）**
   - 它不是一个“大模型版本”，而是整个时代的架构起点。
   - 之后所有 LLM 竞争，本质都建立在这套可扩展序列建模框架之上。

2. **Scaling Laws（2020）**
   - 把“大力出奇迹”从模糊经验变成半定量方法论。
   - 改变了行业共识：更大模型不是盲堆，而是有规律可循的工程投资。

3. **GPT-3（2020）**
   - 首次让 in-context learning 显示出通用接口价值。
   - 改变共识：很多任务不必重新训练，prompt 可能就是接口。

4. **InstructGPT（2022）**
   - 证明“更可用”比“更大”更值钱。
   - 改变共识：后训练与人类偏好对齐，足以重排模型价值排序。

5. **ChatGPT（2022）**
   - 把 LLM 从研究现象变成全球级产品。
   - 改变共识：UI、交互、迭代反馈、分发渠道同样是能力的一部分。

6. **LLaMA + Alpaca 开源浪潮（2023）**
   - 让开源从旁观者变成产业变量。
   - 改变共识：闭源不再天然垄断模型创新速度。

7. **GPT-4（2023）**
   - 让“通用助手”第一次有现实质感。
   - 改变共识：评判模型不再只看文本补全，而看复杂任务泛化。

8. **Claude 2 / Gemini 1.5 把长上下文做成主战场（2023-2024）**
   - 让模型处理代码库、长文档、视频转录成为现实。
   - 改变共识：上下文长度本身成为产品差异项。

9. **GPT-4o（2024）**
   - 让“多模态”从离线能力变成实时交互。
   - 改变共识：未来模型接口不应只是文本框。

10. **DeepSeek-V2 / V3（2024）**
    - 让“能力接近前沿但成本低很多”变成行业震源。
    - 改变共识：高性能未必需要最高训练预算，系统工程与稀疏化可重写成本结构。

11. **o1（2024）**
    - 把“会不会想”变成比“会不会答”更关键的问题。
    - 改变共识：推理可能需要专门训练目标和推理时算力预算。

12. **DeepSeek-R1 与 Claude 3.7 / Claude Code（2025）**
    - 把 reasoning 和 coding agent 同时推上主战场。
    - 改变共识：下一阶段竞争不是单轮问答，而是长链条解决问题。

---

## 第六部分：自主识别的“超级关键事件 / 模型 / 论文 / 产品节点”

| 名称 | 时间 | 类型 | 为什么重要 | 改变了什么 | 因果链 | 今天视角判断 |
|---|---|---|---|---|---|---|
| Transformer | 2017-06 | 论文 | 提供统一可扩展架构 | LLM 全行业技术底座 | -> BERT/GPT/PaLM/Gemini/Llama | 历史性分水岭 |
| BERT | 2018-10 | 模型/论文 | 把预训练+微调变成 NLP 主范式 | 预训练成为主流 | -> T5/FLAN/下游迁移学习 | 长期持续生效 |
| T5 | 2019-10 | 模型/论文 | 统一 text-to-text 接口 | “任务皆文本”成为工程便利接口 | -> instruction tuning/多任务统一 | 长期持续生效 |
| Scaling Laws | 2020-01 | 训练方法 | 量化规模收益 | 大模型投资逻辑被方法化 | -> GPT-3/PaLM/超大训练预算 | 历史性分水岭 |
| GPT-3 | 2020-05 | 模型 | 展示 in-context learning 和 promptability | prompt 成为接口 | -> prompt engineering/CoT/RAG | 历史性分水岭 |
| InstructGPT | 2022-01/03 | 训练方法/模型 | 让“可用性”压过“参数量” | 后训练成为主战场 | -> ChatGPT/Claude/RLHF 工业化 | 历史性分水岭 |
| ChatGPT | 2022-11 | 产品事件 | 首次大规模消费级成功 | LLM 独立赛道爆发 | -> 全行业资金/算力/人才迁移 | 历史性分水岭 |
| Constitutional AI | 2022-12 | 对齐方法 | 给 RLHF 提供更可扩展替代思路 | AI feedback 合法化 | -> Claude 路线/RLAIF | 长期持续生效 |
| LLaMA | 2023-02 | 开源事件/模型 | 开源模型质量跃迁 | 开源成为主变量 | -> Alpaca/Vicuna/Llama 2/3 | 历史性分水岭 |
| Alpaca / 指令蒸馏浪潮 | 2023-03 | 开源事件 | 极低成本复制“聊天感” | 指令微调民主化 | -> 无数本地/行业模型 | 阶段性突破，但影响巨大 |
| GPT-4 | 2023-03 | 模型/产品事件 | 通用能力跨过可感知门槛 | 对“前沿模型”的定义升级 | -> Claude 3/Gemini 竞赛 | 历史性分水岭 |
| Claude 2 / Gemini 1.5 的长上下文线 | 2023-07 / 2024-02 | 产品/模型 | 把超长上下文做成用户体验差异 | 文档/代码库/会议转录进入主场景 | -> GPT-4.1/MiniMax-01 | 长期持续生效 |
| Mixtral / MoE 产品化 | 2023-12 | 模型/架构 | 让 MoE 重新回到主舞台 | 能力与成本的平衡被重估 | -> DeepSeek-V2/V3、Llama 4 | 长期持续生效 |
| GPT-4o | 2024-05 | 模型/产品 | 多模态实时交互成熟 | 文本框不再是唯一接口 | -> Gemini Live/语音代理 | 历史性分水岭 |
| DeepSeek-V2 / V3 | 2024-05 / 2024-12 | 模型/系统路线 | 高性价比重写行业成本预期 | “谁有最多算力”不再是唯一答案 | -> R1、全行业降价与稀疏化 | 历史性分水岭 |
| Llama 3.1 405B | 2024-07 | 开源事件/模型 | 开源首次拿到前沿教师级模型 | 蒸馏与私有部署能力提升 | -> 企业私有化与生态繁荣 | 历史性分水岭 |
| o1 | 2024-09 | 训练方法/模型 | reasoning training 成主战场 | 评估重点从直答转向推理质量 | -> R1/Claude 3.7/Seed-Thinking | 历史性分水岭 |
| DeepSeek-R1 | 2025-01 | 模型/开源事件 | 把 reasoning 开源化且可蒸馏 | 推理不再是纯闭源优势 | -> 开源 reasoning 生态爆发 | 历史性分水岭 |
| Claude Code / Computer Use | 2024-10 / 2025-02 | 产品事件 | 模型从“回答器”走向“执行器” | Agent 竞争从 demo 走向工作流 | -> coding agent/桌面代理 | 阶段性突破 |
| Seed-Thinking-v1.5 / MiniMax-M1 | 2025 | 模型 | 中国厂商把 reasoning 与效率、长上下文结合 | 第二梯队不再只是跟随，而是路线分化 | -> 推理成本与多场景部署竞争 | 阶段性突破 |

---

## 第七部分：核心关键人物及其重要贡献

说明：以下不是“名人录”，而是对 **技术源流、工程推动、产品定义** 真正有长期影响的人。链接优先使用稳定公开页；若未找到可靠个人主页，则给出 Scholar/机构页/官方替代入口。

### 7.1 详细人物表

| 人物 | 主要身份 / 机构 | 主要活跃阶段 | 最重要贡献 | 代表论文 / 模型 / 事件 | 为什么值得长期关注 | 公开渠道 |
|---|---|---|---|---|---|---|
| Ashish Vaswani | 原 Google Brain 研究员 | 2017 起 | Transformer 核心作者 | [Attention Is All You Need](https://arxiv.org/abs/1706.03762) | 是整个 LLM 架构史的源头人物之一 | [Scholar 搜索](https://scholar.google.com/scholar?q=Ashish+Vaswani) |
| Noam Shazeer | Google / Character / OpenAI 路线核心研究者 | 2017 起 | Transformer、MoE、路由/高效架构 | Transformer、MoE 系列 | 许多“下一代高效架构”都能追溯到他 | [Scholar 搜索](https://scholar.google.com/scholar?q=Noam+Shazeer) |
| Alec Radford | OpenAI 研究员 | 2018-2023 | GPT 系列早期关键推动者 | GPT/GPT-2/GPT-3 路线 | 预训练生成式路线的关键作者 | [Scholar 搜索](https://scholar.google.com/scholar?q=Alec+Radford) |
| Ilya Sutskever | OpenAI 联合创始人，后创办 SSI | 2018-2024 | 规模化预训练和通用智能路线的思想推动者 | GPT 系列、OpenAI 研究路线 | 对“scale 会带来什么”有长期影响 | [Scholar 搜索](https://scholar.google.com/scholar?q=Ilya+Sutskever) |
| Tom Brown | OpenAI | 2020 前后 | GPT-3 第一作者 | [GPT-3](https://arxiv.org/abs/2005.14165) | GPT-3 是行业历史里不可绕开的节点 | [Scholar 搜索](https://scholar.google.com/scholar?q=Tom+B.+Brown+GPT-3) |
| Jared Kaplan | Anthropic 共同创始人 | 2020 起 | Scaling laws 核心作者之一 | [Scaling Laws](https://arxiv.org/abs/2001.08361) | 训练资源分配与能力增长理解的关键人物 | [Scholar 搜索](https://scholar.google.com/scholar?q=Jared+Kaplan) |
| Long Ouyang | OpenAI | 2021-2022 | InstructGPT 第一作者 | [InstructGPT](https://arxiv.org/abs/2203.02155) | 如果只选一个“后训练改变行业”的作者，他是最重要之一 | [Scholar 搜索](https://scholar.google.com/scholar?q=Long+Ouyang) |
| John Schulman | OpenAI / 对齐研究核心人物 | 2017 起 | PPO 与 RLHF 方向关键影响者 | PPO、InstructGPT 背后方法链 | 想理解 RLHF，几乎绕不开他 | [Scholar 搜索](https://scholar.google.com/scholar?q=John+Schulman) |
| Jason Wei | Google DeepMind / OpenAI 路线重要研究者 | 2022 起 | Chain-of-Thought、自一致性等推理提示方法 | CoT、self-consistency | 推理时代前史中非常关键 | [Scholar 搜索](https://scholar.google.com/scholar?q=Jason+Wei+chain+of+thought) |
| Noam Brown | OpenAI | 2024 起 | reasoning / search / deliberation 路线代表人物 | o1 时代公开叙事的重要人物 | 若关注推理模型，应长期跟踪 | [Scholar 搜索](https://scholar.google.com/scholar?q=Noam+Brown) |
| Dario Amodei | Anthropic CEO / 研究领导者 | 2021 起 | 安全、可解释性、对齐与 scaling 的产业化推动 | Claude、Anthropic 研究路线 | 兼具技术判断与产业影响力 | [Anthropic 主页](https://www.anthropic.com/team/dario-amodei) |
| Amanda Askell | Anthropic 研究员 | 2022 起 | Constitutional AI、Claude 性格与对齐设计 | [Constitutional AI](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback) | 是“Claude 为什么像 Claude”的关键人物 | [Scholar 搜索](https://scholar.google.com/scholar?q=Amanda+Askell) |
| Jack Clark | Anthropic 联合创始人 | 2021 起 | 把技术趋势持续解释给行业的少数高质量公共写作者之一 | Claude 对外技术叙事、Import AI | 对长期跟踪行业极有价值 | [Import AI](https://jack-clark.net/) |
| Demis Hassabis | Google DeepMind CEO | 2023 起（在 LLM 主战场） | Gemini 路线、Google 大模型产品整合 | Gemini 系列 | 代表 Google 的长期 AGI / multimodal 判断 | [DeepMind 主页](https://deepmind.google/about/) |
| Jeff Dean | Google 首席科学家 | 长期 | 大规模训练基础设施、Pathways、Google AI 系统能力 | PaLM、TPU/Pathways 路线 | 理解大模型背后的系统工程，Jeff Dean 非常关键 | [Scholar 搜索](https://scholar.google.com/scholar?q=Jeff+Dean) |
| Quoc Le | Google | 2022 起 | PaLM、多模态方向重要推动者 | PaLM、Gemini 相关路线 | Google 大模型研究的代表性人物 | [Scholar 搜索](https://scholar.google.com/scholar?q=Quoc+Le) |
| Hugo Touvron | Meta GenAI 研究者 | 2023-2024 | LLaMA 论文作者群代表人物之一 | [LLaMA](https://arxiv.org/abs/2302.13971) | 想理解开源 LLM 崛起，LLaMA 论文作者值得跟 | [Scholar 搜索](https://scholar.google.com/scholar?q=Hugo+Touvron) |
| Yann LeCun | Meta 首席 AI 科学家 | 长期 | 开源与非生成式世界模型叙事的长期影响者 | Meta AI 公开立场 | 对主流路线的反思很有价值，即便其路线未必已胜出 | [主页](https://yann.lecun.com/) |
| Liang Wenfeng | DeepSeek 创始人 | 2024 起 | 推动 DeepSeek 的高性价比和开源推理路线 | DeepSeek-V2/V3/R1 | 产业影响极大；但个人稳定技术输出较少 | [DeepSeek GitHub](https://github.com/deepseek-ai) |
| Chi Zhang | 字节 Seed 研究负责人之一 | 2025 起 | Seed 推理/多模态公开化的重要技术窗口 | Seed-Thinking/Seed1.5-VL | 代表字节公开研究路线 | [Scholar 搜索](https://scholar.google.com/scholar?q=Chi+Zhang+ByteDance+Seed) |
| Mingxuan Wang | 字节 Seed 核心研究者 | 2024-2025 | 多语、翻译、大模型训练/对齐方向 | Seed 团队多篇公开工作 | 字节研究输出的重要作者 | [Scholar 搜索](https://scholar.google.com/scholar?q=Mingxuan+Wang+ByteDance) |
| Junjie Yan | MiniMax 创始人/CEO | 2024-2025 | 推动 MiniMax 的产品化与模型路线结合 | MiniMax-01、MiniMax-M1 | 对中国创业公司如何打 LLM 有代表性 | [MiniMax 官方](https://www.minimaxi.com/) |
| Jie Tang | 清华 / 智谱关键学术与产业人物 | 2022 起 | GLM、ChatGLM、Agent 路线的重要源头人物 | GLM-130B、ChatGLM、AutoGLM | 中国大模型“学术-产业”最关键桥梁之一 | [主页](https://keg.cs.tsinghua.edu.cn/jietang/) |
| Yuxiao Dong | 清华 / 智谱生态研究者 | 2023 起 | GLM 后续演进、评测与 agent 方向 | GLM 系列 | 想跟中国 GLM 路线，值得关注 | [Scholar 搜索](https://scholar.google.com/scholar?q=Yuxiao+Dong) |

**争议与说明**
- `Ilya Sutskever`、`Yann LeCun` 这类人物影响力极大，但其近年的公开技术输出密度不总与产业影响力同步。
- `Liang Wenfeng`、`Junjie Yan` 这类人物产业影响大，但稳定公开技术输出相对少，建议通过公司技术报告和官方仓库跟踪。
- `OpenAI` 的许多核心研究推进者（如 Jakub Pachocki、Mark Chen 等）影响显著，但稳定、可长期追踪的公开技术渠道相对少。

### 7.2 小结表（适合长期跟踪）

| 人物 | 主要方向 | 代表贡献 | 最值得关注的链接 | 关注理由 |
|---|---|---|---|---|
| Ashish Vaswani | 架构 | Transformer | [Scholar](https://scholar.google.com/scholar?q=Ashish+Vaswani) | LLM 架构源头 |
| Noam Shazeer | 高效架构 / MoE | Transformer、MoE | [Scholar](https://scholar.google.com/scholar?q=Noam+Shazeer) | 未来高效路线关键 |
| Long Ouyang | 对齐 | InstructGPT | [Scholar](https://scholar.google.com/scholar?q=Long+Ouyang) | 后训练时代关键作者 |
| John Schulman | RLHF | PPO / RLHF 方法链 | [Scholar](https://scholar.google.com/scholar?q=John+Schulman) | 想懂对齐必跟 |
| Jason Wei | 推理 | Chain-of-Thought | [Scholar](https://scholar.google.com/scholar?q=Jason+Wei+chain+of+thought) | 推理时代前史核心 |
| Dario Amodei | 安全/产业路线 | Claude / Anthropic 路线 | [Anthropic](https://www.anthropic.com/team/dario-amodei) | 技术判断和行业判断都重要 |
| Demis Hassabis | 多模态/平台 | Gemini | [DeepMind](https://deepmind.google/about/) | Google 路线总判断者 |
| Jeff Dean | 系统工程 | TPU/Pathways/PaLM | [Scholar](https://scholar.google.com/scholar?q=Jeff+Dean) | 训练系统与算力路线关键 |
| Hugo Touvron | 开源模型 | LLaMA | [Scholar](https://scholar.google.com/scholar?q=Hugo+Touvron) | 开源崛起核心作者 |
| Liang Wenfeng | 高性价比/开源推理 | DeepSeek-V3/R1 | [DeepSeek GitHub](https://github.com/deepseek-ai) | 成本曲线重写者 |
| Jie Tang | 中国 GLM 路线 | GLM / ChatGLM | [主页](https://keg.cs.tsinghua.edu.cn/jietang/) | 国内学术产业桥梁 |
| Jack Clark | 行业解释框架 | Import AI | [Import AI](https://jack-clark.net/) | 长期高质量行业判断 |

---

## 第八部分：面向学习者的“关键知识提炼”

### A. 必学核心

| 知识点 | 对应历史 | 为什么重要 | 应学到什么程度 | 推荐关键词 |
|---|---|---|---|---|
| Transformer 与注意力 | 2017 后全部历史 | 不懂它就不懂 LLM 的底层结构 | 能解释 self-attention、positional encoding、训练并行性 | attention, KV cache, RoPE |
| 预训练与 scaling laws | GPT-3/PaLM/Llama/DeepSeek | 决定为什么“大模型会突然有涌现能力感” | 能解释数据/参数/算力之间的基本关系 | scaling laws, Chinchilla, compute-optimal |
| In-context learning / prompting | GPT-3 到今天 | 是模型作为接口的基础 | 能设计 few-shot、system prompt、CoT 模板 | ICL, CoT, self-consistency |
| 指令微调与对齐 | InstructGPT/ChatGPT/Claude | 决定模型为什么“像助手”而不是“像补全器” | 理解 SFT、偏好数据、reward model | SFT, RLHF, DPO, RLAIF |
| Chat 产品化逻辑 | ChatGPT 以后 | 决定你如何理解“能力”与“可用性”的差别 | 能从产品视角分析模型发布 | chat UX, latency, safety, feedback loop |

### B. 重要进阶

| 知识点 | 对应历史 | 为什么重要 | 应学到什么程度 | 推荐关键词 |
|---|---|---|---|---|
| 长上下文机制与局限 | Claude 2、Gemini 1.5、GPT-4.1 | 现在几乎所有厂商都在宣传，但理解最容易失真 | 能解释为什么 1M token 不等于真记忆/真规划 | RoPE scaling, long-context eval, lost-in-the-middle |
| 多模态模型 | Gemini、GPT-4o、Claude 3、Seed | 行业接口正在从文本框升级 | 理解 VL 对齐、音频流式、多模态工具调用 | VLM, omni, audio-text, video understanding |
| 推理模型 | o1、R1、Claude 3.7、Seed-Thinking | 当前最核心战场 | 理解 process supervision、test-time compute、verifier | reasoning RL, deliberate decoding, test-time compute |
| MoE 与高性价比 | Mixtral、DeepSeek、Llama 4 | 直接决定成本结构与可部署性 | 能分析激活参数、路由、吞吐 | MoE, sparse routing, MLA, FP8 |
| Agent / tool use | Claude Code、AutoGLM、Computer Use | 模型正从回答器变成执行器 | 理解规划、工具调用、状态管理、重试 | function calling, toolformer, agent loop |

### C. 可选专题

| 知识点 | 对应历史 | 为什么重要 | 应学到什么程度 | 推荐关键词 |
|---|---|---|---|---|
| 检索增强与外部记忆 | ChatGPT 以后应用层 | 不是所有能力都应靠模型内化 | 理解 RAG 与长上下文的边界 | RAG, retrieval, memory |
| 蒸馏、量化、端侧部署 | 开源与小模型路线 | 直接关系到落地成本 | 能做基本部署决策 | distillation, quantization, vLLM |
| 评测体系与 benchmark 污染 | 2023 以后 | 今天很多“领先”未必稳固 | 能质疑 benchmark、看真实任务 | HELM, LiveBench, contamination |
| 安全、可控性、制度约束 | 全阶段，2022 后加速 | 产业落地绕不开 | 理解 system card、red teaming、policy layer | safety eval, system card, red teaming |

---

## 第九部分：快速学习大纲

### 阶段 1：建立基础框架
- **学习目标**
  - 搭建“架构 - 训练 - 接口 - 产品”四层框架。
- **必看主题**
  - Transformer、BERT/T5、scaling laws、GPT-3。
- **建议顺序**
  - Transformer -> BERT/T5 -> Scaling Laws -> GPT-3。
- **预期收获**
  - 你会明白 LLM 不是“突然出现的 ChatGPT”，而是长期累积的结果。

### 阶段 2：理解现代 LLM 崛起
- **学习目标**
  - 理解为什么 2022-2023 会发生赛道爆发。
- **必看主题**
  - InstructGPT、FLAN、Constitutional AI、ChatGPT、GPT-4、LLaMA。
- **建议顺序**
  - InstructGPT -> ChatGPT -> GPT-4 -> LLaMA / Alpaca。
- **预期收获**
  - 你会建立“对齐 > 纯规模”的判断框架。

### 阶段 3：理解当前竞争焦点
- **学习目标**
  - 理解 2024-2025 为什么竞争重心变了。
- **必看主题**
  - Gemini 1.5 长上下文、GPT-4o 多模态、DeepSeek-V2/V3 成本路线、o1/R1 推理、Claude 3.5/3.7 coding agent、Llama 3.1 开源前沿。
- **建议顺序**
  - Claude 2/Gemini 1.5 -> GPT-4o -> DeepSeek-V2/V3 -> o1/R1 -> Claude Code / AutoGLM。
- **预期收获**
  - 你会知道今天真正关键的变量已不是“参数更大”，而是“推理、成本、工具、可靠性”。

### 阶段 4：形成自己的判断框架
- **学习目标**
  - 能独立判断一个新模型发布到底意味着什么。
- **必看主题**
  - 成本结构、训练后优化、评测、Agent reliability、数据瓶颈。
- **建议顺序**
  - 先看历史主线，再看当前瓶颈，再看未来路径假设。
- **预期收获**
  - 你能把新闻发布会和真正的历史节点区分开。

### 2 周速读版

1. 第 1-2 天：Transformer、BERT、T5、scaling laws
2. 第 3-4 天：GPT-3、InstructGPT、ChatGPT
3. 第 5-6 天：GPT-4、Claude、LLaMA、Alpaca
4. 第 7-8 天：Claude 2、Gemini 1.5、长上下文
5. 第 9-10 天：GPT-4o、多模态
6. 第 11-12 天：DeepSeek-V2/V3、MoE、成本路线
7. 第 13-14 天：o1、R1、Claude 3.7、Agent/coding

### 8 周系统版

1. **第 1 周**：Transformer/BERT/T5/预训练基础
2. **第 2 周**：Scaling laws、GPT-3、ICL、promptability
3. **第 3 周**：FLAN、InstructGPT、RLHF、Constitutional AI
4. **第 4 周**：ChatGPT、GPT-4、产品化与安全
5. **第 5 周**：LLaMA、开源生态、蒸馏与部署
6. **第 6 周**：长上下文、多模态、工具调用
7. **第 7 周**：MoE、DeepSeek、推理模型、test-time compute
8. **第 8 周**：Agent、评测、当前瓶颈、未来路径判断

---

## 第十部分：基于历史发展，判断当前 LLM 面临的最大问题

以下按重要性排序。

### 1. 推理能力的真实性、泛化性与稳定性
- **问题是什么**
  - 模型能否稳定地“先想再答”，而不是只在题库上表现好。
- **为什么现在最核心**
  - 因为自 `o1`、`R1`、`Claude 3.7`、`Seed-Thinking` 起，行业主战场已切到 reasoning。[OpenAI](https://openai.com/index/learning-to-reason-with-llms/) [DeepSeek](https://github.com/deepseek-ai/DeepSeek-R1) [Anthropic](https://www.anthropic.com/news/claude-3-7-sonnet)
- **它如何显现**
  - GPT-3/GPT-4 时代主要靠预训练和提示技巧；到 2024 年，厂商开始公开强调思维预算、过程推理、解题链条。
- **已有解法**
  - CoT、自一致性、过程监督、reasoning RL、蒸馏。
- **为什么还不够**
  - 泛化、稳定性、长度控制、幻觉性推理、奖励投机仍然存在。
- **如果解决会改变什么**
  - 会把模型从“高水平回答器”推向“可靠问题求解器”。
- **学习者要补什么**
  - CoT、verifier、process reward、search/test-time compute。

### 2. 高质量数据与合成数据的边界
- **问题是什么**
  - 高质量人工数据有限，合成数据有用但会积累偏差。
- **为什么现在成为核心**
  - 预训练互联网文本红利趋缓，后训练和 reasoning 更依赖高质量轨迹数据。
- **它如何显现**
  - 从 InstructGPT 的人工标注，到 Anthropic 的 AI feedback，再到 R1 和各家 reasoning 模型对蒸馏/自举的依赖。[InstructGPT](https://arxiv.org/abs/2203.02155) [Constitutional AI](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback) [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1)
- **已有解法**
  - 合成数据、自训练、拒绝采样、teacher-student distillation。
- **为什么还不够**
  - 好的 teacher 稀缺；坏数据会固化模式；“会做题”不等于“会泛化”。
- **如果解决会改变什么**
  - 决定下一阶段谁能持续提升 reasoning 和 agent 可靠性。
- **学习者要补什么**
  - 数据配方、合成数据筛选、偏好数据质量、蒸馏。

### 3. Agent 可靠性与执行闭环
- **问题是什么**
  - 模型能写计划，但不一定能稳定完成长任务。
- **为什么现在成为核心**
  - 因为工具调用、Computer Use、Claude Code、AutoGLM、各种 coding agent 已进入真实工作流。[Anthropic Computer Use](https://www.anthropic.com/news/3-5-models-and-computer-use) [AutoGLM](https://docs.bigmodel.cn/cn/guide/agents/introduction)
- **它如何显现**
  - 从函数调用到桌面操作，模型被要求处理状态、回滚、异常、权限、时序。
- **已有解法**
  - 工具 schema、规划器/执行器分层、环境反馈、重试机制。
- **为什么还不够**
  - 长链路误差累积、环境噪声、权限安全、评测标准缺失。
- **如果解决会改变什么**
  - Agent 会从 demo 变成企业软件层的真正替代者。
- **学习者要补什么**
  - tool use、workflow orchestration、state/memory、可靠性工程。

### 4. 训练成本、推理成本与商业化压力
- **问题是什么**
  - 顶级模型昂贵，便宜模型又难保持前沿能力。
- **为什么现在成为核心**
  - GPT-4o、Claude 3.5 Sonnet、DeepSeek-V2/V3、MiniMax-M1 的共同逻辑都是“更便宜地给出足够强的能力”。[GPT-4o](https://openai.com/index/hello-gpt-4o/) [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3) [MiniMax-M1](https://github.com/MiniMax-AI/MiniMax-M1)
- **它如何显现**
  - 行业从拼“谁最强”转向拼“谁能以合适成本持续服务”。
- **已有解法**
  - MoE、FP8、context caching、蒸馏、端侧部署。
- **为什么还不够**
  - 推理时代 test-time compute 会再次推高成本。
- **如果解决会改变什么**
  - 会重排 API 市场和开源/闭源的竞争格局。
- **学习者要补什么**
  - MoE、推理系统、显存/带宽瓶颈、价格结构。

### 5. 长上下文并不等于有效记忆、有效检索、有效规划
- **问题是什么**
  - token 上限很长，不代表模型真能读懂、记住、利用全部内容。
- **为什么现在很关键**
  - Gemini 1.5、Claude 2、GPT-4.1、MiniMax-01 都把长上下文推成卖点。[Gemini 1.5](https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/) [GPT-4.1](https://openai.com/index/gpt-4-1/)
- **它如何显现**
  - 实际应用常出现中段遗失、检索失败、规划混乱。
- **已有解法**
  - RAG、memory hierarchy、chunking、reranking、cache。
- **为什么还不够**
  - 这是“表示、检索、推理”三者耦合问题，不是简单扩 context 就能解决。
- **如果解决会改变什么**
  - 代码库级 agent、企业知识代理会更可靠。
- **学习者要补什么**
  - long-context eval、RAG、memory systems、attention scaling。

### 6. 评测体系失真与 benchmark 饱和
- **问题是什么**
  - 公开 benchmark 很容易被刷分、污染、过拟合。
- **为什么现在更严重**
  - 当多家模型都接近高分时，基准已不足以区分真实差距。
- **它如何显现**
  - 厂商越来越多转向私有 eval、任务级评测、产品内部指标。
- **已有解法**
  - 更动态的数据集、真实任务评测、Arena、人评。
- **为什么还不够**
  - 可复现性与实时性难兼得。
- **如果解决会改变什么**
  - 行业会更准确地知道“谁真的更强，强在哪”。
- **学习者要补什么**
  - benchmark 设计、污染、task eval、online eval。

### 7. 多模态 grounding 与安全可控
- **问题是什么**
  - 看图/听音/操作桌面不等于真正理解世界约束。
- **为什么是未来 1-3 年更严重的问题**
  - 因为 GPT-4o、Gemini、Computer Use、视觉代理正在把模型推向真实环境。
- **它如何显现**
  - 误识别、错误操作、越权执行、场景脆弱性。
- **已有解法**
  - 工具白名单、权限沙箱、视觉微调、环境回执。
- **为什么还不够**
  - 真实世界远比 benchmark 复杂。
- **如果解决会改变什么**
  - 多模态 agent 才可能进入关键业务流。
- **学习者要补什么**
  - VLM、agent safety、人机协作边界。

---

## 第十一部分：基于历史演进，推演未来可能的发展路径

### 路径 1：推理能力继续成为核心主战场
- **核心逻辑**
  - 预训练规模收益递减后，reasoning 是最清晰的新增长点。
- **为什么会出现**
  - o1、R1、Claude 3.7、Seed-Thinking 已证明市场和技术都在向此集中。
- **历史前兆**
  - CoT -> self-consistency -> tool use -> reasoning RL。
- **依赖突破**
  - 更好的 verifier、过程监督、可控 test-time compute。
- **改变的竞争维度**
  - 从“参数/训练集”转向“推理训练与解题稳定性”。
- **更可能受益者**
  - OpenAI、DeepSeek、Anthropic、Seed。
- **成真信号**
  - 厂商更频繁公布推理预算、过程分数、任务级 solve rate。
- **证伪信号**
  - reasoning 提升主要停留在少数 benchmark、无法迁移到真实任务。

### 路径 2：Agent 从 demo 走向可靠生产系统，但会是“受约束的 Agent”
- **核心逻辑**
  - 未来最值钱的不是会聊天，而是能稳定完成工作。
- **为什么会出现**
  - Claude Code、Computer Use、AutoGLM、coding agent 已经是最接近付费价值的方向。
- **历史前兆**
  - function calling -> workflow tool use -> coding agent -> desktop agent。
- **依赖突破**
  - 状态管理、环境反馈、故障恢复、权限控制。
- **改变的竞争维度**
  - 产品整合、工具生态、执行可靠性会超过单模型 leaderboard。
- **更可能受益者**
  - Anthropic、OpenAI、Google、智谱，以及拥有分发入口的厂商。
- **成真信号**
  - 企业开始为 agent workflow 而非纯 token 付费。
- **证伪信号**
  - agent 仍主要停留在短演示和不稳定 PoC。

### 路径 3：MoE / 稀疏化 / 蒸馏继续重构成本曲线
- **核心逻辑**
  - 需求持续增长，但成本不能无限上涨。
- **为什么会出现**
  - Mixtral、DeepSeek-V2/V3、Llama 4 已证明稀疏化是强趋势。
- **历史前兆**
  - 从 dense scaling 到专家路由、FP8、sparse attention。
- **依赖突破**
  - 更稳定的路由训练、更好的 serving、软硬件协同。
- **改变的竞争维度**
  - 高性能模型不再是超大预算公司的专利。
- **更可能受益者**
  - DeepSeek、Meta、Google、Seed、开源生态。
- **成真信号**
  - 更多前沿模型公开采用 sparse / MoE / hybrid attention。
- **证伪信号**
  - 稀疏化带来的复杂度和不稳定性抵消了成本收益。

### 路径 4：开源继续蚕食闭源底层护城河，闭源靠产品整合维持优势
- **核心逻辑**
  - 基础模型能力将更快商品化，真正差异化转向数据飞轮、产品入口、工作流。
- **为什么会出现**
  - LLaMA、Llama 3.1、DeepSeek-R1 已反复证明开源并不只是跟随。
- **历史前兆**
  - LLaMA -> Llama 2/3.1 -> DeepSeek-R1 -> 全行业蒸馏/私有部署。
- **依赖突破**
  - 开源高质量 teacher、部署工具链、社区迭代速度。
- **改变的竞争维度**
  - “模型本身”价值占比下降，“平台与产品”价值占比上升。
- **更可能受益者**
  - Meta、DeepSeek、Qwen、企业私有化服务商。
- **成真信号**
  - 更多企业优先采用开源底座 + 自有后训练。
- **证伪信号**
  - 前沿闭源在 reasoning/agent 上持续保持明显代差。

### 路径 5：多模态将从“会看会听”走向“可操作世界接口”
- **核心逻辑**
  - 终极高价值场景不是图片问答，而是现实世界交互。
- **为什么会出现**
  - GPT-4o、Gemini、Seed1.5-VL、Computer Use 都在把感知和动作连接起来。
- **历史前兆**
  - VLM -> real-time audio/video -> desktop/mobile interaction。
- **依赖突破**
  - grounding、动作安全、长期记忆、环境建模。
- **改变的竞争维度**
  - 谁能把模型放进 OS、浏览器、办公流、机器人流。
- **更可能受益者**
  - OpenAI、Google、Meta、字节。
- **成真信号**
  - 多模态代理在真实软件环境中稳定完成复杂任务。
- **证伪信号**
  - 多模态仍主要停留在内容生成和浅层理解。

### 路径 6：数据工程与验证器成为新瓶颈
- **核心逻辑**
  - 未来优势不只是“多数据”，而是“更能教会模型正确思考的数据和验证器”。
- **为什么会出现**
  - reasoning 训练需要高质量轨迹、可验证任务、可用反馈。
- **历史前兆**
  - InstructGPT 的人工数据、Anthropic 的 constitutional data、R1 的蒸馏链。
- **依赖突破**
  - 自动标注、程序化验证、反事实数据、在线迭代。
- **改变的竞争维度**
  - 数据运营能力将接近算力的重要性。
- **更可能受益者**
  - 拥有产品反馈闭环和任务验证环境的厂商。
- **成真信号**
  - 厂商更频繁讨论 synthetic curriculum、verifier、online RL。
- **证伪信号**
  - 纯靠预训练扩规模又重新成为主提升来源。

### 路径 7：小模型高性能化、本地化、个人化成为稳定分支
- **核心逻辑**
  - 不是所有场景都需要最大模型；隐私、延迟、成本会逼出本地模型需求。
- **为什么会出现**
  - Llama 3.2、Gemma、Phi、端侧芯片进步、企业私有部署需求。
- **历史前兆**
  - Alpaca、ChatGLM-6B、Gemma、手机端 AI。
- **依赖突破**
  - 蒸馏、量化、编译优化、个性化微调。
- **改变的竞争维度**
  - 谁能把“够强的小模型”塞进真实设备和行业软件。
- **更可能受益者**
  - Meta、Google、Apple 生态玩家、开源社区。
- **成真信号**
  - 本地模型在办公、手机、边缘设备渗透率上升。
- **证伪信号**
  - 大模型 API 成本下降快到足以压制本地需求。

**总判断**
- 概率最高的两条主线是：`reasoning 持续强化` 和 `agent/workflow 可靠化`
- 最容易被高估的方向是：`单纯更长上下文` 和 `没有执行闭环的“自动代理”演示`
- 最容易长期低估的方向是：`数据工程/验证器` 与 `系统工程/成本结构`

---

## 第十二部分：关键结论

1. 改变行业结构的第一关键变量不是参数量本身，而是 `规模化带来的 promptability`。
2. 第二关键变量是 `InstructGPT 式后训练`，它把“会生成”变成“会配合”。
3. ChatGPT 的历史地位高于绝大多数单个模型版本，因为它改变的是产品分发和社会采用曲线。
4. GPT-4 定义了第一代“真正通用”的前沿助手，但不是后训练时代最根本的起点。
5. Anthropic 的最大历史贡献不是某个 benchmark，而是把 `Constitutional AI + 长上下文 + 企业可靠性` 做成独立路线。
6. Google 对 LLM 历史最大的贡献仍是基础范式；从 Transformer 到 T5，再到 Gemini 1.5，都是“底层规则制定者”角色。
7. Meta 改变行业结构的方式不是 API，而是开放权重；LLaMA 是开源生态的历史分水岭。
8. DeepSeek-V2/V3 的意义不亚于许多“更强模型”发布，因为它们重写的是成本预期。
9. o1 与 R1 共同标志了行业从“直接答题模型”进入“推理模型”时代。
10. 长上下文很重要，但它常被误解；`能塞进更多 token` 不等于 `能更好地记忆、检索、规划`。
11. 多模态真正重要的不是“会看图”，而是它正在把模型接口从文本框扩展到世界交互。
12. Agent 不是多加几个工具调用就成立；真正的难点在可靠闭环与执行稳定性。
13. 当前前沿竞争，已经从“预训练谁更大”转向“后训练谁更强、系统谁更省、产品谁更稳”。
14. 数据与验证器会成为未来最关键的隐性瓶颈之一。
15. 开源不会全面替代闭源，但会持续压缩闭源基础模型的纯能力溢价。
16. 闭源厂商未来更可能靠 `产品整合、工具链、专有数据、工作流入口` 维持优势。
17. 对学习者来说，最值得投入的主线是：`Transformer -> scaling -> 对齐 -> Chat 产品化 -> 多模态/长上下文 -> reasoning -> agent`。
18. 真正高历史地位的技术通常会改变主优化目标；只带来局部 benchmark 上升的热点，长期影响往往有限。

---

## 第十三部分：参考资料

### A. OpenAI
- [GPT-3: Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)
- [InstructGPT](https://arxiv.org/abs/2203.02155)
- [ChatGPT 官方博客](https://openai.com/blog/chatgpt)
- [GPT-4 官方研究页](https://openai.com/research/gpt-4)
- [GPT-4o 官方页](https://openai.com/index/hello-gpt-4o/)
- [Learning to reason with LLMs（o1）](https://openai.com/index/learning-to-reason-with-llms/)
- [GPT-4.1 官方页](https://openai.com/index/gpt-4-1/)

### B. Anthropic / Claude
- [Constitutional AI](https://www.anthropic.com/research/constitutional-ai-harmlessness-from-ai-feedback)
- [Introducing Claude](https://www.anthropic.com/news/introducing-claude)
- [Claude 2](https://www.anthropic.com/news/claude-2)
- [The Claude 3 model family](https://www.anthropic.com/news/the-claude-3-model-family)
- [Claude 3.5 Sonnet](https://www.anthropic.com/news/claude-3-5-sonnet)
- [Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)
- [Claude Opus 4 and Sonnet 4](https://www.anthropic.com/news/claude-opus-4-and-sonnet-4)
- [Claude model deprecations（用于交叉验证时间点）](https://docs.anthropic.com/en/docs/about-claude/model-deprecations)

### C. Google
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- [BERT](https://aclanthology.org/N19-1423/)
- [T5](https://jmlr.org/papers/v21/20-074.html)
- [PaLM](https://arxiv.org/abs/2204.02311)
- [PaLM 2 官方博客](https://blog.google/technology/ai/google-palm-2-ai-large-language-model/)
- [Gemini 1.0 官方博客](https://blog.google/technology/ai/google-gemini-ai/)
- [Gemini 1.5 Pro 官方博客](https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/)
- [Gemini 1.5 Flash 更新](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-gemma-developer-updates-may-2024/)
- [Gemini 官方技术页](https://deepmind.google/technologies/gemini/)

### D. Meta
- [LLaMA](https://arxiv.org/abs/2302.13971)
- [Llama 2](https://arxiv.org/abs/2307.09288)
- [Llama 3.1 官方发布](https://about.fb.com/br/news/2024/07/apresentando-o-llama-3-1-nossos-modelos-mais-capazes-ate-o-momento/)
- [Llama 3 技术报告（含 3/3.1 路线）](https://arxiv.org/abs/2407.21783)
- [Llama 4 官方发布](https://about.fb.com/news/2025/04/introducing-llama-4/)
- [Llama 3.2 官方发布](https://about.fb.com/news/2024/09/llama-3-2-revolutions-open-small-and-multimodal-ai/)

### E. DeepSeek
- [DeepSeek-Coder](https://github.com/deepseek-ai/deepseek-coder)
- [DeepSeek-V2](https://arxiv.org/abs/2405.04434)
- [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)
- [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1)
- [DeepSeek API 更新日志](https://api-docs.deepseek.com/updates/)
- [DeepSeek-V3.2 官方发布](https://api-docs.deepseek.com/news/news251201)

### F. 字节 Seed
- [Seed-Thinking-v1.5 官方博客](https://seed.bytedance.com/zh/blog/%E5%AD%97%E8%8A%82%E8%B7%B3%E5%8A%A8%E6%9C%80%E6%96%B0%E6%80%9D%E8%80%83%E6%A8%A1%E5%9E%8B-seed-thinking-v1-5%E6%8A%80%E6%9C%AF%E7%BB%86%E8%8A%82%E5%85%AC%E5%BC%80)
- [Seed-Thinking-v1.5 GitHub](https://github.com/ByteDance-Seed/Seed-Thinking-v1.5)
- [Seed1.5-VL GitHub](https://github.com/ByteDance-Seed/Seed1.5-VL)

### G. MiniMax
- [MiniMax 模型发布记录](https://platform.minimaxi.com/docs/release-notes/models)
- [MiniMax-M1 GitHub](https://github.com/MiniMax-AI/MiniMax-M1)

### H. 智谱 / Zhipu
- [GLM-130B](https://arxiv.org/abs/2210.02414)
- [ChatGLM-6B](https://github.com/THUDM/ChatGLM-6B)
- [GLM-4 文档](https://docs.bigmodel.cn/cn/guide/models/text/glm-4)
- [AutoGLM / Agent 文档](https://docs.bigmodel.cn/cn/guide/agents/introduction)
- [GLM-4.5 GitHub](https://github.com/zai-org/GLM-4.5)

### I. 其他关键节点
- [Scaling Laws](https://arxiv.org/abs/2001.08361)
- [FLAN / Finetuned Language Models Are Zero-Shot Learners](https://jmlr.org/papers/v25/23-0870.html)
- [Alpaca](https://crfm.stanford.edu/2023/03/13/alpaca.html)
- [Mixtral 8x7B](https://mistral.ai/news/mixtral-of-experts)

### J. 关键人物跟踪入口
- [Jack Clark / Import AI](https://jack-clark.net/)
- [Jie Tang 主页](https://keg.cs.tsinghua.edu.cn/jietang/)
- [Yann LeCun 主页](https://yann.lecun.com/)
- [Anthropic Team](https://www.anthropic.com/team)
- [DeepMind About](https://deepmind.google/about/)
- 其余人物可通过 Scholar 搜索入口长期跟踪，见第七部分。

**资料说明**
- OpenAI / Anthropic / Google 的关键事实多有官方页面可直接验证。
- Meta 的部分英文官方技术页对访客访问不稳定，因此本报告更多依赖 arXiv 技术报告与官方 newsroom 页面交叉验证。
- DeepSeek、Seed、MiniMax、智谱在不同时间点的信息透明度不一；部分节点采用官方 GitHub 首次公开时间、release notes 或官方文档作为主依据。
- 少数 2025 年国内厂商节点属于“多来源交叉推断”，已尽量优先使用官方发布入口。若你后续要把这份文档做成长期维护版，建议把这部分单独做“待补证据”标记。
