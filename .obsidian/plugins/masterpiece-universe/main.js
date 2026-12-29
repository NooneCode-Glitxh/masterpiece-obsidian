// Shows Universe.html (made by _tools/look.py) as the graph of this vault. It reads no notes itself and never goes online.
const { Plugin, ItemView, TFile, Notice } = require("obsidian"), TYPE = "masterpiece-universe";
class Universe extends ItemView {
  getViewType() { return TYPE; }
  getDisplayText() { return "Universe graph"; }
  getIcon() { return "orbit"; }
  async onOpen() {
    const c = this.contentEl; c.empty(); c.style.cssText = "padding:0;overflow:hidden;background:#000";
    if (!(await this.app.vault.adapter.exists("Universe.html"))) { c.createEl("p", { text: "Universe.html is missing. Run: python _tools/look.py universe" }); return; }
    const f = this.frame = c.createEl("iframe", { attr: { src: this.app.vault.adapter.getResourcePath("Universe.html"), title: "Universe graph" } });
    f.style.cssText = "border:0;width:100%;height:100%;display:block";
    this.registerDomEvent(c.win || window, "message", e => {
      if (e.source !== f.contentWindow || !e.data || typeof e.data.open !== "string") return;
      const file = this.app.vault.getAbstractFileByPath(e.data.open + ".md");
      if (file instanceof TFile) this.app.workspace.getLeaf("tab").openFile(file); else new Notice("That page is not here any more.");
    });
  }
  show(path) { if (this.frame) this.frame.contentWindow.postMessage({ show: path.replace(/\.md$/, "") }, "*"); }
}
module.exports = class extends Plugin {
  onload() {
    this.registerView(TYPE, l => new Universe(l));
    this.addRibbonIcon("orbit", "Open universe graph", () => this.open());
    this.addCommand({ id: "open", name: "Open universe graph", hotkeys: [{ modifiers: ["Mod"], key: "g" }], callback: () => this.open() });
    this.registerEvent(this.app.workspace.on("file-open", f => { if (f && f.extension === "md") for (const l of this.app.workspace.getLeavesOfType(TYPE)) if (l.view.show) l.view.show(f.path); }));
  }
  async open() {
    const w = this.app.workspace; let l = w.getLeavesOfType(TYPE)[0];
    if (!l) { l = w.getLeaf("tab"); await l.setViewState({ type: TYPE, active: true }); }
    w.revealLeaf(l);
  }
};
