---
description: 'Testing Godot 4 projects: GUT vs gdUnit4 (versions, CLI, exit codes, headless limits), what to unit-test in a card/casino game, autoplay invariant runs, deterministic RNG, and a GitHub Actions export pipeline with godot-ci. Read before adding tests, writing a verify script, or setting up CI.'
tags: [game-dev, godot, testing, ci]
updated: 2026-12-03
---
# Godot testing and CI

## Recommendations
- A good loop: (1) headless check passes, (2) one scripted auto-play run with asserted invariants, (3) a real playtest by a human, (4) measured performance budget. Any `ERROR:` / `SCRIPT ERROR:` in the headless log is a failed build.
- **A verify script that cannot fail is worse than none**: plant a break and confirm it turns red.
- Wrap build and verify in scripts run from the project root; serialize heavy runs (full suites, game launches) so they do not fight over the GPU.
- Test one per shared component, not every control: same for UI tests.

## How-to / examples
**The three layers for a card game.**
1. **Pure-logic unit tests** (fast, headless): odds, payouts, wallet clamp, perk stacking, save migration (`SaveIO.migrate`, see [[godot-save-systems]]). Keep logic in plain `RefCounted`/static classes so tests need no scene.
2. **Scene/integration tests**: instance the table scene, press the deal button via a scene runner or code, assert wallet and state ([[godot-ui-and-themes]]: one representative button).
3. **Autoplay invariant run** (`dev/autoplay.gd`): drive N hands with a fixed seed and assert wallet >= 0, deck size constant, scene reached; exit with a non-zero code on failure.
```
godot --headless --path . --fixed-fps 60 --quit-after 600 -- --autoplay 2>&1 | tee build/autoplay.log
grep -E "ERROR|SCRIPT ERROR|ASSERT FAIL" build/autoplay.log && exit 1
```
`dev/autoplay.gd` (an autoload or a node the main scene adds) checks `OS.get_cmdline_user_args()` (arguments after `--`) for `--autoplay` and only then drives the game, so normal launches are untouched. (A `-s` script would have to extend `SceneTree`/`MainLoop` and replace the main loop, so it is the wrong tool for driving a real scene.) `--fixed-fps` runs without real-time sync; flags from [[godot4-patterns]]; unknown flags are silently ignored, so a typo reads as a pass. In autoplay call `get_tree().quit(1)` on a failed invariant so the exit code is meaningful.

**Deterministic RNG.** Route every random draw through one seeded `RandomNumberGenerator` owned by the run (`rng.seed = 12345`). Tests and autoplay then replay exactly; a failing seed is a bug report. Never call global `randi()` in game logic.

**GUT (bitwes/Gut).** MIT. Release v9.7.1 (2026-07-10); README maps 9.7.1 to Godot 4.7.x and says main targets 4.6.x; GUT 9.x is for Godot 4, 7.x for Godot 3. Tests: `extends GutTest`, files and methods prefixed `test_`, `before_each()`, `assert_eq(a, b, msg)`, `assert_true()`, `await wait_seconds(n)`, `await wait_for_signal(sig, timeout)`, doubles/stubs (`double(Foo).new()`, `stub(...)`). CLI (docs `Command-Line`):
```
godot -d -s --path "$PWD" addons/gut/gut_cmdln.gd -gdir=res://test/unit -gexit -gjunit_xml_file=build/gut.xml
```
`-gdir` (comma list), `-gexit`, `-gexit_on_success`, `-gselect`, `-gconfig` (default `res://.gutconfig.json`), `-glog` 0-3. Exit code 0 all passed, 1 any failure (pending tests do not count). The page shows no `--headless` in its example; add it on CI, and run `godot --headless --path . --import` first in a fresh checkout so the `.godot/` cache exists.

**gdUnit4 (MikeSchulze/gdUnit4, now under the godot-gdunit-labs org).** MIT. Latest release v6.2.3 (2026-11-01); README: 6.2.x supports Godot 4.5-4.7.1; master (v7.0.0) targets 4.7-4.8, so pick the release line that matches your engine. GDScript and C#. Tests: `extends GdUnitTestSuite`, `func test_x() -> void:`, fluent asserts `assert_str("AbcD".to_lower()).is_equal("abcd")`, hooks `before/after/before_test/after_test`, mocks/spies, scene runner (simulates input on live nodes), signal assertions, parameterized tests, fuzzing, JUnit XML and HTML reports. CLI:
```
godot --headless --path . -s -d --remote-debug tcp://127.0.0.1:0 res://addons/gdUnit4/bin/GdUnitCmdTool.gd -c -a res://test/unit
```
Or `addons/gdUnit4/runtest.cmd -a <dir>` on Windows with `GODOT_BIN` set (and ANSI console enabled via registry for colors, per docs). Flags: `-a` add dir/suite, `-i` ignore, **`-c` continue** (default is to abort on the first failure), `-conf`. Exit codes seen in the docs' GitLab example: 0 success, 101 warnings, else failure. Docs: most tests, including scene-runner input simulation, run headless; tests that need rendered output (screenshots, shader output, `VisibleOnScreenNotifier2D/3D`) need a display, so keep them in their own folder/job (`res://test/unit` headless, `res://test/e2e` with `xvfb-run` and `--rendering-driver opengl3` on Linux CI).

