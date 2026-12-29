---
description: 'MCP servers for maker domains (Godot, Unity, Roblox, Blender, browsers, FL Studio, Obsidian) with licence, setup and risk notes. Read before adding an MCP server.'
tags: [ai-workflow, community, mcp]
updated: 2026-12-03
---
# MCP servers for maker work

## Recommendations
- Prefer official or built-in servers first, then well-known community ones. One server per job; each adds tool descriptions to context.

## How-to / examples
| Domain | Server | URL | Notes | Use when |
|---|---|---|---|---|
| Godot | Coding-Solo/godot-mcp | https://github.com/Coding-Solo/godot-mcp | MIT, Node 18+, launch editor, run project, debug output, scene and node edits, UID tools (Godot 4.4+). Last commit date not visible | Godot scene work beyond headless scripts |
| Godot | ivanmurzak/godot-mcp, Dokujaa/Godot-MCP, bradypp/godot-mcp | https://github.com/ivanmurzak/godot-mcp | Alternatives seen in search only; not opened | Comparing options |
| Unity | IvanMurzak/Unity-MCP | https://github.com/IvanMurzak/Unity-MCP | Plugin Apache-2.0; some extensions PolyForm Shield. Unity 2022.3+. Scenes, prefabs, C#, tests, screenshots. Install via unitypackage, OpenUPM `com.ivanmurzak.unity.mcp` or CLI | Unity projects |
| Roblox | Built into Roblox Studio | https://create.roblox.com/docs/en-us/studio/mcp | Roblox docs say the server is built in; the old open-source repo stays for reference | Roblox work |
| Roblox | Roblox/studio-rust-mcp-server | https://github.com/Roblox/studio-rust-mcp-server | Original open-source version | Reading how it works |
| Blender | MCP for Blender (ahujasid/blender-mcp) | https://github.com/ahujasid/blender-mcp | GPL-3.0+ from v2.4.0 (MIT before). Tools include execute_blender_code, look, scene info, Poly Haven/Sketchfab import. Needs Blender 3.0+, uv. Telemetry on by default | Blender assets |
| Reference | fetch, filesystem, git, memory, time | https://github.com/modelcontextprotocol/servers | Official reference servers, described as examples not production-ready | Basic tools |
| Registry | MCP Registry | https://registry.modelcontextprotocol.io/ | Search for FL Studio, Obsidian, Windows servers here | Finding a server |
| FL Studio, Obsidian, GitHub | Not checked | - | No specific repo verified in this scan. GitHub's old reference server is archived at https://github.com/modelcontextprotocol/servers-archived; use `gh` CLI instead | Before adding one, search the Registry |

Setup habits that held up
- Add servers per project, not global, when only one project needs them.
- Run the MCP server's own setup command only after reading it (see [[cc-community-safety]]).

## Gotchas
- Blender's addon socket has no authentication or encryption; keep it on localhost. `execute_blender_code` runs arbitrary Python, so save the .blend first. Telemetry can be turned off with `DISABLE_TELEMETRY=true`.
- Many repos share a name (several `robloxstudio-mcp`); check owner and licence.
- Unity-MCP node CLI needs Node 22.14+; Godot MCP needs Node 18+.
- Star counts and maintenance state were not checked.

## Related
- [[cc-community-lists]] — more directories
- [[cc-community-safety]] — MCP supply chain risk
- [[claude-code-practices]] — MCP and settings limits
- [[ai-workflow-resources]] — official MCP docs

## Sources
- https://github.com/Coding-Solo/godot-mcp (checked 2026-12-03)
- https://github.com/IvanMurzak/Unity-MCP (checked 2026-12-03)
- https://github.com/ahujasid/blender-mcp (checked 2026-12-03)
- https://create.roblox.com/docs/en-us/studio/mcp (search result, checked 2026-12-03)
- https://github.com/modelcontextprotocol/servers (checked 2026-12-03)
