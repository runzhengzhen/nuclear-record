# 🚀 Get started with an agent

[简体中文](getting-started-with-ai.md) · **English**

Give the project link to an agent that can read web pages or local files, such as Codex or WorkBuddy. Copy this prompt:

```text
I'd like to use Nuclear Record: https://github.com/runzhengzhen/nuclear-record . Please read README.en.md and guide me through a task in English. I don't know how to code, so teach me one step at a time and handle any setup or operations you can do for me.
```

Start with one small task: trace a claim to its source, revise a paragraph using comments, or make your first chart from fictional data. You do not need to learn Git, the command line or skill installation first.

## 🤝 Guidance for agents

1. Start with the user's immediate task. If the goal is clear, act on it. Otherwise, ask only for the most important missing detail.
2. Request only the material needed for the next step. Produce something the user can check before moving on.
3. Download, configure or run tools within the permissions already granted. When the user must act, explain exactly where and what to do.
4. Explain through the result: why this step matters, what to look at and what the user could ask next. Avoid opening with jargon or a long installation checklist.
5. Check claims against original sources, preserve original drafts and verify chart data. State missing permissions or material honestly; do not claim unfinished work is complete.
6. Introduce current drafts, branches and pull requests when collaboration becomes relevant. Help the user learn to work with AI by completing real tasks together.

Work in the user's preferred language. Most detailed guides and templates are currently in Chinese: translate and explain relevant passages as needed. Keep literal command names, file paths, CSV headers and required category labels unchanged unless the tool explicitly supports alternatives.

For charts, start with [SVG and local image composition](svg-and-code-charts.md); Adobe is not required. Consult the [CLI guide](../docs/cli.en.md) when a specific tool is needed.
