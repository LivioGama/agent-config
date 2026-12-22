# 🤖 Agent Config

> **Canonical AI agent conventions for consistent, high-quality coding across all tools**

Centralized rule system for Codex, Claude Code, Devin, Cursor, and 30+ AI tools. Single source of truth, per-tool config generation, automatic sync.

## ✨ Features

🎯 **Single source** — Edit once in `~/.agent-config/rules/`, regenerate everywhere
⚡ **30+ tools** — Codex, Claude Code, Devin, Cursor, Copilot, Goose, Cline, Kilo, Roo, Warp, Zed  
🔄 **Skills sync** — Canonical `~/.agent-config/skills/` fans out to all tools
🔗 **Deeplinks** — Cross-platform `agent-config://` URLs install rules instantly  
🛡️ **Safety** — ANTHROPIC_API_KEY ban, stable macOS signing, infra patterns  

## 🔧 Installation

**Homebrew:**
```bash
brew install liviogama/tap/agent-config
```

Then use:
```bash
agent-config --help
agent-config build
agent-config install-handler
```

**One-line install (registers handler & clones repo):**
```bash
curl -fsSL https://raw.githubusercontent.com/LivioGama/agent-config/main/install.sh | bash
```

**Install Global Content Policy:**
*(Once the handler is installed, click this button to register the policy globally)*

<a href="https://LivioGama.github.io/agent-config/redirect.html?path=rules/global-content-workflow.md"><img src="assets/install-badge.jpg" height="40" alt="Install Global Content Policy" /></a>

**Install MCP Finder Skill:**
*(Search the official MCP registry — prioritizes OAuth over API keys)*

<a href="https://liviogama.github.io/agent-config/redirect.html?url=https://raw.githubusercontent.com/LivioGama/agent-config/main/.agent-config/skills/mcp-finder/SKILL.md"><img src="assets/install-badge-small.jpg" alt="Install mcp-finder skill" height="40" /></a>

**Install Scaffold Skill:**
*(Scaffold new agent-config repos with badges, README, LICENSE — no copying needed)*

<a href="https://liviogama.github.io/agent-config/redirect.html?url=https://raw.githubusercontent.com/LivioGama/agent-config/main/.agent-config/skills/agent-config-scaffold/SKILL.md"><img src="assets/install-badge-small.jpg" alt="Install agent-config-scaffold skill" height="40" /></a>

**Scaffold a new repo (CLI):**
```bash
# Clone agent-config, then:
./scaffold-agent-config skill "my-skill" "Does awesome things with AI agents"
./scaffold-agent-config rule "no-console-log" "Ban console.log in production"
./scaffold-agent-config mcp "my-api" "Connect agents to my API"
./scaffold-agent-config infra "my-infra" "Shell shim + hook for my tool"
```
Creates a new GitHub repo with README + badges + LICENSE + correct directory structure.

**Manual install:**
```bash
git clone https://github.com/LivioGama/agent-config.git
cd agent-config
./build.sh
```

Deploys to `~/.claude/`, `~/.codex/`, `~/.devin/`, `~/.cursor/`, `~/.gemini/`.

## 🚀 Quick Start

**Add a rule:**
```bash
vim ~/.agent-config/rules/my-rule.md
build-agent-config          # Homebrew: agent-config build
```

**Install via deeplink:**
```bash
# Install handler first (macOS/Linux/Windows - see docs/deeplink.md)
open 'agent-config://https://raw.githubusercontent.com/user/repo/main/rule.md'
```

**Use in project:**
```bash
cp -r ~/.agent-config ./my-project/.agent-config
cp ~/.agent-config/AGENTS.md ./my-project/AGENTS.md
```

## 📖 Documentation

- [Usage Examples](docs/usage.md) — Adding rules, tool-specific rules, skills
- [Deeplink Handler](docs/deeplink.md) — Installation and testing per platform
- [Deeplink Badges](docs/deeplink-badges.md) — Add install badges to your README
- [Platform Support](docs/platform-support.md) — macOS, Linux, Windows details
- [Safety Features](docs/safety.md) — Security guards and patterns
- [Design Philosophy](docs/design-philosophy.md) — Architecture principles

## 🤝 Contributing

1. Add rule → `~/.agent-config/rules/your-rule.md`
2. Run `build-agent-config` (Homebrew: `agent-config build`) to deploy
3. Personal rules stay in `~/.agent-config`; send tooling changes here as a pull request

## 📝 License

MIT

---

Made with ❤️ for developers building with AI agents

[⭐ Star](https://github.com/LivioGama/agent-config) if this helps!