**Which one?** For a solo GDScript developer with a verify script: GUT has the smaller surface and a simple exit code; gdUnit4 has the richer API (scene runner, mocks, signals) and an official Action. Pick one per project, log it in the project notes, and wrap it in the verify script next to the `--import` + boot check. I have not run either here.

**CI: GitHub Actions + godot-ci (abarichello/godot-ci, MIT).** Docker image `barichello/godot-ci:<version>`; tag `4.7.2-stable` exists (2026-08-18). Repo's reference workflow still pins 4.3 as an example: change `GODOT_VERSION` and the image tag together, and keep them equal to the project's locked version. Skeleton (from the repo workflow, trimmed; update versions):
```yaml
jobs:
  export-windows:
    runs-on: ubuntu-24.04
    container: { image: "barichello/godot-ci:4.7.2" }   # tag format: check Docker Hub
    steps:
      - uses: actions/checkout@v4
        with: { lfs: true }
      - name: Setup templates
        run: |
          mkdir -v -p ~/.local/share/godot/export_templates/ ~/.config/
          mv /root/.config/godot ~/.config/godot
          mv /root/.local/share/godot/export_templates/${GODOT_VERSION}.stable ~/.local/share/godot/export_templates/${GODOT_VERSION}.stable
      - name: Build
        run: |
          mkdir -v -p build/windows
          godot --headless --verbose --export-release "Windows Desktop" build/windows/game.exe
      - uses: actions/upload-artifact@v4
        with: { name: windows, path: build/windows }
```
Put the test job before export (`needs:`); push once, CI runs once, reuse the result. Mono builds need the `mono-` image tag and `.stable.mono` template dir. Do not commit Windows code-signing credentials: use encrypted secrets and the `GODOT_WINDOWS_CODESIGN_*` env vars ([[godot-export-and-steam]]). Exports of `export_presets.cfg` need every preset to have an Export Path or Export All fails.
- Without Docker: `gdUnit4-action` (`godot-gdunit-labs/gdUnit4-action@v1`, v1.4.3 at last check) installs Godot itself; input `headless: true` since v1.4.0.
- Display-less Linux runners: gdUnit4 docs use `xvfb-run` plus Mesa OpenGL for tests that need a display. Keep CI to headless logic tests and exports; do render checks and screenshots on a real machine.

## Gotchas
- Silent typo: a wrong flag or path = zero tests run = green. Assert the runner reported a nonzero test count.
- `--import` must run once in a clean checkout, or scripts referencing imported assets error.
- `class_name` types are registered by the editor/import step (commonly reported: a headless run before `--import` fails to find new classes; not re-verified here).
- `--check-only -s` parses one script; it does not catch runtime errors. The autoplay run does.
- Tests that depend on frame timing flake under load; await signals, not seconds, where possible (gdUnit4 has a flaky-test doc page).
- Orphan nodes leak between tests: gdUnit4 has an orphan-detection doc page; free everything you add in either framework.

## Related
- [[godot4-patterns]] — exact headless/CLI flags
- [[godot-export-and-steam]] — the export step CI performs
- [[godot-save-systems]] — what to unit-test first
- [[plugin-testing-formats-and-shipping]] — same "verify can fail" idea for JUCE plugins
- [[eng-testing-for-solo-devs]] — what is worth testing as one person

## Sources
- https://github.com/bitwes/Gut (README, releases via GitHub API 2026-12-03); https://gut.readthedocs.io/en/latest/Command-Line.html, Quick-Start.html
- https://github.com/MikeSchulze/gdUnit4 (README, llms.txt, documentation/doc/_faq/ci.md, _advanced_testing/cmd.md, read 2026-12-03); https://github.com/godot-gdunit-labs/gdUnit4-action
- https://github.com/abarichello/godot-ci (.github/workflows/godot-ci.yml, releases via API)
- https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html
