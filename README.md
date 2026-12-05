<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/header-dark.svg" />
  <img src="./assets/generated/header-light.svg" width="100%" alt="xuilen — 把想法做成工具，把改进带回开源。" />
</picture>

<br />

<a href="https://xuilen.github.io/multiwork/"><img src="https://img.shields.io/badge/multiwork-主页-D9703F?style=flat-square&labelColor=17323F" alt="multiwork 主页" /></a>
<a href="https://xuilen.github.io/OpenDot/"><img src="https://img.shields.io/badge/OpenDot-主页-4F8A7C?style=flat-square&labelColor=17323F" alt="OpenDot 主页" /></a>
<a href="https://github.com/search?q=is%3Apr+author%3Axuilen+is%3Amerged+-user%3Axuilen&type=pullrequests"><img src="https://img.shields.io/badge/开源贡献-已合并_PR-C9A04E?style=flat-square&labelColor=17323F" alt="已合并的开源贡献" /></a>
<a href="mailto:huixie179@gmail.com"><img src="https://img.shields.io/badge/Email-联系我-6A7A80?style=flat-square&labelColor=17323F&logo=gmail&logoColor=white" alt="Email" /></a>

</div>

<br />

### 👋 关于我

你好，我是 **xuilen**，一名个人开发者。我喜欢把日常工作和创作里冒出来的想法，做成真正能用的工具。

```ts
const xuilen = {
  building:  ["多 Agent 工作台", "个人 AI 助手", "AI 创作工具"],
  exploring: ["Agent Runtime", "Harness 工程", "工作区记忆", "MCP", "RAG", "语音合成"],
  habit:     "在自己的仓库里打磨产品，再把发现的问题修好、提交回上游",
};
```

<br />

### 🧩 正在打磨的作品

<p align="center">
  <a href="https://github.com/xuilen/multiwork"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/card-multiwork-dark.svg" /><img src="./assets/generated/card-multiwork-light.svg" width="49%" alt="multiwork — 一个本地工作台，放下多个 AI Agent" /></picture></a>
  <a href="https://github.com/xuilen/OpenDot"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/card-opendot-dark.svg" /><img src="./assets/generated/card-opendot-light.svg" width="49%" alt="OpenDot — 能对话，也能持续接受委托的助手" /></picture></a>
  <a href="https://github.com/xuilen/scenecraft"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/card-scenecraft-dark.svg" /><img src="./assets/generated/card-scenecraft-light.svg" width="49%" alt="一幕成戏 SceneCraft — 从一句话点子，到一场可打磨的戏" /></picture></a>
  <a href="https://github.com/xuilen/Multi-speaker-speech-synthesis"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/generated/card-multi-speaker-speech-synthesis-dark.svg" /><img src="./assets/generated/card-multi-speaker-speech-synthesis-light.svg" width="49%" alt="多角色有声书工坊 — 让小说里的每个角色，有自己的声音" /></picture></a>
</p>

<br />

### 🔧 开源足迹

我从具体问题入手参与上游维护：参数边界、跨平台测试、界面生命周期、兼容性和文档一致性。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/stats-dark.svg" />
    <img src="./assets/generated/stats-light.svg" width="100%" alt="开源足迹统计" />
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/generated/upstream-dark.svg" />
    <img src="./assets/generated/upstream-light.svg" width="100%" alt="参与过的上游开源项目" />
  </picture>
</p>

