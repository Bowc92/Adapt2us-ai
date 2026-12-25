// ADAPT2US OpenCode — Early Access surface for ai.adapt2us.com/opencode
// Additive worker. No fake execution: sandbox launch is gated until a
// per-user container runtime is provisioned (Cloudflare Containers).
const FREE_MODELS = [
  "Big Pickle","DeepSeek V4.1 Flash 1214","Muse Ember 1.1","Flint 1.1",
  "Hy4.1 flash","Iceman","Nemotron 3.5 Super VL","MiMo-V2.6-Flash",
  "Nemotron 3.5 Lightning"
];
const PROVIDERS = ["OpenCode (free models)","OpenAI","Anthropic","Gemini API key","GitHub Copilot"];
const STATUS = {
  product: "ADAPT2US Code (OpenCode integration)",
  state: "early_access",
  upstream: "anomalyco/opencode (MIT)",
  sandbox: {
    chosen: "Cloudflare Containers + Sandbox SDK, one Durable Object + one container per user",
    live: false,
    blocker: "Containers API unauthorized on current account/plan; requires Workers Paid ($5/mo) + container application provisioning",
    fallback_demo: "Modal/Daytona free credits for staff-only demo"
  },
  execution: "not_executed_until_sandbox_provisioned",
  free_models_provided_by_opencode: FREE_MODELS,
  byok_providers: PROVIDERS,
  isolation: ["one container per user, never multiplexed","default-deny egress allowlist","provider keys injected at Worker layer, never in browser","per-user OPENCODE_PASSWORD server-side only","sleepAfter idle timeout + awake-hour quota","approval gates for shell/file actions","audit receipts"]
};
const esc = s => s.replace(/[&<>"]/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
function page() {
  const models = FREE_MODELS.map(m=>`<li>${esc(m)} <span class="free">Free</span></li>`).join("");
  const provs = PROVIDERS.map(p=>`<li>${esc(p)}</li>`).join("");
  return `<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ADAPT2US Code · OpenCode in your own sandbox</title>
<meta name="description" content="ADAPT2US Code integrates OpenCode (MIT) into ai.adapt2us.com: a coding agent in your own per-user sandbox, free models plus bring-your-own-key. Early Access.">
<style>body{font-family:Inter,system-ui,sans-serif;margin:0;background:#040c19;color:#e8f1fc;line-height:1.6}
main{max-width:920px;margin:auto;padding:2rem 1.25rem 4rem}h1{font-size:clamp(2rem,5vw,3.2rem);line-height:1.05}
.badge{background:#0ea5e9;color:#040c19;border-radius:999px;padding:.15rem .7rem;font-weight:700;font-size:.8rem}
.card{background:#0b1b33;border:1px solid #1e3a5f;border-radius:18px;padding:1.2rem 1.4rem;margin:1rem 0}
.free{background:#14532d;color:#bbf7d0;border-radius:6px;padding:.05rem .45rem;font-size:.75rem;font-weight:700}
a.btn{display:inline-block;background:#0ea5e9;color:#040c19;font-weight:700;border-radius:999px;padding:.7rem 1.4rem;text-decoration:none;margin:.3rem .4rem .3rem 0}
a.alt{background:transparent;color:#7dd3fc;border:1px solid #0ea5e9}li{margin:.35rem 0}.dim{color:#9db8d6}</style></head>
<body><main>
<p><a href="https://ai.adapt2us.com/" style="color:#7dd3fc">ADAPT2US AI</a> · <span class="badge">Early Access</span></p>
<h1>ADAPT2US Code</h1>
<p>A coding agent powered by <b>OpenCode</b> (open source, MIT) inside ADAPT2US AI — running in <b>your own per-user sandbox</b>, never shared with another user. Describe a change; it reads your code, proposes edits, and asks before shell/file actions.</p>
<div class="card"><h2>What do you want to build?</h2>
<textarea rows="3" style="width:100%;box-sizing:border-box;background:#040c19;color:#e8f1fc;border:1px solid #1e3a5f;border-radius:12px;padding:.8rem" placeholder="Describe it in plain words — e.g. Fix my website form, or Build a quote calculator" aria-label="Describe what you want to build"></textarea>
<p><a class="btn" href="https://ai.adapt2us.com/app/sign-in">Sign in to start</a></p>
<p class="dim">One box. Tools, models and settings stay behind clean menus below.</p></div>
<details class="card"><summary><b>Models</b> — free models provided by OpenCode</summary><ul>${models}</ul>
<p class="dim">Free-model availability and limits are set by OpenCode and can change. Signed-in users connect their own provider accounts for paid models — your keys stay encrypted in your ADAPT2US space and are never shown in the browser.</p>
<h3>Bring your own provider</h3><ul>${provs}</ul></details>
<details class="card"><summary><b>Your sandbox</b> — how isolation works</summary>
<ul><li>One isolated Linux container per user (Cloudflare Containers), paired with your own Durable Object space</li>
<li>Default-deny internet egress with an allowlist; resource caps and idle sleep</li>
<li>Workspace persists via Git + cloud backup; approvals before destructive actions; audit receipts</li></ul>
<p class="dim"><b>Honest status:</b> this page and the model catalog are live. Sandbox launch opens in Early Access once the container runtime is provisioned on our Cloudflare account — we will not fake a terminal before then.</p></details>
<details class="card"><summary><b>How we compare</b> — system around the models</summary>
<p>Raw intelligence comes from the routed model you pick. ADAPT2US adds what single-model tools don't: your own sandbox, persistent memory, approvals, receipts, any-model/BYOK routing, and your whole business (CRM, Mail, Wall, Field Services, Bible) connected in one Workspace.</p>
<ul><li>vs Claude Code / Codex: not locked to one model; per-user cloud sandbox</li>
<li>vs Grok / DeepSeek: coding agent + memory + tools + business operation, not just chat/API</li>
<li>Honest limit: browser/computer use and realtime voice are Early Access roadmap, not claimed live</li></ul></details>
<p><a class="btn" href="https://ai.adapt2us.com/app/sign-up">Create account</a>
<a class="btn alt" href="https://ai.adapt2us.com/app/sign-in">Sign in</a>
<a class="btn alt" href="https://ai.adapt2us.com/">Back to AI Studio</a></p>
<p class="dim">OpenCode is MIT-licensed open source by Anomaly (anomalyco/opencode). ADAPT2US is not affiliated with or endorsed by Anomaly, OpenAI, Anthropic, Google, or GitHub.</p>
</main></body></html>`;
}
export default {
  async fetch(request) {
    const url = new URL(request.url);
    const json = (obj, status=200) => new Response(JSON.stringify(obj,null,2),{status,headers:{"content-type":"application/json","cache-control":"no-store"}});
    if (url.pathname.endsWith("/api/status") || url.pathname.endsWith("/api/models")) return json(STATUS);
    if (url.pathname.endsWith("/api/launch")) return json({error:"sandbox_not_provisioned",detail:STATUS.sandbox.blocker,execution:"not_executed"},503);
    if (url.pathname.endsWith("/api/health")) return json({ok:true,service:"adapt2us-opencode",state:"early_access"});
    return new Response(page(),{headers:{"content-type":"text/html;charset=utf-8","cache-control":"no-store","x-content-type-options":"nosniff","referrer-policy":"no-referrer"}});
  }
};
