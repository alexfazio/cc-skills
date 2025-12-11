# cc-skills

A collection of custom skills for [Claude Code](https://docs.anthropic.com/en/docs/claude-code), Anthropic's agentic coding tool.

## What are Skills?

Skills are folders of instructions, scripts, and resources that Claude loads dynamically to improve performance on specialized tasks. They teach Claude how to complete specific tasks in a repeatable way.

For more information, see:
- [What are skills?](https://support.anthropic.com/en/articles/12512176-what-are-skills)
- [Using skills in Claude](https://support.anthropic.com/en/articles/12512180-using-skills-in-claude)
- [Creating custom skills](https://support.anthropic.com/en/articles/12512198-creating-custom-skills)

## Installation

### Option 1: Install as Plugin Marketplace (Recommended)

Add this repository as a Claude Code plugin marketplace:

```bash
/plugin marketplace add alexfazio/cc-skills
```

Then browse and install individual skills:

```bash
/plugin install
```

### Option 2: Manual Installation

Copy individual skill folders to your Claude Code skills directory:

```bash
cp -R skills/aerospace-config ~/.claude/skills/
```

## Available Skills

| Skill | Description |
|-------|-------------|
| [aerospace-config](skills/aerospace-config/) | Complete AeroSpace tiling window manager configuration assistant for macOS. Handles keybindings, workspace management, window rules, layouts, and debugging. |
| [algorithmic-art](skills/algorithmic-art/) | Create algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Generates original generative art, flow fields, and particle systems. |
| [article-writer](skills/article-writer/) | Edit and refine blog articles and technical posts with a conversational, direct style. Includes automated style checking and strict guidelines. |
| [cc-trace](skills/cc-trace/) | Interactive assistant for intercepting and analyzing Claude Code API requests using mitmproxy. *(Git submodule - see [alexfazio/cc-trace](https://github.com/alexfazio/cc-trace))* |
| [skill-creator](skills/skill-creator/) | Guide for creating effective skills. Use when building new skills or updating existing ones. |
| [vim-ai-config](skills/vim-ai-config/) | Manage vim-ai plugin configuration including .vimrc settings, custom roles, API keys, and model configurations. |
| [wezterm-config](skills/wezterm-config/) | Complete WezTerm terminal emulator configuration assistant. Handles appearance, fonts, keybindings, SSH domains, multiplexing, and Lua scripting. |

## Skill Structure

Each skill follows this structure:

```
skill-name/
├── SKILL.md              # Required: Instructions and metadata
├── scripts/              # Optional: Executable code
├── references/           # Optional: Documentation loaded as needed
└── assets/               # Optional: Templates, images, etc.
```

## Related Projects

- **[cc-trace](https://github.com/alexfazio/cc-trace)** - Claude Code API request interception and analysis tool (included as submodule)

## Contributing

Contributions welcome! To add a new skill:

1. Create a new folder in `skills/`
2. Add a `SKILL.md` with proper YAML frontmatter
3. Include any scripts, references, or assets
4. Submit a pull request

## License

Individual skills may have their own licenses. See each skill's directory for details.