<!-- FOOTPRINT:START -->
| 项目 | 已合并的改进 | PR | 合并日期 |
| :--- | :--- | :--- | :--- |
| **livekit/agents** | fix(aws): close input_stream when Transcribe stream setup fails | [#8629](https://github.com/livekit/agents/pull/8629) | 2026-12-01 |
| **OHF-Voice/piper1-gpl** | Return canonical voice names from HTTP downloads | [#358](https://github.com/OHF-Voice/piper1-gpl/pull/358) | 2026-11-19 |
| **OHF-Voice/piper1-gpl** | fix(http): preserve full voice names in API responses | [#334](https://github.com/OHF-Voice/piper1-gpl/pull/334) | 2026-11-19 |
| **bytedance/deer-flow** | fix(serply): delegate max_results coercion to shared owner (#7869) | [#7872](https://github.com/bytedance/deer-flow/pull/7872) | 2026-11-10 |
| **bytedance/deer-flow** | docs(readme-zh): sync website case studies, infoquest timeouts, browserless captures and fix sister projects toc link | [#6947](https://github.com/bytedance/deer-flow/pull/6947) | 2026-10-19 |
| **helsome/folio** | fix(ui): 卸载流式 Markdown 测试根节点并防护定时器回调 | [#323](https://github.com/helsome/folio/pull/323) | 2026-10-18 |
| **bytedance/deer-flow** | test(backend): preserve LF endings in read_file fixtures on Windows (#6438) | [#6949](https://github.com/bytedance/deer-flow/pull/6949) | 2026-10-16 |

<details>
<summary><b>正在审核中的 70 个 PR</b>（点击展开）</summary>
<br />

- **strands-agents/harness-sdk** · [fix(mcp): handle TypeScript SDK -32001 session-not-found code in auto_reconnect](https://github.com/strands-agents/harness-sdk/pull/6732)
- **pipecat-ai/pipecat** · [fix(turns): re-arm UserIdleController after silent function call results](https://github.com/pipecat-ai/pipecat/pull/7138)
- **strands-agents/harness-sdk** · [fix(mcp): place OpenTelemetry trace context in params._meta instead of arguments](https://github.com/strands-agents/harness-sdk/pull/6692)
- **strands-agents/harness-sdk** · [docs(context-management): use block_threshold and context_utilization…](https://github.com/strands-agents/harness-sdk/pull/6673)
- **pipecat-ai/pipecat** · [fix(websocket): upmix mono PCM to stereo when audio_out_channels=2](https://github.com/pipecat-ai/pipecat/pull/7087)
- **strands-agents/harness-sdk** · [feat(harness-ts): map Amazon and Mistral Bedrock families to small we…](https://github.com/strands-agents/harness-sdk/pull/6666)
- **pipecat-ai/pipecat** · [feat(gemini-live): expose activity_handling in GeminiLiveLLMService.Settings](https://github.com/pipecat-ai/pipecat/pull/7068)
- **MoonshotAI/kimi-code** · [fix(core): merge split unnamed functionCall fragments in Google GenAI decoder](https://github.com/MoonshotAI/kimi-code/pull/5757)
- **MoonshotAI/kimi-code** · [feat(acp-server): advertise regional login options in authMethods](https://github.com/MoonshotAI/kimi-code/pull/5756)
- **MoonshotAI/kimi-code** · [fix(kap-server): allow bracketed IPv6 literal Host headers in host check](https://github.com/MoonshotAI/kimi-code/pull/5755)
- **strands-agents/harness-sdk** · [fix(guardrails): redact contiguous trailing user-role messages on inp…](https://github.com/strands-agents/harness-sdk/pull/6637)
- **MoonshotAI/kimi-code** · [fix(agent-core-v2): cascade TaskStop and timeout to active child tasks of subagents](https://github.com/MoonshotAI/kimi-code/pull/5728)
- …以及另外 58 个，[查看全部](https://github.com/search?q=is%3Apr+author%3Axuilen+is%3Aopen+-user%3Axuilen&type=pullrequests)

</details>
<!-- FOOTPRINT:END -->

<sub>以上数据由 <a href="./.github/workflows/profile.yml">GitHub Actions</a> 每天从 GitHub API 自动生成。</sub>

<br />

### 🛠️ 常用技术

<p align="center">
  <img src="https://skillicons.dev/icons?i=ts,js,python,react,nextjs,vue,nodejs,electron,sqlite,docker,git,linux&perline=12" alt="TypeScript, JavaScript, Python, React, Next.js, Vue, Node.js, Electron, SQLite, Docker, Git, Linux" />
</p>

<br />

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/xuilen/xuilen/output/snake-dark.svg" />
    <img src="https://raw.githubusercontent.com/xuilen/xuilen/output/snake-light.svg" width="100%" alt="贡献图上的小蛇" />
  </picture>
</p>

<p align="center">
  欢迎试用、提 Issue，或者一起把工具打磨得更好。<br />
  <sub>Build something useful. Keep making it better.</sub>
</p>
