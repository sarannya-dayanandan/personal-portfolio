# Personal portfolio

Development workspace for a static portfolio built from scratch with Codex in VS Code. No website or tracking is active.

## Start in VS Code

1. Run **Git: Clone** from the Command Palette and paste `https://github.com/sarannya-dayanandan/personal-portfolio.git`. Open the cloned folder.
2. Review the project scripts, AGENTS.md and .codex/config.toml before trusting the folder. Install the OpenAI Codex extension and sign in. Use Git and Python 3.
3. Choose **Terminal → Run Task → Portfolio · Install pinned skill resources**. This retrieves supporting files from GitHub without running upstream programs. Run **Portfolio · Check skills** and reload VS Code. Check that the four skills below appear when you type `$` in Codex.
4. Start with a design brief and wireframes on a branch. Review desktop and mobile layouts before building the site in docs/.

## Design tools

| Codex skill | Use |
| --- | --- |
| [Impeccable](https://github.com/pbakaus/impeccable) | Interface critique and accessibility |
| [Humanizer](https://github.com/blader/humanizer) | Editing portfolio copy while preserving facts |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Typography, layouts and design system research |
| [Diagram Design](https://github.com/cathrynlavery/diagram-design) | Timelines and workflow diagrams |

Original skill entry files and licenses are in .agents/skills. The exact revisions and paths are in skills.lock.json. Humanizer is self-contained. Three skills have supporting resources that the install task restores locally. Review external code before using it. To change revisions, review the new source, update the lock and entry files together and test from a clean checkout.

[Magic MCP](https://github.com/21st-dev/magic-mcp) is now 21st MCP. It is an optional remote service, disabled in the project configuration. To opt in, set enabled to true locally in .codex/config.toml, run `codex mcp login twentyfirst` with the Codex CLI in the trusted project and follow the sign-in flow. Keep credentials out of Git. Access to hosted generation depends on your 21st account.

## Launch and measurement later

This repository is public. Review every file before committing, including branches. Use relative asset paths for the project URL. Once the site is ready and approved, add docs/index.html and choose Settings → Pages → Deploy from a branch → main → /docs. The planned address is https://sarannya-dayanandan.github.io/personal-portfolio/. Only docs/ is intended to be served by Pages.

For aggregate visits, page views and referral sources, consider [Cloudflare Web Analytics](https://developers.cloudflare.com/web-analytics/get-started/). After privacy review and launch approval, add the site-specific snippet and verify a test visit. Distinct case-study URLs allow separate page counts. A visit does not prove a person read a page. For deeper engagement, define separate measures such as project opens and PDF clicks before selecting event tracking. Avoid identity tracking.
