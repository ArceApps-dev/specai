# OpenCode installation

Add the SpecAI plugin to the `plugin` list in `opencode.json`, then restart
OpenCode:

```json
{
  "plugin": ["specai@git+https://github.com/ArceApps/specai.git"]
}
```

The plugin provides the SpecAI skills and slash commands. SpecAI does not
install named agent roles; use OpenCode's native generic delegation for
independent parallel tasks when available.
