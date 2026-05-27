# 第一部分：研究说明

## 研究边界与纳入标准

这份报告不是“版本罗列史”，而是“代表性迭代史”。我优先纳入满足以下任一条件的节点：

1. 开启新范式  
2. 改变竞争焦点  
3. 持续影响产品形态  
4. 技术上有里程碑意义  
5. 成为同行对标对象  
6. 从今天回看能代表一段能力边界变化  

纯营销刷新、轻量 benchmark 提升、缺乏技术披露的“热闹版号”，一律降权处理。

这意味着：**ChatGPT、GPT-4、Llama 2、Gemini 1.5、GPT-4o、o1、DeepSeek-R1** 这类节点会被重写；而很多 “Turbo / Preview / patch” 级发布，只在必要时作为过渡节点出现。  

## 时间范围

主叙事覆盖两层：

- **前史底座（2017–2019）**：Transformer、T5 等，解释为什么 LLM 能成为独立赛道。  
- **主比较窗口（2020 Q1–2025 Q2）**：从 scaling laws / GPT-3 起，到推理、多模态、Agent、长上下文、MoE、开源竞赛、低成本高性能路线成熟。  

之所以把按季度总表的主窗口放在 2020 之后，是因为从这一阶段开始，厂商路线才真正可横向比较；在此之前，更像“底层范式酝酿期”。  
资料参考：  
- [Attention Is All You Need](https://research.google/pubs/attention-is-all-you-need/)

## 资料来源优先级

按以下优先级取证：

1. 官方发布页 / 官方博客 / 技术报告 / system card  
2. 论文 / arXiv / 官方研究页  
3. 官方文档 / API 文档  
4. 高质量第三方解析  
5. 关键人物的个人主页、Google Scholar、GitHub、X、机构研究页  

对 OpenAI、Anthropic、Google、Meta、DeepSeek，这类来源相对充分；对 Seed、MiniMax、Zhipu，官方技术披露整体偏少，尤其是训练配方、数据细节、系统卡公开度，文中会明确标注 **“信息透明度不足”**。

## 如何判断一个版本是否真的重要

判断标准不是“参数更大”或“榜单更高”，而是看它是否改变了行业共识：

- GPT-3 把 **in-context learning / promptability** 推成主舞台  
- InstructGPT / FLAN / Constitutional AI 把“原始 LM”转成“可交互助手”  
- ChatGPT 把 LLM 从研究对象变成产品范式  
- GPT-4 把能力边界拉到新的商业化阈值  
- Llama 2 把“商业可用开源权重”变成主流路线  
- Gemini 1.5、Claude 2/2.1 把长上下文推向主流  
- GPT-4o、Claude 3、Gemini 把多模态从“附加能力”变成基础能力  
- o1、Claude 3.7、Gemini 2.5、DeepSeek-R1 则把“推理训练 / test-time compute / reasoning post-training”推成最新主战场  

资料参考：  
- [GPT-3 论文页](https://openai.com/index/language-models-are-few-shot-learners/)

## 不确定性处理原则

凡是官方未公开的内容，我不把行业猜测写成事实。比如：

- 某些模型是否用了某种蒸馏
- 具体 RL 配方
- 数据来源比例
- 真实活跃参数与系统吞吐表现

如果只存在行业传闻，会写成 **“多来源推断”** 或 **“证据不足”**。  
对于 Seed、MiniMax、Zhipu 等厂商，只在官方页面明确披露或多来源稳定一致时才纳入硬结论。

---

# 第二部分：高质量时间轴总表（核心部分）

> 说明：这张表是**可维护的大纲版**。  
> 前史底座（不并入主表）：  
> - **Transformer（2017 Q2）**  
> - **T5（2019 Q4）**  
> 它们分别奠定了 LLM 的架构底座和“统一 text-to-text 接口”思路。  

| 季度 | OpenAI | Claude | Google | DeepSeek | Seed | MiniMax / Zhipu / Meta | 其他关键节点 |
|---|---|---|---|---|---|---|---|
| 2020 Q1 | **Scaling Laws**<br>时间：2020-01<br>改动：把参数/数据/算力关系形式化<br>资料：[官方/论文](https://openai.com/research/scaling-laws-for-neural-language-models)<br>影响：把“规模化”从经验变成路线图 | - | - | - | - | - | - |
| 2020 Q2 | **GPT-3**<br>时间：2020-05<br>改动：175B；few-shot/ICL 成主线<br>资料：[官方/论文](https://openai.com/index/language-models-are-few-shot-learners/)<br>影响：LLM 独立赛道成形 | - | - | - | - | - | - |
| 2020 Q3 | **Summarize from Human Feedback**<br>时间：2020-09<br>改动：奖励模型+PPO；RLHF 早期成型<br>资料：[官方/论文](https://openai.com/index/learning-to-summarize-with-human-feedback/)<br>影响：为 InstructGPT/ChatGPT 铺路 | - | - | - | - | - | - |
| 2020 Q4 | - | - | - | - | - | - | - |
| 2021 Q1 | - | - | - | - | - | **GLM**<br>时间：2021-03<br>改动：GLM 训练范式公开提出<br>资料：[官方时间线](https://z.ai/company)<br>影响：中国本土大模型路线早期节点 | - |
| 2021 Q2 | - | - | - | - | - | - | - |
| 2021 Q3 | - | - | - | - | - | - | - |
| 2021 Q4 | - | - | **FLAN**<br>时间：2021-10<br>改动：大规模 instruction tuning<br>资料：[论文/Google](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)<br>影响：把“指令化”推到台前 | - | - | - | - |
| 2022 Q1 | **InstructGPT**<br>时间：2022-03<br>改动：SFT+RM+PPO；1.3B 优于 175B 原始 GPT-3<br>资料：[论文/官方说明](https://aievidencehub.org/lib/B6YSYRMK)<br>影响：助手范式第一次被系统证明 | - | - | - | - | - | **Chain-of-Thought**<br>时间：2022-01<br>改动：把“示范推理链”变成能力放大器<br>资料：[论文](https://arxiv.gg/abs/2201.11903)<br>影响：推理能力进入主线 |
| 2022 Q2 | - | **HHH Assistant / RLHF**<br>时间：2022-04<br>改动：helpful+harmless 助手训练<br>资料：[Anthropic 论文](https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback)<br>影响：安全对齐成为产品前置条件 | **Chinchilla**<br>时间：2022-03/04<br>改动：compute-optimal training；同季度另有 PaLM<br>资料：[DeepMind/PaLM](https://deepmind.google/discover/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)<br>影响：重写“大=更好”的训练经济学 | - | - | - | - |
| 2022 Q3 | - | - | - | - | - | **GLM-130B**<br>时间：2022-08<br>改动：130B 开源发布<br>资料：[官方时间线](https://z.ai/company)<br>影响：中国开源大模型早期标志 | - |
| 2022 Q4 | **ChatGPT**<br>时间：2022-11<br>改动：对话式交互+RLHF 产品化<br>资料：[官方发布](https://openai.com/da-DK/index/chatgpt/)<br>影响：LLM 从研究对象变成全民产品 | **Constitutional AI**<br>时间：2022-12<br>改动：RLAIF/规则宪法式对齐<br>资料：[官方研究](https://www.anthropic.com/news/constitutional-ai-harmlessness-from-ai-feedback)<br>影响：对齐路线从 RLHF 分叉 | - | - | - | - | **ReAct**<br>时间：2022-11<br>改动：推理+行动交错<br>资料：[论文](https://arxiv.org/pdf/2210.03629)<br>影响：Agent 思路奠基 |
| 2023 Q1 | **GPT-4**<br>时间：2023-03<br>改动：更强通用能力；图像输入；8K/32K 上下文<br>资料：[官方技术报告](https://openai.com/is-IS/index/gpt-4-research/)<br>影响：闭源前沿能力边界上移 | - | - | - | - | - | **Toolformer**<br>时间：2023-02<br>改动：模型自监督学会调工具<br>资料：[论文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d842425e4bf79ba039352da0f658a906-Abstract-Conference.html)<br>影响：工具调用从提示技巧走向训练目标 |
| 2023 Q2 | **Function Calling**<br>时间：2023-06<br>改动：结构化 JSON 输出；API 连接稳定化<br>资料：[官方博客/文档](https://openai.com/index/function-calling-and-other-api-updates/)<br>影响：Agent 工程化真正起步 | - | **PaLM 2**<br>时间：2023-05<br>改动：更强多语/代码/推理；多尺寸族<br>资料：[Google 官方博客](https://blog.google/intl/ko-kr/company-news/technology/google-palm-2-ai-large-language-model-kr/)<br>影响：Google 从研究转向产品部署准备 | - | - | - | - |
| 2023 Q3 | - | **Claude 2**<br>时间：2023-07<br>改动：100K context；推理/编码提升<br>资料：[官方博客](https://www.anthropic.com/news/claude-2)<br>影响：长上下文首次大规模出圈 | - | - | - | **Llama 2**<br>时间：2023-07<br>改动：商业可用开源权重；同季度另有 ChatGLM 生态扩散<br>资料：[Meta/智谱时间线](https://about.fb.com/news/2023/07/llama-2/amp/)<br>影响：开源商业化合法性确立 | **Mistral 7B**<br>时间：2023-09<br>改动：小模型高性能；GQA+SWA<br>资料：[官方博客](https://mistral.ai/news/announcing-mistral-7b)<br>影响：7B 档进入强可用时代 |
| 2023 Q4 | - | **Claude 2.1**<br>时间：2023-11<br>改动：200K context；系统提示；beta tool use<br>资料：[官方博客](https://www.anthropic.com/index/claude-2-1)<br>影响：长上下文与工具化继续前推 | **Gemini 1.0**<br>时间：2023-12<br>改动：原生多模态；Ultra/Pro/Nano<br>资料：[官方发布](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/)<br>影响：Google 正式以 Gemini 统一前沿路线 | - | - | - | **Mixtral 8x7B**<br>时间：2023-12<br>改动：开源稀疏 MoE；同季度另有 DPO<br>资料：[官方博客](https://mistral.ai/news/mixtral-of-experts)<br>影响：MoE 从研究走向开源主流 |
| 2024 Q1 | - | **Claude 3**<br>时间：2024-03<br>改动：Haiku/Sonnet/Opus；强视觉；更强综合能力<br>资料：[官方发布](https://www.anthropic.com/news/claude-3-family)<br>影响：Anthropic 首次全面进入前沿第一梯队 | **Gemini 1.5**<br>时间：2024-02<br>改动：MoE；1M context 预览<br>资料：[官方发布](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)<br>影响：长上下文+MoE 成为新基线 | - | - | - | - |
| 2024 Q2 | **GPT-4o**<br>时间：2024-05<br>改动：端到端文本-视觉-语音；更快更便宜<br>资料：[官方发布](https://openai.com/index/hello-gpt-4o)<br>影响：多模态从“拼装”走向“一体化” | **Claude 3.5 Sonnet / Artifacts**<br>时间：2024-06<br>改动：高性价比前沿模型；Artifacts 工作区<br>资料：[官方发布](https://www.anthropic.com/news/claude-3-5-sonnet)<br>影响：从聊天走向协作式创作/开发 | **Gemini 1.5 Flash / Astra**<br>时间：2024-05<br>改动：更快长上下文；实时 agent 演示<br>资料：[官方发布](https://blog.google/innovation-and-ai/products/google-gemini-update-flash-ai-assistant-io-2024/)<br>影响：Google 把多模态+Agent 合流 | **DeepSeek-V2**<br>时间：2024-05<br>改动：MoE+MLA；显著降 KV cache/训练成本<br>资料：[官方 GitHub](https://github.com/deepseek-ai/DeepSeek-V2)<br>影响：高性价比路线首次形成全球冲击 | - | **Llama 3**<br>时间：2024-04<br>改动：开源助手能力显著提升；同季度另有 GLM-4/GLM-4-9B、Qwen2<br>资料：[Meta 官方](https://about.fb.com/news/2024/04/meta-ai-assistant-built-with-llama-3/)<br>影响：开源基础模型质量再上台阶 | - |
| 2024 Q3 | **o1**<br>时间：2024-09<br>改动：reasoning model；更长思考带来数理代码提升<br>资料：[官方发布](https://openai.com/index/introducing-openai-o1-preview/)<br>影响：前沿竞争转向“推理训练” | - | - | **DeepSeek-V2.5**<br>时间：2024-09<br>改动：通用+代码整合；结构化输出/工具能力保留<br>资料：[官方发布](https://api-docs.deepseek.com/news/news0905/)<br>影响：为 V3/R1 做产品过渡 | - | **Llama 3.1 405B**<br>时间：2024-07<br>改动：首个 “frontier-level” 开源大模型；同季度另有 GLM-4-Plus<br>资料：[Meta 官方](https://about.fb.com/news/2024/07/open-source-ai-is-the-path-forward/)<br>影响：开源第一次正面冲击闭源前沿叙事 | - |
| 2024 Q4 | **ChatGPT Pro / o1 pro mode**<br>时间：2024-12<br>改动：把高推理算力打包成产品层差异化<br>资料：[官方发布](https://openai.com/index/introducing-chatgpt-pro/)<br>影响：reasoning 的商业分层开始出现 | **Computer Use**<br>时间：2024-10<br>改动：屏幕/鼠标/键盘操作<br>资料：[官方文档](https://docs.anthropic.com/en/docs/build-with-claude/computer-use)<br>影响：Agent 从函数调用走向 GUI 执行 | **Gemini 2.0**<br>时间：2024-12<br>改动：native tool use；图像/音频输出；agentic era<br>资料：[官方发布](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-ai-update-december-2024/)<br>影响：Google 把“Agent 化”上升为平台叙事 | **DeepSeek-V3**<br>时间：2024-12<br>改动：671B/37B active；FP8；多 token 预测；低训练成本<br>资料：[官方 GitHub](https://github.com/deepseek-ai/DeepSeek-V3)<br>影响：效率型前沿模型冲击全球预期 | **Doubao VL / 基座升级**<br>时间：2024-12<br>改动：视觉推理与综合能力增强<br>资料：[官方发布](https://seed.bytedance.com/en/blog/the-doubao-visual-language-model-officially-released-with-general-model-capability-fully-comparable-to-gpt-4o)<br>影响：字节开始把 VL 放到主舞台 | **GLM-Zero Preview**<br>时间：2024-12<br>改动：推理预览；同季度另有 AutoGLM/GLM-4-Voice、abab7-preview<br>资料：[官方时间线](https://z.ai/company)<br>影响：国产厂商集体转向 reasoning / agent | **Qwen2.5-Turbo**<br>时间：2024-11<br>改动：1M context；稀疏注意力<br>资料：[官方博客](https://qwenlm.github.io/blog/qwen2.5-turbo/)<br>影响：长上下文进入更低成本开源层 |
| 2025 Q1 | **GPT-4.5**<br>时间：2025-02<br>改动：明确“无监督规模化”与“推理扩展”两条轴线<br>资料：[官方发布](https://openai.com/index/introducing-gpt-4-5/)<br>影响：OpenAI 首次公开承认双轨进化 | **Claude 3.7 Sonnet / Claude Code**<br>时间：2025-02<br>改动：hybrid reasoning；终端 agent<br>资料：[官方发布](https://www.anthropic.com/news/claude-3-7-sonnet)<br>影响：把“思考模式+编码代理”合并成一体 | **Gemini 2.5**<br>时间：2025-03<br>改动：thinking model；声明未来模型都会内建 reasoning<br>资料：[官方发布](https://blog.google/technology/google-deepmind/gemini-model-thinking-updates-march-2025/)<br>影响：Google 把 reasoning 从系列特例变成默认能力 | **DeepSeek-R1**<br>时间：2025-01<br>改动：R1-Zero 纯 RL 起步；R1 加入冷启动+多阶段后训练<br>资料：[官方文档/GitHub](https://api-docs.deepseek.com/news/news250120)<br>影响：开源 reasoning 真正爆发 | - | **MiniMax-01**<br>时间：2025-01<br>改动：行业级 linear attention；4M context 开源<br>资料：[官方发布](https://www.minimax.io/news/minimax-01-series-2)<br>影响：注意力与长上下文路线再分叉 | - |
| 2025 Q2 | **o3 / o4-mini**<br>时间：2025-04<br>改动：推理模型首次原生组合 ChatGPT 全工具；同季度另有 GPT-4.1<br>资料：[官方发布](https://openai.com/index/introducing-o3-and-o4-mini/)<br>影响：推理+工具+多模态进一步合流 | - | - | - | **Seed-Thinking-v1.5**<br>时间：2025-04<br>改动：200B/20B active；RL reasoning；同季度另有 Seed1.5-VL<br>资料：[官方技术报告/博客](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning)<br>影响：字节在 reasoning 与多模态上进入更强竞争位 | **Llama 4**<br>时间：2025-04<br>改动：原生多模态 MoE；10M context；同季度另有 MiniMax-M1<br>资料：[Meta 官方](https://about.fb.com/ko/news/2025/04/the-llama-4-herd-the-beginning-of-a-new-era-of-natively-multimodal-ai-innovation/)<br>影响：开源阵营继续押注稀疏化+超长上下文 | - |

---

# 第三部分：按厂商展开解读

## 1. OpenAI

### 总体路线

OpenAI 的历史主线非常清晰：先用 GPT-3 证明规模化和 in-context learning 的价值，再用 InstructGPT / ChatGPT 证明“原始 LM ≠ 好用助手”，再用 GPT-4 把前沿能力推到产品可用阈值，随后用 function calling、GPT-4o、o1/o3 把竞争重心从“更大更会聊天”转向“会调工具、会多模态、会推理”。

它也是最早把 **后训练（post-training）** 变成第一等公民的公司之一。  
资料参考：  
- [GPT-3](https://openai.com/index/language-models-are-few-shot-learners/)  
- [ChatGPT](https://openai.com/da-DK/index/chatgpt/)

### 代表性版本与为什么重要

#### GPT-3（2020）
不是“第一次会说话”，而是第一次让行业认真相信：只靠规模化预训练，就能获得 few-shot / zero-shot 通用能力。它把 prompt engineering 变成独立技能。  
资料参考：  
- [GPT-3 官方论文页](https://openai.com/index/language-models-are-few-shot-learners/)

#### InstructGPT / ChatGPT（2022）
真正关键不在“模型更大”，而在 **对齐 + 交互范式**。  
InstructGPT 证明更小但更对齐的模型可优于更大的原始模型；ChatGPT 则把这条技术路线变成大众产品和数据飞轮。  
资料参考：  
- [InstructGPT 相关资料](https://aievidencehub.org/lib/B6YSYRMK)

#### GPT-4（2023）
把“看起来聪明”推进到“足以触发企业采购、开发者生态和监管关注”的级别；同时开始明确多模态与长上下文。  
资料参考：  
- [GPT-4 官方技术报告](https://openai.com/is-IS/index/gpt-4-research/)

#### Function Calling（2023）
这一步常被低估。它没有像 GPT-4 那样轰动，但它把 LLM 从“文本生成器”变成“可被工程系统可靠编排的组件”。  
这是后来 Agent 框架爆发的重要接口层。  
资料参考：  
- [Function calling and other API updates](https://openai.com/index/function-calling-and-other-api-updates/)

#### GPT-4o（2024）
意义在于把文本、视觉、语音从“多模块拼装”推进到更一体化的实时交互系统；从产品体验上看，这是 ChatGPT 之后第二个真正重新定义用户预期的节点。  
资料参考：  
- [Hello GPT-4o](https://openai.com/index/hello-gpt-4o)

#### o1 / o3（2024–2025）
把行业竞争从“谁的 base model 更强”推进到“谁更会让模型思考、分配 test-time compute、联动工具”。  
这是今天前沿竞赛最核心的变化。  
资料参考：  
- [OpenAI o1](https://openai.com/index/introducing-openai-o1-preview/)  
- [o3 / o4-mini](https://openai.com/index/introducing-o3-and-o4-mini/)

### 相对同行的领先 / 跟进 / 差异化点

OpenAI 的长期领先点不是单个架构创新，而是 **把模型能力、对齐、API 工程、产品交互、数据回流整合成了闭环**。  
它不一定在每一条技术支线上都最早，但往往最早把一条路线做到“产业可执行”。对手很多技术可以追平单项 benchmark，但更难复制它的产品-研究反馈回路。

### 今天回看最有历史意义的节点

- 如果只选一个产业节点：**ChatGPT**
- 如果只选一个能力节点：**GPT-4**
- 如果只选一个当下范式节点：**o1**

前两者定义了 LLM 的第一波浪潮，后者定义了第二波 “reasoning era”。

---

## 2. Anthropic / Claude

### 总体路线

Anthropic 的路线不是“做另一个 ChatGPT”，而是从一开始就把 **对齐、安全、可控性、长上下文、可用性** 当成产品核心，再逐步把这些能力推向前沿。  
它先用 Constitutional AI / RLAIF 提出与 OpenAI 不同的对齐方法，然后用 Claude 2 的 100K context、Claude 2.1 的 200K、Claude 3 的视觉、Claude 3.5 Sonnet 的高性价比、Artifacts 和 Computer Use、Claude 3.7 的 hybrid reasoning，把“安全助手”推进成“高效知识工作搭档”。

资料参考：  
- [Constitutional AI](https://www.anthropic.com/news/constitutional-ai-harmlessness-from-ai-feedback)

### 代表性节点与判断

#### Constitutional AI（2022）
它不是产品节点，而是 Anthropic 最有思想史意义的节点。  
它提出：不仅可以用人工偏好，也可以用规则宪法和 AI feedback 来做对齐。  
资料参考：  
- [Constitutional AI](https://www.anthropic.com/news/constitutional-ai-harmlessness-from-ai-feedback)

#### Claude 2 / 2.1（2023）
最大的历史价值不是“更聪明”，而是让业界第一次认真看待 **长上下文** 会成为主赛道。  
资料参考：  
- [Claude 2](https://www.anthropic.com/news/claude-2)  
- [Claude 2.1](https://www.anthropic.com/index/claude-2-1)

#### Claude 3 / 3.5 Sonnet（2024）
Claude 3 让 Anthropic 全面进入前沿第一梯队；Claude 3.5 Sonnet 则把“高质量 + 更便宜更快”做成真正竞争力，Artifacts 还把交互从聊天扩展到协作工作区。  
资料参考：  
- [Claude 3 family](https://www.anthropic.com/news/claude-3-family)  
- [Claude 3.5 Sonnet](https://www.anthropic.com/news/claude-3-5-sonnet)

#### Computer Use / Claude 3.7 / Claude Code（2024–2025）
Anthropic 比很多人更早把 Agent 问题落到“能否在真实电脑环境闭环执行”上，而不是仅停留在函数调用 demo。  
资料参考：  
- [Computer Use 文档](https://docs.anthropic.com/en/docs/build-with-claude/computer-use)  
- [Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)

### 差异化点

Anthropic 的强项常常不是“第一个发某个能力”，而是把 **对齐、长上下文、开发体验、代码与 agent 可靠性** 稳定地组合在一起。  
它在“给专业用户一个可持续工作的模型”这件事上，影响力比大众声量更大。

### 最有历史意义的节点

- 思想史上：**Constitutional AI**
- 产品史上：**Claude 3.5 Sonnet**

前者定义 Anthropic，后者让它成为真正的头部竞争者。

---

## 3. Google / DeepMind

### 总体路线

Google 的 LLM 路线很特殊：它长期提供底层研究地基——Transformer、T5、FLAN、PaLM、Chinchilla、CoT/self-consistency——但在面向大众产品的节奏上并非最早。  
直到 Gemini 时代，Google 才把这些底层积累整合成“原生多模态 + 长上下文 + Agent 化 + TPU 全栈”的统一叙事。

资料参考：  
- [Transformer](https://research.google/pubs/attention-is-all-you-need/)

### 代表性节点与判断

#### FLAN（2021）
把 instruction tuning 做成系统研究，这对后来所有“助手化”路线都很关键。  
资料参考：  
- [FLAN](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)

#### Chinchilla（2022）
可能是 2022 年最被低估、但最改变训练共识的论文之一。  
它重写了“参数、数据、算力怎么配”的方法论。  
资料参考：  
- [Chinchilla](https://deepmind.google/discover/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)

#### Gemini 1.0（2023）
Google 正式用 Gemini 统一其前沿模型品牌和多模态路线。  
资料参考：  
- [Gemini 1.0](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/)

#### Gemini 1.5（2024）
真正重要的不是品牌，而是 **MoE + 1M context** 这组组合拳。  
它让“长上下文”从营销点变成架构与产品共同演进的对象。  
资料参考：  
- [Gemini 1.5](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)

#### Gemini 2.0 / 2.5（2024–2025）
Google 明确把“Agentic era”和“thinking model”写进官方叙事，并声称未来模型都将内建 reasoning。  
说明它已把 reasoning 视为默认层，而非独立型号的附加件。  
资料参考：  
- [Gemini 2.0](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/google-gemini-ai-update-december-2024/)  
- [Gemini 2.5](https://blog.google/technology/google-deepmind/gemini-model-thinking-updates-march-2025/)

### 相对同行的领先 / 跟进 / 差异化点

Google 的真正护城河在 **研究地基 + TPU/系统栈 + 多模态积累 + 生态接入**。  
它常常不是最先把东西做成现象级 consumer app，但经常是最先把某个技术问题变成标准研究问题的人。

### 最有历史意义的节点

- 从行业方法论看：**Chinchilla**
- 从产品能力看：**Gemini 1.5**
- 从当前阶段看：**Gemini 2.5**

---

## 4. Meta

### 总体路线

Meta 的核心路线不是追求第一时间做最强闭源助手，而是通过 Llama 系列把 **开源权重、商用可用性、开发者生态、成本效率** 做成战略主张，再把这些模型嵌回 Meta AI 产品。  
Llama 2、Llama 3、Llama 3.1 405B、Llama 4，构成了它对闭源路线的系统回应。

资料参考：  
- [Llama 2](https://about.fb.com/news/2023/07/llama-2/amp/)

### 代表性节点与判断

#### Llama 2（2023）
真正意义上把“商业可用开源大模型”推成 mainstream。  
资料参考：  
- [Llama 2](https://about.fb.com/news/2023/07/llama-2/amp/)

#### Llama 3（2024）
开源基础模型质量显著上升，并被 Meta AI 直接消费化。  
资料参考：  
- [Llama 3 / Meta AI](https://about.fb.com/news/2024/04/meta-ai-assistant-built-with-llama-3/)

#### Llama 3.1 405B（2024）
Meta 官方明确把它表述为首个 frontier-level open source AI model，这让“开源只能追尾”这件事第一次被广泛动摇。  
资料参考：  
- [Open Source AI is the Path Forward](https://about.fb.com/news/2024/07/open-source-ai-is-the-path-forward/)
  
### 历史地位判断

Meta 过去几年最大的历史作用，不是单点技术首创，而是 **重塑了闭源 / 开源竞争结构**。  
Llama 2 是结构性节点，Llama 3.1 405B 是叙事性节点。

---

## 5. DeepSeek

### 总体路线

DeepSeek 是这份名单里最像“工程与研究双重冲击波”的公司。  
它先用 DeepSeek-V2 证明 **MoE + MLA + 高效率** 可以打出非常高的成本性能比，再用 V3 把这一点放大到前沿级别，最后用 R1 把 **开源 reasoning** 推成全球焦点。  
与很多只讲“能打 benchmark”的模型不同，DeepSeek 的关键在于它公开了大量工程细节。

资料参考：  
- [DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)

### 代表性节点与判断

#### DeepSeek-V2（2024）
236B/21B active，MLA 大幅降低 KV cache 和推理成本，说明“更强”不一定靠更贵。  
资料参考：  
- [DeepSeek-V2](https://github.com/deepseek-ai/DeepSeek-V2)

#### DeepSeek-V3（2024）
671B/37B active、14.8T tokens、FP8、多 token prediction、2.788M H800 GPU hours，这些披露一起构成了“极致效率型前沿模型”的强证据。  
资料参考：  
- [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)

#### DeepSeek-R1（2025）
R1-Zero 用大规模 RL 直接起步，再到 R1 的冷启动+多阶段后训练，是开源领域第一次把 reasoning training 写得这么明白、做得这么有冲击力。  
资料参考：  
- [DeepSeek-R1](https://api-docs.deepseek.com/news/news250120)

### 差异化点

DeepSeek 的历史价值不只是“国产强模型”，而是它让行业重新评估：  
**前沿能力未必只能由极高封闭度、极高成本、极高 API 价格来交付。**  
这对全球定价、开源生态、模型压缩与蒸馏都有连锁影响。

### 最有历史意义的节点

- 产业冲击最大：**R1**
- 技术奠基最关键：**V2 / V3**

没有 V2 / V3 的效率路线，R1 不会有那么强的外溢效应。

---

## 6. 字节跳动 Seed

### 总体路线

字节的 Seed 路线更像“大厂产品化能力 + 研究组织逐步外显”。  
公开资料显示，它近两年在 **视觉语言、多模态交互、实时语音、推理模型** 上逐步建立主线，但相较 OpenAI / Anthropic / Google / DeepSeek，公开系统卡和训练细节仍偏少，因此结论需要更谨慎。

资料参考：  
- [Doubao VL](https://seed.bytedance.com/en/blog/the-doubao-visual-language-model-officially-released-with-general-model-capability-fully-comparable-to-gpt-4o)

### 代表性节点与判断

#### Doubao VL / Doubao 基座升级（2024）
说明字节已把视觉推理和综合能力提升放到核心位置。  
资料参考：  
- [Doubao VL](https://seed.bytedance.com/en/blog/the-doubao-visual-language-model-officially-released-with-general-model-capability-fully-comparable-to-gpt-4o)

#### 实时语音模型（2025）
端到端 speech-to-speech、低延迟，是其多模态产品化的重要信号。  
资料参考：  
- [实时语音模型](https://seed.bytedance.com/zh/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq)

#### Seed-Thinking-v1.5（2025）
200B/20B active、明确披露 RL reasoning、reward system 和推理成本，是字节进入 reasoning 主赛道的关键标志。  
资料参考：  
- [Seed-Thinking-v1.5](https://seed.bytedance.com/en/public_papers/seed-thinking-v1-5-advancing-superb-reasoning-models-with-reinforcement-learning)

#### Seed1.5-VL（2025）
说明字节不是只追 reasoning，也在同步做高性价比通用多模态。  
资料参考：  
- [Seed1.5-VL](https://seed.bytedance.com/blog/first-release-of-seed-vlm-tech-report-comprehensive-solutions-for-image-video-gui-and-game)

### 历史判断

Seed 目前最值得关注的不是单个 benchmark，而是它是否会像字节过去在推荐和短视频那样，把 **产品反馈、交互数据、多模态内容理解** 变成强飞轮。  
就公开证据看，**Seed-Thinking-v1.5** 是其历史上最需要认真看待的节点。

---

## 7. MiniMax

### 总体路线

MiniMax 的特点不是“最会做通用聊天”，而是在 **长上下文、注意力机制变体、视频 / 多模态、本地 / 高效推理** 上有较强工程与架构野心。  
它公开程度高于很多国内公司，但总体仍不如 DeepSeek 细。

资料参考：  
- [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)

### 代表性节点与判断

#### MiniMax-01（2025）
用 Lightning Attention 做行业级线性注意力开源模型，4M context，这代表它试图在注意力复杂度上走出与主流 Transformer 不同的路。  
资料参考：  
- [MiniMax-01](https://www.minimax.io/news/minimax-01-series-2)

#### MiniMax-M1（2025）
hybrid attention reasoning model，并明确披露 RL 算法与训练成本。这种工程透明度本身就是价值。  
资料参考：  
- [MiniMax-M1](https://www.minimax.io/news/minimaxm1)

#### Video-01（2024）
说明它并非只做文本，而是押注全模态。  
资料参考：  
- [Video-01](https://www.minimax.io/news/video-01)

### 历史判断

MiniMax 更像“技术路线探索型公司”。  
如果你关心的是 **注意力优化、超长上下文、reasoning 训练成本**，它值得长期跟踪；如果只关心通用助手市场份额，它的历史地位还不如 Meta / DeepSeek 明显。

---

## 8. Zhipu / 智谱

### 总体路线

智谱最重要的历史位置，在于它把 **GLM / GLM-130B / ChatGLM** 这一条线较早地放到了中国开发者和研究社区面前。  
后续 GLM-4、GLM-4-9B、GLM-4-Plus、AutoGLM、GLM-Zero Preview 说明它也在向多模态、Agent、reasoning 汇合，但技术披露整体偏薄。

资料参考：  
- [智谱 / Z.ai 时间线](https://z.ai/company)

### 代表性节点与判断

#### GLM（2021）
中国本土较早提出的替代式训练范式节点。  
资料参考：  
- [Z.ai 时间线](https://z.ai/company)

#### GLM-130B（2022）
本土开源大模型早期标志。  
资料参考：  
- [Z.ai 时间线](https://z.ai/company)

#### ChatGLM（2023）
从生态角度看比很多人低估得更重要，因为它降低了大量中文开发者入门门槛。  
资料参考：  
- [Z.ai 时间线](https://z.ai/company)

#### GLM-4 / GLM-4-9B / AutoGLM / GLM-Zero Preview（2024）
说明智谱也跟上了“多模态、agent、reasoning”三条主线，但公开证据不足以支持更激进的能力判断。  
资料参考：  
- [Z.ai 时间线](https://z.ai/company)

### 历史判断

智谱最有历史意义的不是某个单次发布，而是它在中文开发者生态里的“**可获得性节点**”角色。  
若只选一个节点，我会选 **ChatGLM**；若只看学术-工业过渡，则是 **GLM-130B**。

---

# 第四部分：技术主线提炼

## 1. 预训练规模化

- **开始变重要的阶段**：2020 年，因 scaling laws 和 GPT-3 真正变重要  
- **谁把它推到主舞台**：OpenAI、DeepMind  
- **代表模型 / 节点**：GPT-3、PaLM、Chinchilla、DeepSeek-V3  
- **今天是否仍重要**：仍然重要，但 **已不足以单独定义前沿**  
- **学习者应学到什么深度**：Transformer 训练、scaling laws、compute-optimal training、token budget 设计  

资料参考：  
- [Scaling Laws](https://openai.com/research/scaling-laws-for-neural-language-models)

## 2. 指令微调与对齐

- **开始变重要的阶段**：FLAN 与 InstructGPT 之后  
- **谁推动**：Google、OpenAI  
- **代表模型**：FLAN、InstructGPT、ChatGPT、Claude  
- **今天是否仍重要**：仍然是产品可用性的基础层  
- **学习深度**：SFT 数据构造、为什么“更对齐的小模型”能胜过“更大的原始模型”  

资料参考：  
- [FLAN](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)

## 3. RLHF / RLAIF / Constitutional AI

- **开始变重要的阶段**：2020–2022  
- **谁推动**：OpenAI、Anthropic  
- **代表模型 / 方法**：RLHF summarization、InstructGPT、Constitutional AI、Claude  
- **今天是否仍重要**：仍然重要，但已与 DPO、reasoning RL 融合  
- **学习深度**：reward model、PPO、DPO、AI feedback、规则宪法式对齐  

资料参考：  
- [Learning to summarize with human feedback](https://openai.com/index/learning-to-summarize-with-human-feedback/)  
- [Constitutional AI](https://www.anthropic.com/news/constitutional-ai-harmlessness-from-ai-feedback)

## 4. In-context learning 与 promptability

- **开始变重要的阶段**：GPT-3  
- **谁推动**：OpenAI、Google  
- **代表模型 / 方法**：GPT-3、CoT、自一致性  
- **今天是否仍重要**：仍重要，但已成为 reasoning / post-training 的前置层  
- **学习深度**：ICL 机制、prompt 模板、CoT、few-shot 数据设计  

资料参考：  
- [GPT-3](https://openai.com/index/language-models-are-few-shot-learners/)  
- [Chain-of-Thought](https://arxiv.gg/abs/2201.11903)

## 5. 长上下文

- **开始变重要的阶段**：2023（Claude 2 / 2.1），2024（Gemini 1.5）  
- **谁推动**：Anthropic、Google，后续 Qwen / MiniMax / Meta 等跟进  
- **代表模型**：Claude 2、Claude 2.1、Gemini 1.5、Qwen2.5-Turbo、MiniMax-01、Llama 4  
- **今天是否仍重要**：非常重要，但 **长上下文不等于有效记忆，不等于稳定推理**  
- **学习深度**：attention 复杂度、缓存、位置编码、检索/摘要/记忆分层  

资料参考：  
- [Claude 2](https://www.anthropic.com/news/claude-2)

## 6. 多模态

- **开始变重要的阶段**：GPT-4 图像输入、Gemini 原生多模态，2024 之后全面加速  
- **谁推动**：OpenAI、Google、Anthropic、字节等  
- **代表模型**：GPT-4、Gemini、GPT-4o、Claude 3、Seed1.5-VL  
- **今天是否仍重要**：已经成为基础能力层  
- **学习深度**：跨模态 tokenization、视觉编码、语音端到端、对齐与安全  

资料参考：  
- [GPT-4](https://openai.com/is-IS/index/gpt-4-research/)  
- [GPT-4o](https://openai.com/index/hello-gpt-4o)

## 7. 工具调用与 Agent 化

- **开始变重要的阶段**：ReAct / Toolformer 先给框架，OpenAI function calling 让其工程化  
- **谁推动**：OpenAI、Anthropic、Google  
- **代表模型 / 方法**：ReAct、Toolformer、Function Calling、Computer Use、o3  
- **今天是否仍重要**：极其重要  
- **学习深度**：函数调用协议、外部工具编排、环境反馈、prompt injection、防故障闭环  

资料参考：  
- [ReAct](https://arxiv.org/pdf/2210.03629)  
- [Function Calling](https://openai.com/index/function-calling-and-other-api-updates/)

## 8. 推理能力强化

- **开始变重要的阶段**：早期是 CoT，自 2024–2025 升级为 reasoning model / test-time compute  
- **谁推动**：OpenAI、Anthropic、Google、DeepSeek  
- **代表模型**：o1、Claude 3.7、Gemini 2.5、DeepSeek-R1  
- **今天是否仍重要**：是前沿主战场  
- **学习深度**：reasoning data、verifier、rollout、search、RL / post-training、测试时算力分配  

资料参考：  
- [o1](https://openai.com/index/introducing-openai-o1-preview/)

## 9. MoE 与高性价比路线

- **开始变重要的阶段**：2023 末开源 MoE，2024–2025 全面扩张  
- **谁推动**：Mistral、Google、DeepSeek、Meta、MiniMax、字节  
- **代表模型**：Mixtral、Gemini 1.5、DeepSeek-V2/V3、Llama 4、Seed-Thinking、MiniMax-M1  
- **今天是否仍重要**：非常重要，商业现实迫使能力和成本一起优化  
- **学习深度**：routing、active params、load balancing、MLA、linear / hybrid attention  

资料参考：  
- [Mixtral](https://mistral.ai/news/mixtral-of-experts)

## 10. 开源生态与闭源产品化分化

- **开始变重要的阶段**：Llama 2 之后  
- **谁推动**：Meta，以及大量开源社区与后续开源公司  
- **代表模型**：Llama 2/3.1、Mistral、Qwen、DeepSeek  
- **今天是否仍重要**：仍是行业结构主轴  
- **学习深度**：权重开放、许可协议、蒸馏、平台与生态位差异  

资料参考：  
- [Llama 2](https://about.fb.com/news/2023/07/llama-2/amp/)

## 11. 小模型高性能化 / 蒸馏 / 部署优化

- **开始变重要的阶段**：Mistral 7B、Gemini Nano 等之后  
- **谁推动**：Mistral、Google、Qwen、DeepSeek、OpenAI 等  
- **代表模型**：Mistral 7B、Gemini Nano、Qwen 小模型、DeepSeek distilled models、mini / nano 型产品  
- **今天是否仍重要**：对应用落地极关键  
- **学习深度**：蒸馏、量化、KV cache、吞吐 / 延迟、边缘部署  

资料参考：  
- [Gemini 官方介绍](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/)

## 12. 数据、评测、安全与对齐方法演进

- **开始变重要的阶段**：GPT-4 之后全面显性化  
- **谁推动**：OpenAI、Anthropic、Google 等  
- **代表节点**：RLHF、RLAIF、DPO、system cards、RSP、工具安全  
- **今天是否仍重要**：非常重要，而且越来越重要  
- **学习深度**：评测设计、reward hacking、系统卡、安全测试、可靠性分析  

资料参考：  
- [Anthropic 相关研究](https://www.anthropic.com/news/constitutional-ai-harmlessness-from-ai-feedback)

## 13. 其他关键技术点

包括但不限于：

- Mesh-TensorFlow / Pathways / TPUs
- FP8 训练
- 多 token prediction
- 结构化输出
- 实时语音交互

这些不是最显眼，但经常决定“能不能把前沿能力做成产品”。  
资料参考：  
- [Mesh TensorFlow](https://research.google/pubs/mesh-tensorflow-deep-learning-for-supercomputers/)

---

# 第五部分：行业演进的关键转折点

## 1. Transformer（2017）

它是整个现代 LLM 史的底板。  
真正的转折点不只是“准确率提高”，而是它把序列建模变成一种更易并行扩展的范式，为之后的规模化预训练打开了工程空间。  
没有 Transformer，就没有后来的 GPT、PaLM、Llama、Claude、Gemini。  
资料参考：  
- [Transformer](https://research.google/pubs/attention-is-all-you-need/)

## 2. Scaling Laws（2020）

这篇工作把“继续堆模型会不会有用”从直觉变成可拟合关系。  
它改变的共识是：能力增长不是随机奇迹，而是可以通过资源配置预期的。  
之后几乎所有大模型公司都在按它的精神组织训练预算。  
资料参考：  
- [Scaling Laws](https://openai.com/research/scaling-laws-for-neural-language-models)

## 3. GPT-3（2020）

GPT-3 是 LLM 作为独立赛道的真正起点。  
它让业内接受：**同一个大模型可以跨任务、跨格式、少样本工作**，从而把“做很多专用模型”转向“做一个强通用模型再提示 / 微调”。  
资料参考：  
- [GPT-3](https://openai.com/index/language-models-are-few-shot-learners/)

## 4. InstructGPT / FLAN（2021–2022）

这两个节点共同改变了一个关键共识：原始 next-token predictor 不会天然成为好助手，**指令化与对齐** 本身就是核心技术，不是产品包装。  
后来几乎所有主流模型都沿这条路走。  
资料参考：  
- [FLAN](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)

## 5. Chinchilla（2022）

Chinchilla 改写了“更大的参数量就更先进”的朴素信仰，把行业拉回“训练计算预算怎么最优使用”这个更现实的问题。  
后来包括 DeepSeek、MiniMax 等效率导向路线，都可以看作对这条思路的延伸。  
资料参考：  
- [Chinchilla](https://deepmind.google/discover/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)

## 6. ChatGPT（2022）

ChatGPT 是产业史上的最大转折点之一，但它的关键不在新架构，而在 **产品范式、交互体验、用户反馈、开发者生态、市场教育** 一次性同时爆发。  
它把 LLM 从圈内技术变成全球平台型产品。  
资料参考：  
- [ChatGPT](https://openai.com/da-DK/index/chatgpt/)

## 7. GPT-4（2023）

GPT-4 改变的是能力预期。  
它让行业第一次广泛相信：LLM 已经足以进入代码、知识工作、企业软件、教育等高价值场景，并引发监管、资本、算力、人才争夺的全面升级。  
资料参考：  
- [GPT-4](https://openai.com/is-IS/index/gpt-4-research/)

## 8. Llama 2（2023）

Llama 2 把“开源大模型能不能商用、能不能形成生态”这个问题做成了肯定回答。  
之后 Mistral、Qwen、DeepSeek 等开放生态的势能都因此被放大。  
资料参考：  
- [Llama 2](https://about.fb.com/news/2023/07/llama-2/amp/)

## 9. Gemini 1.5 / Claude 2–2.1（2023–2024）

这组节点把长上下文从边缘卖点推成主赛道。  
它改变的共识是：未来模型不是只靠更高 benchmark，而是要处理更长工作记忆、更复杂文档流、更真实的企业数据环境。  
资料参考：  
- [Claude 2](https://www.anthropic.com/news/claude-2)  
- [Gemini 1.5](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)

## 10. GPT-4o（2024）

GPT-4o 重新定义了多模态体验：不是“把视觉接上去”，而是让语音、图像、文本进入更低延迟、更统一的交互层。  
它把“实时多模态助手”从概念推进到产品体验。  
资料参考：  
- [GPT-4o](https://openai.com/index/hello-gpt-4o)

## 11. o1（2024）

o1 的转折意义在于：前沿竞争从“谁的 base model 更大更强”转向“谁能更有效地让模型推理”。  
这对评测、训练、产品、定价都带来了新分层。  
资料参考：  
- [o1](https://openai.com/index/introducing-openai-o1-preview/)

## 12. DeepSeek-R1（2025）

DeepSeek-R1 是开源阵营的关键转折点。  
它让 reasoning 不再只是闭源实验室的神秘资产，而是可以被更大范围复现、蒸馏、部署与研究的公开能力。  
它也迫使整个行业重新评估成本结构。  
资料参考：  
- [DeepSeek-R1](https://api-docs.deepseek.com/news/news250120)

---

# 第六部分：自主识别的“超级关键事件 / 模型 / 论文 / 产品节点”

## 1. Transformer（2017）

- **类型**：论文  
- **为什么重要**：提供了现代 LLM 的统一架构底座  
- **改变了什么**：把“可并行扩展的序列模型”变成主流  
- **因果链**：Transformer → GPT / T5 / BERT / PaLM / Llama / Gemini / Claude  
- **今天视角**：**历史性分水岭**  
- 资料参考：  
  - [Transformer](https://research.google/pubs/attention-is-all-you-need/)

## 2. Scaling Laws（2020）

- **类型**：训练方法 / 理论节点  
- **为什么重要**：让能力增长变得可规划  
- **改变了什么**：资源分配从拍脑袋变成近似工程学  
- **因果链**：Scaling Laws → GPT-3 / PaLM → Chinchilla → 更精细的 compute 优化  
- **今天视角**：**长期持续生效的底层变化**  
- 资料参考：  
  - [Scaling Laws](https://openai.com/research/scaling-laws-for-neural-language-models)

## 3. GPT-3（2020）

- **类型**：模型  
- **为什么重要**：把 few-shot / in-context learning 推成主流  
- **改变了什么**：通用 LM 开始替代大量专用 NLP 模型  
- **因果链**：GPT-3 → prompt engineering → CoT / self-consistency → agent prompting  
- **今天视角**：**历史性分水岭**  
- 资料参考：  
  - [GPT-3](https://openai.com/index/language-models-are-few-shot-learners/)

## 4. RLHF Summarization / InstructGPT（2020–2022）

- **类型**：训练方法 / 模型  
- **为什么重要**：证明“可用助手”是可以系统训练出来的  
- **改变了什么**：行业从纯预训练转向“预训练 + 对齐 + 后训练”  
- **因果链**：RLHF summarization → InstructGPT → ChatGPT → Claude / 大量后训练路线  
- **今天视角**：**长期持续生效的底层变化**  
- 资料参考：  
  - [RLHF summarization](https://openai.com/index/learning-to-summarize-with-human-feedback/)  
  - [InstructGPT](https://aievidencehub.org/lib/B6YSYRMK)

## 5. FLAN（2021）

- **类型**：训练方法 / 模型  
- **为什么重要**：把 instruction tuning 做成系统研究对象  
- **改变了什么**：强化了“任务多样性与指令格式本身就是能力来源”的共识  
- **因果链**：FLAN → Flan-T5 → 后续大规模 SFT / chat tuning  
- **今天视角**：**阶段性突破**  
- 资料参考：  
  - [FLAN](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)

## 6. Chinchilla（2022）

- **类型**：训练方法  
- **为什么重要**：重写 compute-optimal training  
- **改变了什么**：大模型公司更重视 token 数与数据质量  
- **因果链**：Chinchilla → 更高 token 训练 → DeepSeek-V3 等效率路线  
- **今天视角**：**长期持续生效的底层变化**  
- 资料参考：  
  - [Chinchilla](https://deepmind.google/discover/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)

## 7. ChatGPT（2022）

- **类型**：产品事件  
- **为什么重要**：把 LLM 变成大众产品与企业采购对象  
- **改变了什么**：行业资金、算力、人才、监管、产品都被重排  
- **因果链**：ChatGPT → Copilot / Claude / Gemini / Meta AI / AI 应用层爆发  
- **今天视角**：**历史性分水岭**  
- 资料参考：  
  - [ChatGPT](https://openai.com/da-DK/index/chatgpt/)

## 8. GPT-4（2023）

- **类型**：模型  
- **为什么重要**：把“好玩”推进到“可替代部分高价值知识工作”  
- **改变了什么**：企业开始认真部署，竞品进入全面军备赛  
- **因果链**：GPT-4 → function calling / tools / enterprise LLM → GPT-4o / o1  
- **今天视角**：**历史性分水岭**  
- 资料参考：  
  - [GPT-4](https://openai.com/is-IS/index/gpt-4-research/)

## 9. Function Calling + ReAct / Toolformer（2022–2023）

- **类型**：方法 / 产品接口  
- **为什么重要**：把 LLM 从语言接口推进成系统控制器  
- **改变了什么**：Agent 从论文概念变成可编排的软件架构  
- **因果链**：ReAct / Toolformer → OpenAI function calling → tool use / computer use / Operator  
- **今天视角**：**长期持续生效的底层变化**  
- 资料参考：  
  - [ReAct](https://arxiv.org/abs/2210.03629)  
  - [Toolformer](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d842425e4bf79ba039352da0f658a906-Abstract-Conference.html)

## 10. Llama 2（2023）

- **类型**：开源事件 / 模型  
- **为什么重要**：商业可用开源权重主流化  
- **改变了什么**：闭源厂商第一次遭遇结构性生态压力  
- **因果链**：Llama 2 → Mistral / Qwen / DeepSeek / GLM 开源活跃 → 405B 开源前沿叙事  
- **今天视角**：**历史性分水岭**  
- 资料参考：  
  - [Llama 2](https://about.fb.com/news/2023/07/llama-2/amp/)

## 11. Mixtral / 开源 MoE（2023）

- **类型**：模型 / 架构路线  
- **为什么重要**：证明稀疏化不只是实验室概念，可以成为开源主流  
- **改变了什么**：行业开始更系统地追求 active params 与总参数解耦  
- **因果链**：Mixtral → Gemini 1.5 / DeepSeek-V2/V3 / Llama 4 / Seed reasoning  
- **今天视角**：**阶段性突破**  
- 资料参考：  
  - [Mixtral](https://mistral.ai/news/mixtral-of-experts)

## 12. Gemini 1.5（2024）

- **类型**：模型  
- **为什么重要**：把 MoE 与 1M context 一次性推到中心  
- **改变了什么**：长上下文从“超大窗口”变成架构、产品和评测共同演进的问题  
- **因果链**：Gemini 1.5 → 长上下文军备竞赛 → 1M / 4M / 10M 叙事  
- **今天视角**：**阶段性突破**  
- 资料参考：  
  - [Gemini 1.5](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024/)

## 13. GPT-4o（2024）

- **类型**：模型 / 产品节点  
- **为什么重要**：实时一体化多模态体验的标志  
- **改变了什么**：用户开始把“能听会看会说”视为默认能力  
- **因果链**：GPT-4o → 实时语音助手竞赛 → omni / realtime 模型路线  
- **今天视角**：**阶段性突破**  
- 资料参考：  
  - [GPT-4o](https://openai.com/index/hello-gpt-4o)

## 14. Claude 3.5 Sonnet + Artifacts（2024）

- **类型**：模型 / 产品形态  
- **为什么重要**：第一次把“强模型 + 低成本 + 协作工作区”组合成明确优势  
- **改变了什么**：聊天界面开始向“工作台”过渡  
- **因果链**：Artifacts → 编码 / 文档 / 设计协作式 AI 产品  
- **今天视角**：**长期持续生效的底层变化**  
- 资料参考：  
  - [Claude 3.5 Sonnet](https://www.anthropic.com/news/claude-3-5-sonnet)

## 15. o1（2024）

- **类型**：模型 / 后训练范式  
- **为什么重要**：把 reasoning 明确为新主战场  
- **改变了什么**：比较维度从静态 benchmark 转向思考过程、测试时算力和工具联动  
- **因果链**：o1 → Claude 3.7 / Gemini 2.5 / DeepSeek-R1 / Seed-Thinking  
- **今天视角**：**历史性分水岭**  
- 资料参考：  
  - [o1](https://openai.com/index/introducing-openai-o1-preview/)

## 16. DeepSeek-V3 / R1（2024–2025）

- **类型**：模型 / 开源事件 / 训练方法  
- **为什么重要**：同时冲击了成本结构、开源能力边界和 reasoning 公开性  
- **改变了什么**：行业不得不重新评估“前沿能力一定很贵且高度封闭”的假设  
- **因果链**：V3 → R1 → 蒸馏 / 复制 / 开源 reasoning 全面扩散  
- **今天视角**：**历史性分水岭**  
- 资料参考：  
  - [DeepSeek-V3](https://github.com/deepseek-ai/DeepSeek-V3)  
  - [DeepSeek-R1](https://github.com/deepseek-ai/DeepSeek-R1)

---

# 第七部分：核心关键人物及其重要贡献

> 说明：这里不是“名人录”，而是“**思想源流地图**”。  
> 优先选择那些对范式、对齐、推理、多模态、开源生态、产品形态产生了持续影响的人。  
> 对某些公开输出很少的人，会直接说明。

## A. 基础范式与规模化

### 1. Ashish Vaswani
- **机构 / 阶段**：Google 系研究者；2017–至今  
- **最重要贡献**：Transformer 一作之一，是整个现代 LLM 架构的源头人物之一；后续继续做稀疏注意力相关工作  
- **代表节点**：*Attention Is All You Need*；Routing Transformer  
- **为什么值得关注**：想理解“为什么今天大模型长这样”，绕不开他  
- **公开渠道**：  
  - [Transformer 论文页](https://research.google/pubs/pub46201)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Ashish+Vaswani)

### 2. Noam Shazeer
- **机构 / 阶段**：Google → Gemini 共同负责人之一；2017–至今  
- **最重要贡献**：Transformer 共作者、Sparsely-Gated MoE 先驱、T5 与 Gemini 重要推动者  
- **代表节点**：Transformer、MoE、T5、Gemini  
- **为什么值得关注**：是“稀疏化、模型设计与前沿产品”之间少见的桥梁型人物  
- **公开渠道**：  
  - [个人主页](https://www.noamshazeer.com/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Noam+Shazeer)

### 3. Jeff Dean
- **机构 / 阶段**：Google 首席科学家；长期至今  
- **最重要贡献**：推动 Google Brain、Pathways、超大规模系统与研究基础设施，是 Google LLM 能力底层的组织与系统核心  
- **代表节点**：Google Brain、Pathways、PaLM / Gemini 背后的系统基础  
- **为什么值得关注**：代表“大模型不只是论文，也是系统工程”  
- **公开渠道**：  
  - [Google Research 页面](https://research.google/people/jeff)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Jeff+Dean)

### 4. Quoc V. Le
- **机构 / 阶段**：Google Research；2010s–至今  
- **最重要贡献**：T5 / LaMDA / PaLM 路线的重要人物之一，长期处在 Google 大模型研究主线中心  
- **代表节点**：LaMDA、PaLM、AlphaGeometry 等  
- **为什么值得关注**：想跟踪 Google 系模型路线，Quoc Le 是高密度入口  
- **公开渠道**：  
  - [Google Research 页面](https://research.google/people/quocle/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Quoc+Le)

### 5. Aakanksha Chowdhery
- **机构 / 阶段**：前 Google；PaLM / Gemini 核心推动者  
- **最重要贡献**：540B PaLM 技术负责人、Gemini 重要研究者，兼具模型、系统、推理、多模态的视角  
- **代表节点**：PaLM、Gemini、Pathways、PaLM-E  
- **为什么值得关注**：是少数能同时讲清楚“模型为什么强”和“系统为什么能训练出来”的人  
- **公开渠道**：  
  - [个人主页](https://www.achowdhery.com/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Aakanksha+Chowdhery)

### 6. Jason Wei
- **机构 / 阶段**：Google Brain → OpenAI；2021–至今  
- **最重要贡献**：CoT、instruction tuning、reasoning 与 agent 路线的代表人物之一；之后又进入 OpenAI reasoning 线  
- **代表节点**：Chain-of-Thought、Flan、OpenAI o1 贡献  
- **为什么值得关注**：几乎串起了“提示推理 → 指令化 → reasoning post-training”的整条线  
- **公开渠道**：  
  - [个人主页](https://www.jasonwei.net/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Jason+Wei)

## B. 对齐、RLHF 与后训练

### 7. Ilya Sutskever
- **机构 / 阶段**：OpenAI 共同创始人、前首席科学家；近年转向 SSI  
- **最重要贡献**：OpenAI 早期深度学习 scaling 与 GPT 主线的核心思想人物之一  
- **代表节点**：GPT 系列总体研究方向；o1 贡献名单亦列其名  
- **为什么值得关注**：代表“把深度学习规模化做到底”的思想源头  
- **公开渠道**：  
  - [X](https://x.com/ilyasut)  
  - [SSI](https://ssi.inc/)  
- **说明**：稳定的个人技术主页未找到

### 8. John Schulman
- **机构 / 阶段**：OpenAI 创始成员 → Anthropic → Thinking Machines  
- **最重要贡献**：PPO 共同作者、RLHF 关键人物；其主页明确写明他在 OpenAI 领导了 ChatGPT 的创建并共同领导了 2022–2024 的 post-training 团队  
- **代表节点**：PPO、RLHF、ChatGPT post-training  
- **为什么值得关注**：想理解“为什么后训练会成为前沿差异化中心”，他是关键入口  
- **公开渠道**：  
  - [个人主页](https://joschu.net/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=John+Schulman)

### 9. Long Ouyang
- **机构 / 阶段**：OpenAI；InstructGPT 代表作者  
- **最重要贡献**：InstructGPT 一作 / 关键作者之一，推动“更小但更对齐的模型更有用”成为行业共识  
- **代表节点**：InstructGPT  
- **为什么值得关注**：对应的是“从语言模型到助手模型”的转折点  
- **公开渠道**：  
  - [X](https://x.com/longouyang)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Long+Ouyang)  
- **说明**：未找到稳定个人主页

### 10. Paul Christiano
- **机构 / 阶段**：OpenAI 前对齐研究负责人之一；alignment 社区核心人物  
- **最重要贡献**：在 RLHF 早期思想与方法上影响极大；其关于人类反馈、监督与对齐的研究是后续 RLHF / RLAIF 的重要源流  
- **代表节点**：RLHF 思想源流、OpenAI 对齐研究传统  
- **为什么值得关注**：代表“为什么对齐问题不是事后补丁，而是系统设计的一部分”  
- **公开渠道**：  
  - [AI Alignment Forum 搜索](https://www.alignmentforum.org/search?query=Paul%20Christiano)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Paul+Christiano)

### 11. Dario Amodei
- **机构 / 阶段**：Anthropic 共同创始人；此前在 OpenAI  
- **最重要贡献**：公开资料显示，他在 OpenAI 参与并领导了 GPT-2 / GPT-3 与长期安全工作，后在 Anthropic 把“安全与前沿能力并进”做成公司路线  
- **代表节点**：GPT-2 / GPT-3、Anthropic 整体方向  
- **为什么值得关注**：是少数真正把“前沿模型能力”与“安全组织路线”同时做深的人  
- **公开渠道**：  
  - [Anthropic Research](https://www.anthropic.com/research)  
  - [Anthropic 官网](https://www.anthropic.com/)  
- **说明**：公开技术个人主页较少

### 12. Jared Kaplan
- **机构 / 阶段**：Anthropic 共同创始人 / CSO  
- **最重要贡献**：Scaling laws 代表人物之一；在 Anthropic 推动 Constitutional AI 与前沿模型研究  
- **代表节点**：Scaling laws、Constitutional AI、Anthropic 模型路线  
- **为什么值得关注**：是“规模律—模型行为—对齐方法”三者的桥梁人物  
- **公开渠道**：  
  - [Hertz 简介](https://www.hertzfoundation.org/people/jared-kaplan/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Jared+Kaplan)

### 13. Jan Leike
- **机构 / 阶段**：OpenAI → Anthropic Alignment Science  
- **最重要贡献**：参与过 InstructGPT、ChatGPT、GPT-4 alignment，也曾在 DeepMind 原型化 RLHF  
- **代表节点**：OpenAI superalignment / Anthropic alignment  
- **为什么值得关注**：若想跟踪“前沿实验室如何真正看待 alignment”，Jan 是高价值公开入口  
- **公开渠道**：  
  - [个人主页](https://jan.leike.name/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Jan+Leike)

### 14. Amanda Askell
- **机构 / 阶段**：Anthropic  
- **最重要贡献**：Constitutional AI / Claude character 路线关键人物；Anthropic 官方公开写明她是 Claude’s Constitution 的主要作者  
- **代表节点**：Constitutional AI、Claude’s Constitution  
- **为什么值得关注**：她连接了哲学、对齐、产品人格与行为规范设计  
- **公开渠道**：  
  - [个人主页](https://askell.io/)  
  - [Claude’s Constitution](https://www.anthropic.com/constitution)

## C. 推理、多模态、Agent 与产品化

### 15. Demis Hassabis
- **机构 / 阶段**：Google DeepMind CEO；长期至今  
- **最重要贡献**：把 DeepMind / Google Brain 系研究、系统、产品整合成 Gemini / agent / world model 叙事的关键组织者  
- **代表节点**：Google DeepMind 整合、Gemini 路线  
- **为什么值得关注**：对“AGI 路线、world models、agent”常有比产品发布更前瞻的公开表述  
- **公开渠道**：  
  - [Google DeepMind About](https://deepmind.google/about)  
  - [Google DeepMind 官方博客](https://deepmind.google/discover/blog/)

### 16. Noam Brown
- **机构 / 阶段**：OpenAI  
- **最重要贡献**：OpenAI 官方活动简介将其定位为多智能体推理的重要研究者；o1 贡献名单也将其列为 reasoning 重要贡献者  
- **代表节点**：OpenAI reasoning 路线  
- **为什么值得关注**：在 “search / planning / reasoning” 重新回到主舞台的当下，他的重要性在上升  
- **公开渠道**：  
  - [OpenAI Forum 简介页](https://forum.openai.com/public/videos/ai-economics-in-the-forum-2025)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Noam+Brown)

### 17. Chris Olah
- **机构 / 阶段**：OpenAI → Anthropic 联合创始人  
- **最重要贡献**：机制可解释性（mechanistic interpretability）领域最重要的公开传播与研究人物之一  
- **代表节点**：Distill、mechanistic interpretability、Anthropic interpretability 传统  
- **为什么值得关注**：如果不满足于“模型会做什么”，而想知道“模型内部如何形成电路”，Chris Olah 是必跟人物  
- **公开渠道**：  
  - [About / blog](https://colah.github.io/about.html)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Chris+Olah)

### 18. Jack Clark
- **机构 / 阶段**：Anthropic 联合创始人 / Head of Policy  
- **最重要贡献**：Import AI 长期是 AI 研究与产业最有价值的英文公开摘要之一；也是把技术、政策、产业三者串起来的重要解释者  
- **代表节点**：Anthropic 政策 / 公共解释层  
- **为什么值得关注**：如果想建立“研究—产业—监管”的判断框架，他的公开输出非常高价值  
- **公开渠道**：  
  - [Import AI / About](https://jack-clark.net/about/)

### 19. Yann LeCun
- **机构 / 阶段**：长期 Meta / FAIR 核心人物  
- **最重要贡献**：对开放研究、世界模型 / JEPA 路线、纯自回归 LLM 局限的批评影响很大；其观点经常代表与主流 scaling 叙事不同的另一极  
- **代表节点**：Meta FAIR 研究传统、JEPA / 世界模型讨论  
- **为什么值得关注**：即便不同意他，也很值得把他的观点作为“反主流检验器”  
- **争议点**：对当下 LLM 路线的批评常与行业主流落点不同；其直接参与 Llama 产品线的公开证据少于其思想影响  
- **公开渠道**：  
  - [个人主页](https://yann.lecun.org/)  
  - [主页镜像](https://yann.lecun.com/)

## D. 中国路线中的关键人物

### 20. 唐杰
- **机构 / 阶段**：清华 KEG / 智谱相关学术源流  
- **最重要贡献**：清华主页明确列出 GLM-130B、ChatGLM、CogView / CogVideo、CodeGeeX 等，是中国本土大模型与多模态路线的重要学术入口  
- **代表节点**：GLM-130B、ChatGLM  
- **为什么值得关注**：想理解中文大模型的学术-产业衔接，唐杰是高价值入口  
- **公开渠道**：  
  - [清华 KEG 主页](https://keg.cs.tsinghua.edu.cn/persons/jietang/)  
  - [Google Scholar 检索](https://scholar.google.com/scholar?q=Jie+Tang)

### 21. 梁文锋
- **机构 / 阶段**：DeepSeek 创始人 / CEO  
- **最重要贡献**：更像“研究组织路线的定义者”而非高频公开作者；DeepSeek 的 V2 / V3 / R1 所体现的 **极致效率、开源、reasoning disclosure**，是其组织路线的重要结果  
- **代表节点**：DeepSeek-V2、V3、R1  
- **为什么值得关注**：DeepSeek 证明了“低调、工程化、强公开”也能改写全球竞争  
- **公开渠道**：  
  - [DeepSeek 官网](https://www.deepseek.com/)  
  - [DeepSeek GitHub](https://github.com/deepseek-ai)  
  - [API Docs](https://api-docs.deepseek.com/)  
- **说明**：个人公开技术输出较少

### 22. 闫俊杰
- **机构 / 阶段**：MiniMax 创始人、CEO、CTO  
- **最重要贡献**：MiniMax 官方管理层页面显示他同时负责整体战略与 AI 研发，代表 MiniMax 在长上下文、注意力创新、多模态上的组织路线  
- **代表节点**：MiniMax-01、MiniMax-M1  
- **为什么值得关注**：如果关心中国厂商中“注意力机制与高效推理”的另一路径，他值得关注  
- **公开渠道**：  
  - [MiniMax 管理层页面](https://ir.minimax.io/corporate-information/management)  
  - [MiniMax News](https://www.minimax.io/news)

### 23. 额外建议：把“个人”与“机构研究页”一起跟踪

对 OpenAI、Anthropic、Google、Meta 这种大厂，真正重要的人物很多时候不会高频在社交媒体上写技术细节。  
长期来看，**个人主页 + Google Scholar + 机构研究博客 / 技术报告页** 比只盯 X 更可靠。  
这个规律对 Dario、Jared、Demis、许多中国团队负责人都成立。

## 小结表（简明对照）

| 人物 | 主要方向 | 代表贡献 | 最值得关注的链接 | 关注理由 |
|---|---|---|---|---|
| Ashish Vaswani | 架构底座 | Transformer | [论文页](https://research.google/pubs/pub46201) | 现代 LLM 源头人物 |
| Noam Shazeer | Transformer / MoE / Gemini | Transformer、MoE | [主页](https://www.noamshazeer.com/) | 稀疏化与前沿产品桥梁 |
| Jeff Dean | 系统与基础设施 | Google Brain / Pathways | [Google Research](https://research.google/people/jeff) | 理解“大模型为何能被训练出来” |
| Jason Wei | CoT / instruction / reasoning | CoT、Flan、o1 贡献 | [主页](https://www.jasonwei.net/) | 串起提示推理与 reasoning era |
| John Schulman | RLHF / post-training | PPO、ChatGPT post-training | [主页](https://joschu.net/) | 后训练时代核心人物 |
| Jan Leike | alignment | GPT-4 / ChatGPT alignment | [主页](https://jan.leike.name/) | 对齐路线高价值公开入口 |
| Amanda Askell | constitutional / character AI | Claude’s Constitution | [主页](https://askell.io/) | Anthropic 路线的思想核心 |
| Dario Amodei | 前沿 + 安全 | GPT-3、Anthropic 路线 | [Anthropic Research](https://www.anthropic.com/research) | 前沿模型与安全并进 |
| Demis Hassabis | 多模态 / agent / world models | Gemini 路线整合 | [Google DeepMind](https://deepmind.google/about) | 跟踪 Google 的长期方向 |
| Chris Olah | interpretability | mechanistic interpretability | [Blog](https://colah.github.io/about.html) | 理解模型内部机制 |
| Jack Clark | 技术-产业-政策 | Import AI | [Import AI](https://jack-clark.net/about/) | 建立行业判断框架 |
| 唐杰 | 中文大模型学术源流 | GLM / ChatGLM | [清华 KEG](https://keg.cs.tsinghua.edu.cn/persons/jietang/) | 中文生态关键入口 |
| 梁文锋 | 效率型开源路线 | DeepSeek V2 / V3 / R1 | [DeepSeek GitHub](https://github.com/deepseek-ai) | 观察开源 reasoning 冲击 |
| 闫俊杰 | 高效长上下文 / attention 创新 | MiniMax-01 / M1 | [MiniMax 管理层](https://ir.minimax.io/corporate-information/management) | 观察另一条中国技术路线 |

---

# 第八部分：面向学习者的“关键知识提炼”

## A. 必学核心

### 1. Transformer 与自注意力
- **对应历史**：2017 之后的一切  
- **为什么重要**：这是所有现代 LLM 的共同语法  
- **应学到的程度**：能看懂 attention、残差、位置编码、训练目标；不必一开始手推全部细节，但要能把它和 RNN / CNN 路线区分开  
- **推荐关键词**：Transformer, self-attention, positional encoding, decoder-only  
- 资料参考：  
  - [Transformer](https://research.google/pubs/attention-is-all-you-need/)

### 2. Scaling laws 与 compute-optimal training
- **对应历史**：GPT-3 → Chinchilla → DeepSeek-V3  
- **为什么重要**：它决定你是否理解“大模型为何强、为何贵、为何要省”  
- **应学到的程度**：理解参数、数据、算力之间的 trade-off  
- **推荐关键词**：scaling laws, Chinchilla, token budget, compute-optimal  
- 资料参考：  
  - [Scaling Laws](https://openai.com/research/scaling-laws-for-neural-language-models)

### 3. Instruction tuning / SFT / RLHF / RLAIF
- **对应历史**：FLAN、InstructGPT、ChatGPT、Constitutional AI  
- **为什么重要**：这是“原始 LM → 助手模型”的核心桥  
- **应学到的程度**：至少搞懂数据格式、reward model、PPO / DPO、AI feedback  
- **推荐关键词**：SFT, RLHF, RLAIF, DPO, preference modeling  
- 资料参考：  
  - [FLAN](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)

### 4. ICL / promptability / CoT
- **对应历史**：GPT-3、CoT、自一致性  
- **为什么重要**：这是 reasoning 时代之前最重要的“能力放大器”  
- **应学到的程度**：能设计少样本提示、理解 CoT 何时有用 / 何时失效  
- **推荐关键词**：few-shot, in-context learning, CoT, self-consistency  
- 资料参考：  
  - [GPT-3](https://openai.com/index/language-models-are-few-shot-learners/)

### 5. 评测、可靠性与安全
- **对应历史**：GPT-4 之后的部署现实  
- **为什么重要**：模型“会做题”不等于“可可靠部署”  
- **应学到的程度**：能区分 benchmark 提升、真实可靠性、分布外表现与安全控制  
- **推荐关键词**：evaluation, reliability, benchmark saturation, system card  
- 资料参考：  
  - [GPT-4](https://openai.com/is-IS/index/gpt-4-research/)

## B. 重要进阶

1. **长上下文与记忆机制**：理解 100K / 1M / 4M / 10M 的意义与局限  
   - [Claude 2.1](https://www.anthropic.com/index/claude-2-1)

2. **多模态统一建模**：从 GPT-4 到 GPT-4o、Gemini、Claude 3、Seed1.5-VL  
   - [GPT-4](https://openai.com/is-IS/index/gpt-4-research/)

3. **工具调用与 Agent 系统**：从 function calling 到 computer use / o3  
   - [Function Calling](https://openai.com/index/function-calling-and-other-api-updates/)

4. **推理训练与 test-time compute**：o1、Claude 3.7、Gemini 2.5、R1  
   - [o1](https://openai.com/index/introducing-openai-o1-preview/)

5. **MoE / MLA / 稀疏化 / 高效注意力**：Mixtral、Gemini 1.5、DeepSeek、MiniMax、Llama 4  
   - [Mixtral](https://mistral.ai/news/mixtral-of-experts)

6. **开源生态工程**：Llama、Mistral、Qwen、DeepSeek 的许可、蒸馏、部署与生态策略  
   - [Llama 2](https://about.fb.com/news/2023/07/llama-2/amp/)

## C. 可选专题

1. **机制可解释性（mechanistic interpretability）**  
   - [Chris Olah](https://colah.github.io/about.html)

2. **世界模型 / JEPA / embodied 路线**  
   - [Meta 相关研究方向](https://about.fb.com/news/2025/06/our-new-model-helps-ai-think-before-it-acts/)

3. **AI 经济学与推理定价**  
   - [ChatGPT Pro](https://openai.com/index/introducing-chatgpt-pro/)

4. **治理与责任扩展**  
   - [Anthropic 官网](https://www.anthropic.com/)

---

# 第九部分：快速学习大纲

## 阶段 1：建立基础框架

- **学习目标**：搞清楚 LLM 为什么会出现，以及为什么 Transformer 之后路线如此统一  
- **必看主题**：Transformer、GPT-3、scaling laws、T5 / FLAN、Chinchilla  
- **建议顺序**：Transformer → GPT-3 → scaling laws → Chinchilla → FLAN  
- **预期收获**：明白“规模、数据、提示、训练预算”四件事如何串起来  

资料参考：  
- [Transformer](https://research.google/pubs/attention-is-all-you-need/)

## 阶段 2：理解现代 LLM 崛起

- **学习目标**：理解“原始 LM 为什么要变成助手”  
- **必看主题**：InstructGPT、RLHF、Constitutional AI、ChatGPT、GPT-4  
- **建议顺序**：RLHF summarization → InstructGPT → Constitutional AI → ChatGPT → GPT-4  
- **预期收获**：知道产品可用性并不是自然涌现，而是后训练和对齐设计的结果  

资料参考：  
- [RLHF summarization](https://openai.com/index/learning-to-summarize-with-human-feedback/)

## 阶段 3：理解当前竞争焦点

- **学习目标**：把今天前沿竞争拆成几条真实主线  
- **必看主题**：长上下文、MoE、多模态、function calling、Agent、reasoning models、开源路线  
- **建议顺序**：Claude 2/2.1 与 Gemini 1.5 → GPT-4o / Claude 3.5 → Llama 2/3.1 / Mistral / Qwen / DeepSeek → o1 / R1 / Claude 3.7 / Gemini 2.5  
- **预期收获**：看懂为什么 2024–2025 的竞争从“更会聊天”变成“更会推理 + 更会调工具 + 更便宜”  

资料参考：  
- [Claude 2.1](https://www.anthropic.com/index/claude-2-1)

## 阶段 4：形成自己的判断框架

- **学习目标**：面对新模型发布时，不被营销牵着走  
- **必看主题**：看架构、看后训练、看工具链、看成本、看上下文有效性、看评测是否失真  
- **建议顺序**：先看技术报告，再看 API 能力，再看系统卡 / 安全，再看价格与部署，再看生态  
- **预期收获**：你能判断一个版本到底是“里程碑、转折点、过渡版，还是高热度但短命的热点”  

资料参考：  
- [GPT-4](https://openai.com/is-IS/index/gpt-4-research/)

## 2 周速读版

- 第 1–2 天：Transformer、GPT-3、scaling laws  
- 第 3–4 天：InstructGPT、FLAN、Constitutional AI、ChatGPT  
- 第 5–6 天：GPT-4、function calling、Llama 2  
- 第 7–8 天：Claude 2/2.1、Gemini 1.5、Mixtral  
- 第 9–10 天：GPT-4o、Claude 3.5、DeepSeek-V2/V3  
- 第 11–12 天：o1、R1、Claude 3.7、Gemini 2.5  
- 第 13–14 天：回看本报告第 4、5、10、11 部分，形成自己的判断框架  

## 8 周系统版

- **第 1 周**：Transformer、T5、GPT-3、scaling laws  
- **第 2 周**：FLAN、InstructGPT、RLHF、Constitutional AI  
- **第 3 周**：ChatGPT、GPT-4、function calling、ReAct / Toolformer  
- **第 4 周**：Llama 2、Mistral、Mixtral、Qwen、GLM / ChatGLM  
- **第 5 周**：Claude 2/3/3.5、Gemini 1.0/1.5、长上下文与多模态  
- **第 6 周**：GPT-4o、实时语音、多模态产品化、Agent 化  
- **第 7 周**：o1、R1、Claude 3.7、Gemini 2.5、Seed-Thinking、MiniMax-M1  
- **第 8 周**：做一张你自己的“新模型判断模板”：架构、后训练、工具、成本、生态、评测、可控性  

资料参考：  
- [T5](https://research.google/pubs/exploring-the-limits-of-transfer-learning-with-a-unified-text-to-text-transformer/)

---

# 第十部分：基于历史发展，判断当前 LLM 面临的最大问题

> 排序原则：把“会决定下一阶段竞争格局”的问题排在前面，而不是把所有热门议题平均用力。

## 1. 推理能力的真实性、泛化性与稳定性

1. **问题是什么**：模型在 AIME、GPQA、编程题上分数很高，不等于它在真实开放环境中稳定可靠地推理  
2. **为什么现在成为核心问题**：因为 o1、Claude 3.7、Gemini 2.5、R1 都把 reasoning 放到产品与研究中心，行业已经把“会不会想”当作最重要卖点  
3. **它如何一步步显现**：CoT / self-consistency 先用提示放大了推理；随后 reasoning model 把“想得更久”制度化；但与此同时，研究也指出更大、更可指令化的模型未必更可靠  
4. **行业尝试过哪些解法**：CoT、自一致性、verifier、reasoning RL、多阶段后训练  
5. **为什么还不够**：很多提升仍高度依赖题型、评测形式和测试时算力，而不是稳健泛化  
6. **如果解决会怎样改变竞争**：真正稳健的 reasoning 会把 AI 从“聪明助手”推向“可靠协作者”  
7. **学习者该补什么**：CoT、search、verifier、RL / post-training、benchmark design  

资料参考：  
- [o1](https://openai.com/index/introducing-openai-o1-preview/)  
- [Self-Consistency](https://research.google/pubs/self-consistency-improves-chain-of-thought-reasoning-in-language-models/)

## 2. 高质量数据与合成数据的边界

1. **问题是什么**：高质量人类数据有限，低质量合成数据会带来退化；但纯靠继续抓网页已经越来越难  
2. **为什么现在成为核心问题**：从 Chinchilla 到 DeepSeek-V3，大家都在吃更大的 token 预算；与此同时，行业重心明显转向后训练与推理增强，这本身就是“预训练红利边际下降”的信号  
3. **它如何显现**：2020–2022 主要靠规模化；2024–2025 则越来越强调 RL、合成轨迹、冷启动、distillation  
4. **行业解法**：更多 token、更高质量筛选、AI 生成数据、蒸馏、规则与 verifier 辅助  
5. **为什么还不够**：数据质量评估本身很难，合成数据容易形成回音室  
6. **如果解决会怎样改变竞争**：谁更会做数据工程，谁就更可能主导下一轮能力提升  
7. **学习者该补什么**：数据清洗、instruction data、synthetic data、distillation、数据评测  

资料参考：  
- [Chinchilla](https://deepmind.google/discover/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)  
- [Scaling Laws](https://openai.com/research/scaling-laws-for-neural-language-models)

## 3. Agent 的可靠性与执行闭环

1. **问题是什么**：模型会调用工具，不等于它能可靠完成真实任务  
2. **为什么现在成为核心问题**：OpenAI function calling、Anthropic computer use、Gemini 2.0 agentic era、o3 全工具推理，都把“能执行”推成核心卖点  
3. **它如何显现**：从 ReAct / Toolformer 的论文抽象，到函数调用，再到 GUI 操作和终端代理  
4. **行业解法**：更强工具协议、更严格结构化输出、环境反馈、代码执行器、浏览器代理  
5. **为什么还不够**：真实环境有脏状态、提示注入、权限风险、长链条误差累积  
6. **如果解决会怎样改变竞争**：Agent 将从“好看的 demo”变成真正的生产系统  
7. **学习者该补什么**：tool use、planning、state management、安全、验证与回滚  

资料参考：  
- [Function Calling](https://openai.com/index/function-calling-and-other-api-updates/)  
- [ReAct](https://arxiv.org/pdf/2210.03629)  
- [Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)

## 4. 长上下文并不等于有效记忆与有效推理

1. **问题是什么**：上下文窗口大，不代表模型真的能长期保持正确工作记忆  
2. **为什么现在成为核心问题**：100K、200K、1M、4M、10M 已经成为公开规格竞争点  
3. **它如何显现**：长上下文最初是读长文档，后来被寄希望于“像记忆一样工作”；但 reasoning models 的兴起恰恰说明上下文扩展本身不足以解决复杂推理  
4. **行业解法**：稀疏注意力、线性注意力、检索增强、分层摘要、external memory  
5. **为什么还不够**：存得下不等于找得到、用得对、推得稳  
6. **如果解决会怎样改变竞争**：长文档法律、科研、代码库、企业知识管理会得到真正质变  
7. **学习者该补什么**：attention 复杂度、retrieval、memory architectures、long-context eval  

资料参考：  
- [Claude 2.1](https://www.anthropic.com/index/claude-2-1)  
- [o1](https://openai.com/index/introducing-openai-o1-preview/)

## 5. 成本、延迟与商业化压力

1. **问题是什么**：训练贵、推理更贵，reasoning 还会进一步放大推理成本  
2. **为什么现在成为核心问题**：GPT-4o 公开强调更快、更便宜；DeepSeek-V2/V3 和 MiniMax-M1 则明确把“高性价比”写进技术叙事  
3. **它如何显现**：从 GPT-4 时代的高价 API，到 GPT-4o 的降价，再到 reasoning product 分层和各种 MoE / 蒸馏路线  
4. **行业解法**：MoE、量化、蒸馏、FP8、linear / hybrid attention、分级产品  
5. **为什么还不够**：需求增长常常比降本更快，尤其当模型从聊天进入持续 agent 执行时  
6. **如果解决会怎样改变竞争**：低成本高性能会极大削弱闭源护城河  
7. **学习者该补什么**：推理服务、吞吐、latency、KV cache、量化、成本模型  

资料参考：  
- [GPT-4o](https://openai.com/index/hello-gpt-4o)  
- [Mixtral](https://mistral.ai/news/mixtral-of-experts)

## 6. 评测体系失真与 benchmark 饱和

1. **问题是什么**：公开 benchmark 越来越容易被优化、针对、甚至“背熟”  
2. **为什么现在成为核心问题**：前沿实验室和开源社区都在用同一批榜单打仗，但这些榜单对真实部署并不总是有解释力  
3. **它如何显现**：一边是各种模型宣称夺榜，另一边是可靠性研究指出模型更大并不自动更稳  
4. **行业解法**：更动态的内部评测、真人偏好评测、领域特定 benchmark、agent benchmark  
5. **为什么还不够**：静态题库总会被学会，真实世界任务又太贵太慢  
6. **如果解决会怎样改变竞争**：谁能定义更好的 eval，谁就更能主导下一轮研究方向  
7. **学习者该补什么**：评测设计、数据泄漏、OOD、human eval、task-based eval  

资料参考：  
- [Gemini 2.5 thinking updates](https://blog.google/technology/google-deepmind/gemini-model-thinking-updates-march-2025/)

## 7. 多模态与工具化系统的安全、可控性与鲁棒性

1. **问题是什么**：当模型能看、能听、能点鼠标、能调工具，风险面远大于纯文本  
2. **为什么现在成为核心问题**：GPT-4o、Claude computer use、Gemini 2.0 agentic、实时语音模型都在扩大交互面  
3. **它如何显现**：从文本安全扩展到视觉误判、语音误触发、工具误执行、提示注入  
4. **行业解法**：system cards、responsible scaling policy、工具权限边界、拒答与风险过滤  
5. **为什么还不够**：越接近真实世界动作，单次失败代价越高  
6. **如果解决会怎样改变竞争**：企业将更愿意把模型放入核心流程  
7. **学习者该补什么**：对齐、安全测试、policy design、human-in-the-loop、sandboxing  

资料参考：  
- [GPT-4o](https://openai.com/index/hello-gpt-4o)  
- [Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)

---

# 第十一部分：基于历史演进，推演未来可能的发展路径

## 路径 1：推理将从“特种型号”变成“默认能力层”

1. **核心逻辑**：reasoning 不会长期只存在于 o 系列或 thinking 型号里，而会逐步内建到主力模型  
2. **为什么会出现**：OpenAI 已公开把无监督扩展与 reasoning 扩展视作两条轴；Google 明说 future models 都将内建 reasoning；Anthropic 做了 hybrid reasoning  
3. **历史前兆**：o1 → Claude 3.7 → Gemini 2.5  
4. **关键依赖**：更好的 reasoning data、verifier、test-time compute control  
5. **改变的竞争维度**：谁能更高效地产生“可用推理”，而不是仅堆更大 base model  
6. **更可能受益者**：OpenAI、Google、Anthropic、DeepSeek  
7. **成真信号**：更多主力模型把 reasoning 设为默认模式；价格不再按“是否 reasoning”分层，而按思考预算分层  
8. **证伪信号**：reasoning 模型长期只能在少数 benchmark 上有效，无法迁移到真实工作流  

资料参考：  
- [GPT-4.5](https://openai.com/index/introducing-gpt-4-5/)  
- [Gemini 2.5](https://blog.google/technology/google-deepmind/gemini-model-thinking-updates-march-2025/)

## 路径 2：Agent 会先在窄场景可靠化，再逐步扩展，而不是一夜通用化

1. **核心逻辑**：先把 coding、research、office automation 等高约束工作流做稳，再谈通用代理  
2. **为什么会出现**：目前最强证据都来自边界清晰的场景，如 Claude Code、o3 工具联动、Gemini 的 Deep Research / Jules / Mariner  
3. **历史前兆**：ReAct / Toolformer → function calling → computer use  
4. **关键依赖**：更稳的工具协议、状态管理、验证、权限控制  
5. **改变的竞争维度**：从“模型会不会说”转向“系统能否闭环执行”  
6. **受益者**：Anthropic、OpenAI、Google，以及垂直软件生态强的公司  
7. **成真信号**：企业开始把 agent 放进真实生产流程，而不是仅用于 demo  
8. **证伪信号**：prompt injection、误执行、长任务崩塌长期无法压住  

资料参考：  
- [Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)

## 路径 3：MoE / 稀疏化 / 蒸馏 / 高效注意力将持续重构性价比

1. **核心逻辑**：能力竞争最终会被成本约束重新洗牌  
2. **为什么会出现**：Gemini 1.5、Mixtral、DeepSeek-V2/V3、Llama 4、MiniMax-01/M1 都在证明稀疏化和注意力创新的现实价值  
3. **历史前兆**：Chinchilla 重新定义训练经济学，随后全行业开始公开强调效率  
4. **关键依赖**：更好的 routing、负载均衡、硬件适配、蒸馏与量化  
5. **改变的竞争维度**：不是“谁最强”，而是“谁以最低成本逼近最强”  
6. **受益者**：DeepSeek、Meta、Google、MiniMax，以及开源生态  
7. **成真信号**：更多模型公布 active params、推理成本、训练效率  
8. **证伪信号**：稀疏化在真实部署中因为复杂度和兼容性收益不足  

资料参考：  
- [Mixtral](https://mistral.ai/news/mixtral-of-experts)

## 路径 4：开源继续蚕食基础模型层，闭源保住产品与数据飞轮层

1. **核心逻辑**：开源很可能继续压缩“纯模型能力差距”，但闭源公司仍可通过产品整合、工具链、用户数据和安全流程维持优势  
2. **为什么会出现**：Llama 2/3.1、Mistral、Qwen、DeepSeek 已经证明开源能迅速跟进；而 OpenAI / Anthropic / Google 的优势越来越体现在产品闭环与工具生态  
3. **历史前兆**：Llama 2 → Mixtral / Qwen / DeepSeek → 开源 reasoning  
4. **关键依赖**：许可、部署便利性、蒸馏、生态服务商  
5. **改变的竞争维度**：基础模型可能更像基础设施层，产品闭环则更像应用护城河  
6. **受益者**：Meta、DeepSeek、Qwen、Mistral 与闭源头部平台都会各取所长  
7. **成真信号**：更多企业在内部部署开源基座，同时继续采购闭源 agent / SaaS 层能力  
8. **证伪信号**：闭源前沿能力持续拉大且无法被蒸馏或复制  

资料参考：  
- [Llama 2](https://about.fb.com/news/2023/07/llama-2/amp/)

## 路径 5：多模态将从“会看会听”走向“可操作世界模型”

1. **核心逻辑**：下一阶段多模态不只是理解图片语音，而是理解环境、动作后果与交互过程  
2. **为什么会出现**：GPT-4o 的实时交互、Project Astra、computer use、Meta 的 V-JEPA 2，都在朝“面向世界与行动”的方向移动  
3. **历史前兆**：从图像输入 → 实时语音 → 屏幕操作 → 世界模型  
4. **关键依赖**：感知-动作对齐、视频理解、时序建模、安全边界  
5. **改变的竞争维度**：谁更能把模型放进真实环境中稳定行动  
6. **受益者**：Google、OpenAI、Anthropic、Meta，以及做机器人 / 终端的生态  
7. **成真信号**：更多模型在实时、持续交互任务上提升明显  
8. **证伪信号**：多模态长期只停留在“解释图片”和“语音聊天”的浅层交互  

资料参考：  
- [GPT-4o](https://openai.com/index/hello-gpt-4o)

## 路径 6：数据工程、合成数据、后训练与评测会成为新的瓶颈工程

1. **核心逻辑**：随着 easy pretraining gains 递减，真正的差距会更多来自数据组织、后训练管线、评测与 verifier  
2. **为什么会出现**：R1 的冷启动+多阶段后训练、Seed-Thinking 的 reward system、Gemini 的 RL 技术更新都说明后训练已上升到核心地位  
3. **历史前兆**：InstructGPT → ChatGPT → o1 / R1 / Claude 3.7  
4. **关键依赖**：更高质量偏好数据、自动评测、可控合成数据、verifier  
5. **改变的竞争维度**：从“谁能训练大模型”转向“谁能持续迭代高质量后训练系统”  
6. **受益者**：数据飞轮强、产品触点多、工程组织强的公司  
7. **成真信号**：技术报告越来越强调 post-training，而不是仅强调参数量  
8. **证伪信号**：纯预训练再次带来远超后训练的质变  

资料参考：  
- [DeepSeek-R1 GitHub](https://github.com/deepseek-ai/DeepSeek-R1)

## 路径 7：个人化、本地化、小模型高性能化会形成独立分支

1. **核心逻辑**：不是所有应用都需要最大模型；很多高价值场景更需要便宜、快、可本地化、可定制  
2. **为什么会出现**：Gemini Nano、Mistral / Ministral、Qwen 小模型、DeepSeek distill、OpenAI nano / mini 都在指向这条线  
3. **历史前兆**：Mistral 7B 证明小模型也能很强  
4. **关键依赖**：蒸馏、量化、边缘推理、私有数据适配  
5. **改变的竞争维度**：谁能成为“默认本地 AI 操作系统”  
6. **受益者**：Meta、Qwen、Mistral、设备厂商、企业私有部署生态  
7. **成真信号**：更多 7B–20B 模型在垂直任务上替代大模型  
8. **证伪信号**：应用层始终只能接受云端最大模型  

资料参考：  
- [Gemini 官方介绍](https://blog.google/innovation-and-ai/technology/ai/google-gemini-ai/)

---

# 第十二部分：关键结论

1. **真正决定 LLM 历史地位的，不是版本号，而是范式变化。**
2. **Transformer 是底板，scaling laws 是路线图，GPT-3 是赛道成形点。**
3. **“原始语言模型”到“好用助手”的关键桥梁，不是参数，而是 instruction tuning 与对齐。**
4. **ChatGPT 的历史意义主要是产品范式与反馈飞轮，不是底层架构革命。**
5. **GPT-4 是能力边界节点，function calling 是工程化节点；后者常被低估。**
6. **长上下文的重要性是真实的，但“上下文更长”不等于“记忆更好、推理更稳”。**
7. **多模态不是附属能力，而是在 2024 之后成为前沿模型的默认层。**
8. **Agent 的真正门槛不是会调用工具，而是能否可靠闭环执行。**
9. **2024–2025 的最大变化，是竞争中心从“更强 base model”转向“更强 reasoning / post-training”。**
10. **MoE、MLA、线性 / 混合注意力不是边角优化，而是商业现实逼出的主路径。**
11. **Llama 2 把开源商用化推成结构性力量；DeepSeek-R1 把开源 reasoning 推成结构性力量。**
12. **Google 的最大历史价值，往往先体现在“定义问题”，再体现在“统一产品”。**
13. **Anthropic 最值得学习的，不只是模型能力，而是它把对齐、长上下文与开发体验做成同一条路线。**
14. **DeepSeek 的历史意义不止于“中国模型很强”，而在于它动摇了“前沿一定高度封闭且极贵”的假设。**
15. **当前最大问题不是“模型会不会更大”，而是推理是否真实、Agent 是否可靠、数据与评测是否健康。**
16. **未来 1–2 年最可能发生的事，是 reasoning 默认化、Agent 窄场景落地、性价比路线继续重构竞争。**
17. **对学习者而言，最值钱的能力不是背模型名，而是能把新发布映射到：架构、后训练、工具链、成本、评测、生态这六个维度。**
18. **真正高价值的学习顺序应该是：底层范式 → 助手化与对齐 → 长上下文 / 多模态 / 工具 → reasoning / post-training → 成本与评测。**

---

# 第十三部分：参考资料

> 下面优先列 **官方与长期稳定入口**。  
> 标注说明：  
> - **官方资料有限**：该公司公开技术细节较少  
> - **多来源交叉推断**：没有单一充分官方材料  
> - **行业常见说法但证据不足**：正文已尽量避免使用

## A. OpenAI

- [GPT-4](https://openai.com/research/gpt-4)
- [Introducing ChatGPT](https://openai.com/blog/chatgpt)
- [Function calling and other API updates](https://openai.com/index/function-calling-and-other-api-updates/)
- [Hello GPT-4o](https://openai.com/index/hello-gpt-4o/)
- [Introducing OpenAI o1](https://openai.com/index/introducing-openai-o1-preview/)
- [GPT-4.5](https://openai.com/index/introducing-gpt-4-5/)
- [Introducing GPT-4.1](https://openai.com/index/gpt-4-1/)
- [Introducing o3 and o4-mini](https://openai.com/index/introducing-o3-and-o4-mini/)
- [OpenAI o1 contributions](https://openai.com/zh-Hans-CN/openai-o1-contributions/)
- [Function calling guide](https://platform.openai.com/docs/guides/function-calling)

## B. Anthropic / Claude

- [Constitutional AI: Harmlessness from AI Feedback](https://www.anthropic.com/news/constitutional-ai-harmlessness-from-ai-feedback)
- [Training a Helpful and Harmless Assistant with RLHF](https://www.anthropic.com/research/training-a-helpful-and-harmless-assistant-with-reinforcement-learning-from-human-feedback)
- [Introducing Claude 2](https://www.anthropic.com/news/claude-2)
- [Introducing Claude 2.1](https://www.anthropic.com/news/claude-2-1)
- [The Claude 3 model family](https://www.anthropic.com/news/claude-3-family)
- [Introducing Claude 3.5 Sonnet](https://www.anthropic.com/news/claude-3-5-sonnet)
- [Tool use](https://www.anthropic.com/news/tool-use-ga)
- [Computer use docs](https://docs.anthropic.com/en/docs/agents-and-tools/computer-use)
- [Introducing Claude 3.7 Sonnet](https://www.anthropic.com/news/claude-3-7-sonnet)

## C. Google / DeepMind

- [Attention Is All You Need](https://research.google/pubs/pub46201)
- [T5](https://research.google/pubs/exploring-the-limits-of-transfer-learning-with-a-unified-text-to-text-transformer/)
- [FLAN](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)
- [PaLM](https://research.google/pubs/palm-scaling-language-modeling-with-pathways/)
- [Chinchilla / compute-optimal training](https://deepmind.google/discover/blog/an-empirical-analysis-of-compute-optimal-large-language-model-training/)
- [Gemini 1.0](https://blog.google/technology/ai/google-gemini-ai/)
- [Gemini 1.5](https://blog.google/technology/ai/google-gemini-next-generation-model-february-2024/)
- [Gemini 2.0](https://blog.google/technology/google-deepmind/google-gemini-ai-update-december-2024/)
- [Gemini 2.5](https://blog.google/technology/google-deepmind/gemini-model-thinking-updates-march-2025/)

## D. Meta

- [Llama 2](https://about.fb.com/news/2023/07/llama-2/)
- [Meta AI built with Llama 3](https://about.fb.com/news/2024/04/meta-ai-assistant-built-with-llama-3/)
- [Open Source AI is the Path Forward](https://about.fb.com/news/2024/07/open-source-ai-is-the-path-forward/)
- [Llama 4](https://about.fb.com/news/2025/04/introducing-llama-4/)
- [Meta AI app](https://about.fb.com/news/2025/04/introducing-the-meta-ai-app/)
- [V-JEPA 2](https://ai.meta.com/blog/v-jepa-2-world-model-benchmark/)

## E. DeepSeek

- [DeepSeek-V2 GitHub](https://github.com/deepseek-ai/DeepSeek-V2)
- [DeepSeek-V3 GitHub](https://github.com/deepseek-ai/DeepSeek-V3)
- [DeepSeek-R1 API Docs](https://api-docs.deepseek.com/news/news250120)
- [DeepSeek-R1 GitHub / technical report](https://github.com/deepseek-ai/DeepSeek-R1)
- [DeepSeek-VL2](https://github.com/deepseek-ai/DeepSeek-VL2)

## F. Seed（官方资料有限）

- [Seed-Thinking-v1.5](https://seed.bytedance.com/en/tech/seed-thinking-v1-5)
- [Seed team blog: Seed-Thinking-v1.5](https://team.doubao.com/en/special/seed_thinking)
- [Seed1.5-VL technical report](https://seed.bytedance.com/en/tech/seed1_5_vl)
- [Doubao Visual Language Model](https://team.doubao.com/en/special/doubao_vl_model)
- [Doubao real-time voice](https://team.doubao.com/en/special/realtime_voice)

## G. MiniMax（部分资料偏产品公告）

- [MiniMax-01](https://www.minimax.io/news/minimax-01)
- [MiniMax-M1](https://www.minimax.io/news/minimax-m1)
- [Video-01](https://www.minimax.io/news/video-01)
- [管理层页面](https://ir.minimax.io/corporate-information/management)

## H. Zhipu / 智谱（官方时间线价值高，但技术细节公开有限）

- [Z.ai / 智谱官方时间线](https://z.ai/about)
- [GLM-4 / GLM-4-9B / GLM-4-Plus / AutoGLM / GLM-Zero Preview 相关时间线](https://z.ai/about)

## I. 开源生态 / 其他重要节点

- [Mistral 7B](https://mistral.ai/news/announcing-mistral-7b/)
- [Mixtral 8x7B](https://mistral.ai/news/mixtral-of-experts/)
- [Qwen2](https://qwenlm.github.io/blog/qwen2/)
- [Qwen2.5](https://qwenlm.github.io/blog/qwen2.5/)
- [Qwen2.5-Turbo](https://qwenlm.github.io/blog/qwen2.5-turbo/)
- [Qwen2.5-VL](https://qwenlm.github.io/blog/qwen2.5-vl/)
- [Qwen2.5-Omni](https://qwenlm.github.io/blog/qwen2.5-omni/)
- [DPO（NeurIPS 2023）](https://proceedings.neurips.cc/paper_files/paper/2023/hash/hf32dc497a4b3eab53d7488f7e3a5f5e-Abstract-Conference.html)

## J. 核心论文 / 技术主线

- [Transformer](https://research.google/pubs/pub46201)
- [Scaling Laws for Neural Language Models](https://openai.com/research/scaling-laws-for-neural-language-models)
- [Language Models are Few-Shot Learners](https://openai.com/research/language-models-are-few-shot-learners)
- [T5](https://research.google/pubs/exploring-the-limits-of-transfer-learning-with-a-unified-text-to-text-transformer/)
- [FLAN](https://research.google/pubs/finetuned-language-models-are-zero-shot-learners/)
- [Self-Consistency Improves Chain of Thought Reasoning](https://research.google/pubs/self-consistency-improves-chain-of-thought-reasoning-in-language-models/)
- [ReAct](https://arxiv.org/abs/2210.03629)
- [Toolformer](https://proceedings.neurips.cc/paper_files/paper/2023/hash/d842425e4bf79ba039352da0f658a906-Abstract-Conference.html)

## K. 核心人物入口

- [Noam Shazeer](https://www.noamshazeer.com/)
- [Jeff Dean](https://research.google/people/jeff)
- [Quoc Le](https://research.google/people/quocle/)
- [Aakanksha Chowdhery](https://www.achowdhery.com/)
- [Jason Wei](https://www.jasonwei.net/)
- [John Schulman](https://joschu.net/)
- [Jan Leike](https://jan.leike.name/)
- [Amanda Askell](https://askell.io/)
- [Chris Olah](https://colah.github.io/about.html)
- [Jack Clark / Import AI](https://jack-clark.net/about/)
- [Yann LeCun](https://yann.lecun.org/)
- [唐杰（清华 KEG）](https://keg.cs.tsinghua.edu.cn/persons/jietang/)
- [DeepSeek GitHub](https://github.com/deepseek-ai)
- [MiniMax 管理层](https://ir.minimax.io/corporate-information/management)

---

# 附：后续维护建议

如果你打算长期维护这份文件，推荐在后续版本中保留以下更新机制：

1. 每个季度只补一个“真正关键节点”，避免表格失控  
2. 对每个节点固定维护四个字段：**时间、改动、资料、影响**  
3. 把“厂商更新”和“技术主线更新”分开维护  
4. 每半年回看一次“哪些节点被高估 / 被低估”  
5. 给新模型统一套用判断模板：  
   - 架构有无实质变化  
   - 后训练有无新范式  
   - 是否推动新产品形态  
   - 是否改变成本结构  
   - 是否影响开源 / 闭源格局  
   - 是否真的改变行业共识  
