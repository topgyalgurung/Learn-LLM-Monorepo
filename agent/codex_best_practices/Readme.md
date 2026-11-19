SKills


/plan

Use Plan mode: For most users, this is the easiest and most effective option. Plan mode lets Codex gather context, ask clarifying questions, and build a stronger plan before implementation. Toggle with /plan or Shift+Tab

/init 
quick-start command to scaffold a starter AGENTS.md in the current directory. It’s a great starting point, but you should edit the result to match how your team actually builds, tests, reviews, and ships code.

/review, which gives you a few ways to review code:

Review against a base branch for PR-style review
Review uncommitted changes
Review a commit
Use custom review instructions


Configuration: 


Configuration is one of the main ways to make Codex behave more consistently across sessions and surfaces. For example, you can set defaults for model choice, reasoning effort, sandbox mode, approval policy, profiles, and MCP setup.

A good starting pattern is:

Keep personal defaults in ~/.codex/config.toml (Settings > Configuration > Open config.toml in the ChatGPT desktop app)
Keep repo-specific behavior in .codex/config.toml
Use command-line overrides only for one-off situations (if you use the CLI)
config.toml is where you define durable preferences such as MCP servers, multi-agent setup, and feature flags. Profile-specific overrides live in separate $CODEX_HOME/profile-name.config.toml files.

Approaches: 

Ask Codex to interview you: If you have a rough idea of what you want but aren’t sure how to describe it well, ask Codex to question you first. Tell it to challenge your assumptions and turn the fuzzy idea into something concrete before writing code


Commands:

If you use the CLI, these slash commands are especially useful:

/experimental to toggle experimental features and add to your config.toml
/resume to resume a saved chat
/fork to create a new chat while preserving the original transcript
/compact when the chat is getting long and you want a summarized version of earlier context. Codex also compacts chats automatically
/subagents to switch between the current chat’s subagent threads
/theme to choose a syntax highlighting theme
/apps to use ChatGPT apps directly in Codex
/status to inspect the current session state
