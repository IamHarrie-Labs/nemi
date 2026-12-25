// Checks CLAIMED.csv against Telegraph's own records. Needs Node 18 or newer, nothing to install, no key.   node check.mjs
import { readFileSync } from "node:fs";
const NODE = "https://devnode.telegraphprotocol.com/api/evalpool/submissions/mine", PAGE = 5000;
const claimed = readFileSync(new URL("./CLAIMED.csv", import.meta.url), "utf8").trim().split("\n").slice(1).map((l) => l.split(","));
const live = new Map(), rows = [];
for (const wallet of new Set(claimed.map((c) => c[1]))) {
  for (let offset = 0; ; offset += PAGE - 100) { // pages overlap, so a row added while reading is not missed
    const url = `${NODE}?submitter=${wallet}&limit=${PAGE}&offset=${offset}`; let page;
    for (let t = 1; !page; t++) {
      try { const r = await fetch(url, { signal: AbortSignal.timeout(60000) }); if (!r.ok) throw new Error(`status ${r.status}`); page = (await r.json()).rows; }
      catch (e) { if (t === 4) throw e; await new Promise((r) => setTimeout(r, 2000 * t)); }
    }
    for (const x of page) live.set([x.intent_id, wallet, x.row_hash].join(), x);
    if (page.length < PAGE) break;
  }
}
const all = [...live.values()], counts = (x) => x && (x.status === "admitted" || x.status === "eligible");
const good = claimed.filter((c) => counts(live.get(c.slice(0, 3).join())));
const early = claimed.filter((c) => live.get(c.slice(0, 3).join())?.created_at < "2026-12-17");
console.log(`Records from both wallets: ${all.length}. Passed: ${all.filter(counts).length}`);
console.log(`Claimed questions that count now: ${good.length} of ${claimed.length}, in ${new Set(good.map((c) => c[0])).size} task types`);
console.log(`Claimed questions with the same provenance class on record: ${claimed.filter((c) => live.get(c.slice(0, 3).join())?.provenance_class === c[3]).length} of ${claimed.length}`);
console.log(`Claimed twice: ${claimed.length - new Set(claimed.map((c) => c[2])).size}. Sent before 17 December 2026: ${early.length}`);
if (good.length < claimed.length) process.exitCode = 1;
