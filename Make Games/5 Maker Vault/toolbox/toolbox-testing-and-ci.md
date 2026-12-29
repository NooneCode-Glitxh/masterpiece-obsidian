---
description: 'Test frameworks and CI building blocks for common stacks: GUT, gdUnit4 (+ action), GoDotTest, Unity Test Framework with GameCI, Roblox jest-roblox and archived TestEZ, Pamplejuce and pluginval for JUCE, Fabric example mod and mc-publish, visual regression tools, and Actions linters, with license, stars, last push. Read when setting up tests or a GitHub Actions pipeline.'
tags: [toolbox, testing, ci, github-actions, godot, unity, roblox, juce, fabric]
updated: 2026-12-03
---
# Toolbox: testing and CI

Read from the GitHub API on 2026-12-03 [src]; GameCI settings from game.ci docs. Nothing installed or run. Method notes: [[godot-testing-and-ci]], [[plugin-testing-formats-and-shipping]], [[unity-build-and-ship]].

## Recommendations
- CI runs once per change (global agent rules): push once, reuse the result.
- A verify step that cannot fail is worse than none. Plant one known break before trusting a new pipeline.

## How-to / examples
### Godot
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [godot-gdunit-labs/gdUnit4](https://github.com/godot-gdunit-labs/gdUnit4) | GDScript and C# tests (v6.2.3, 2026-11-01) | MIT | 1328 / 2026-12-02 | Moved from `MikeSchulze/` |
| [godot-gdunit-labs/gdUnit4-action](https://github.com/godot-gdunit-labs/gdUnit4-action) | GitHub Action to run gdUnit4 | MIT | 64 / 2026-11-17 | |
| [godot-gdunit-labs/gdUnit4Net](https://github.com/godot-gdunit-labs/gdUnit4Net) | C# API | MIT | 199 / 2026-11-30 | |
| [bitwes/Gut](https://github.com/bitwes/Gut) | GUT (v9.6.1, 2026-07-09) | none shown | 2803 / 2026-08-18 | No license in API; check repo before redistributing |
| [chickensoft-games/GoDotTest](https://github.com/chickensoft-games/GoDotTest) | C# runner with coverage | MIT | 159 / 2026-11-11 | |
| [abarichello/godot-ci](https://github.com/abarichello/godot-ci) | Docker image and Actions templates for export | MIT | 1164 / 2026-10-20 | |
| [firebelley/godot-export](https://github.com/firebelley/godot-export) | Action that exports and releases | MIT | 656 / 2026-05-28 | |

Godot visual-regression repos exist (`KantaiMishima/godot-vrt` 1 star, others 0). Too small to adopt; compare screenshots with odiff or pixelmatch below.

### Unity
| Repo | What | License | Stars / push |
|---|---|---|---|
| [game-ci/unity-builder](https://github.com/game-ci/unity-builder) | Build for each platform | MIT | 1116 / 2026-11-28 |
| [game-ci/unity-test-runner](https://github.com/game-ci/unity-test-runner) | Run EditMode and PlayMode tests | MIT | 272 / 2026-11-28 |
| [game-ci/documentation](https://github.com/game-ci/documentation) | Docs source | MIT | 248 / 2026-12-02 |

Per game.ci docs [src]: the test runner takes `testMode` of All, PlayMode, EditMode or Standalone (All skips Standalone). Personal licenses need `UNITY_LICENSE`, `UNITY_EMAIL`, `UNITY_PASSWORD`, with a one-time manual activation. Cache the `Library` folder with `actions/cache`; the docs claim over 50% faster runs. Unity Test Framework itself is the Unity package (docs not fetched today). Check [[unity-licensing-and-fees]] before putting a license in a secret.

### Roblox
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [Roblox/jest-roblox](https://github.com/Roblox/jest-roblox) | Jest-style tests for Luau | MIT | 52 / 2026-11-10 | Current choice |
| [Roblox/testez](https://github.com/Roblox/testez) | TestEZ. **Archived** | Apache-2.0 | 210 / 2024-03-05 | Do not start new code on it |

### JUCE
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [sudara/pamplejuce](https://github.com/sudara/pamplejuce) | Template: JUCE 8, Catch2, pluginval, notarization, Azure signing, Actions | MIT | 787 / 2026-10-26 | Ready CI workflow to copy |
| [Tracktion/pluginval](https://github.com/Tracktion/pluginval) | Plugin validator | GPL-3.0 | 626 / 2026-10-15 | Run as a tool, do not link |
| [juce-framework/JUCE](https://github.com/juce-framework/JUCE) | Framework | NOASSERTION (own license) | 9199 / 2026-12-03 | Check JUCE's license tier for sales |

### Fabric (Minecraft)
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [FabricMC/fabric-example-mod](https://github.com/FabricMC/fabric-example-mod) | Template with a build workflow | CC0-1.0 | 2415 / 2026-11-28 | Start CI from its workflow file |
| [Kira-NT/mc-publish](https://github.com/Kira-NT/mc-publish) | Publish to Modrinth, CurseForge, GitHub | MIT | 322 / 2026-10-22 | Renamed from `Kir-Antipov/mc-publish` |
| [actions/setup-java](https://github.com/actions/setup-java) | JDK setup | MIT | 2042 / 2026-12-01 | Java 21 for 1.21.1 |
| [gradle/actions](https://github.com/gradle/actions) | Gradle cache and wrapper checks | NOASSERTION | 358 / 2026-11-28 | |

Fabric GameTest was not researched for this note.

### Visual regression and Actions tooling
| Repo | What | License | Stars / push | Note |
|---|---|---|---|---|
| [mapbox/pixelmatch](https://github.com/mapbox/pixelmatch) | Small image diff | ISC | 7044 / 2026-11-24 | Good for game screenshots |
| [dmtrKovalenko/odiff](https://github.com/dmtrKovalenko/odiff) | Fast image diff | MIT | 3309 / 2026-12-02 | |
| [garris/BackstopJS](https://github.com/garris/BackstopJS) | Web visual regression | MIT | 7207 / 2026-10-10 | For static marketing sites |
| [reg-viz/reg-suit](https://github.com/reg-viz/reg-suit) | Visual regression workflow | MIT | 1310 / 2026-12-02 | |
| [lost-pixel/lost-pixel](https://github.com/lost-pixel/lost-pixel) | Visual regression. **Archived** | MIT | 1680 / 2026-04-22 | Skip |
| [microsoft/playwright](https://github.com/microsoft/playwright) | Browser tests and screenshots | Apache-2.0 | 101691 / 2026-12-03 | |
| [nektos/act](https://github.com/nektos/act) | Run Actions locally (needs Docker) | MIT | 72870 / 2026-12-01 | Saves push-wait loops |
| [rhysd/actionlint](https://github.com/rhysd/actionlint) | Lint workflow files | MIT | 4455 / 2026-07-16 | |
| [zizmorcore/zizmor](https://github.com/zizmorcore/zizmor) | Security scan for workflows | MIT | 7238 / 2026-12-02 | Catches secret leaks via bad triggers |

## Gotchas
- `Roblox/jest-roblox-internal` returned 404; use `Roblox/jest-roblox`.
- Hosted runners are Linux by default: Godot and Fabric run fine; Unity needs Docker images from GameCI; JUCE plugin builds need Windows and macOS runners (pamplejuce shows how).
- Secrets (Unity license, signing certs) go in repository secrets only, never in the workflow file. Run zizmor on workflows that touch them.
- No HN or lobste.rs discussion was pulled for this note; ratings above are stars and freshness only.

## Related
- [[godot-testing-and-ci]] — Godot test setup
- [[plugin-testing-formats-and-shipping]] — plugin validation and shipping
- [[unity-build-and-ship]] — Unity builds
- [[toolbox-godot-and-unity]] — Godot and Unity add-ons
- [[toolbox-roblox]] — Roblox tooling
- [[toolbox-audio-and-music]] — JUCE repos
- [[toolbox-minecraft-modding]] — Fabric repos

## Sources
- GitHub API repository endpoints — all rows, checked 2026-12-03
- https://game.ci/docs/github/test-runner — secrets, test modes, cache, checked 2026-12-03
