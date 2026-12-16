# Zecto AI website: implementation and research notes

## What changed in this round
- **Positioning:** Zecto AI is presented as a company's product, not an independent project. The words "independent" and "dependent" appear nowhere (enforced by the audit). Product definition: "an autonomous collaborative AI swarm system in which six specialized AI agents analyze, discuss and forecast financial assets, such as cryptocurrencies and stocks". The phrase "for financial markets analysis" is not used anywhere (audit enforces this).
- **Founder removed completely** (section, photo, personal links, legal references). See research below.
- **Slogans and tag-style headings removed.** Headings are plain descriptions ("What is Zecto AI?", "The six agents of Zecto AI", ...). The H1 is a full descriptive sentence.
- **Complete sentences everywhere:** every paragraph, list item and table cell is a full sentence (audit enforces this). Content is more detailed than the previous summary: what a swarm is, how the two environments differ, what is real and what is virtual, markets covered, FAQ.
- **Official logo** (your uploaded file) is used in the header, footer, hero diagram, favicons, apple-touch icon and social preview image. Background was already transparent; it was cropped and exported as WebP for speed.
- **Design system updated to web standards** (see research): self-hosted Inter and Inter Display, 1200px container, 96px section rhythm, consistent type scale, two-column hero, FAQ, four-column footer.

## Research summary
**Do comparable sites show a founder?** Compared multi-agent financial-analysis sites: SimianX AI and Tauric Research (inspected in detail), plus Kabra, SwarmX, AgentQuants, StockBrain and Orkestri AI (search snippets only). SimianX and Tauric present themselves as a platform/organization with Product, Pricing/Research, About and Contact links, and no founder block on the home page. None of the others showed a founder in the content I could see. Decision per your rule: founder removed. Limits: five sites were assessed from snippets, not full pages, and About pages were not opened.
**Typography and layout (measured and published sources):** Inter is the most common SaaS website typeface (about 25% of 333 sites measured); GoCardless publishes Inter with a 64px semibold display size, tight letter-spacing and 20 to 32px headings; body text on websites is 16px or larger. Typical structure: descriptive hero with two CTAs and a product visual on the right, consistent card sections, numbered process steps, FAQ, disclaimer, multi-column footer with Company and Legal links. Fintech guidance favors concrete explanation over adjectives.

## Decisions still needing you
1. **Agent roles** follow the public repository (Atlas: transactions and liquidity, Vega: contracts and risk, Echo: creator and wallets), not the earlier brief's technical/quantitative roles. Edit the `AG` list in `pages_content.py` to change.
2. **Legal pages** now say Zecto AI is operated by "Zecto, the company". No company registration number, address, email or governing-law country is stated because none was supplied. Add them and have counsel review before publishing.
3. **Unverified links:** X, Discord and the new YouTube demo link https://youtu.be/IlGLHI5tzNg (blocked automated checks). GitHub `zecto-ai` and Telegram verified.
4. **Hosting/domain:** unknown. Header files provided for Netlify/Cloudflare (`dist/_headers`), Vercel and nginx (`hosting/`). Set `SITE_URL` at build for canonical URLs, sitemap and og:image.

## Verification
`python3 build.py` then `python3 audit.py`: 75 checks, 0 failures (navigation, wording rules, complete sentences, product accuracy, roadmap, Get Started, legal coverage, assets, fonts, logo, metadata, console/CSP, overflow at 6 widths, links, keyboard, reduced motion, accessibility labels). Not tested: live deployment, Safari/Firefox, screen readers, Lighthouse.

## Responsive pass (this round): design and content unchanged
Source of truth: the uploaded zecto-marketing.zip (identical to the previous build). Only responsive CSS and two small markup helpers were added.
- **Desktop untouched:** screenshots at 1280, 1440 and 1920px are pixel-identical to the uploaded version on all six pages.
- **Phones (<=600px):** each agent diagram has a compact twin (same style and content) so its text is readable (about 10 to 14px instead of 6 to 9px); the diagrams run edge to edge.
- **Comparison table (<=640px):** stacks into labeled cards instead of scrolling sideways.
- **Touch (touch devices and <=900px):** nav, menu, footer, buttons and FAQ rows are at least 44px; tap delay removed; iOS text inflation disabled.
- **Tablets (<=1100px):** hero and two-column sections stack earlier and diagrams are centered at a sensible size; 1101 to 1179px gets slightly larger diagram labels.
- **Tested:** 17 widths from 320 to 2560px across all six pages: no horizontal overflow, no text under 12px in the page, all targets at least 44px on touch widths, diagram text at least 10px. Run `python3 audit_responsive.py dist`. Functional audit (`python3 audit.py`) still passes 76/76.

## Vercel deployment
Deploy folder: `zecto-vercel.zip` (vercel.json, build script, content, assets, prebuilt `dist`). Vercel runs `python3 build.py` (standard library only, compatible with Python 3.9+) and publishes `dist`. The production domain is read from `VERCEL_PROJECT_PRODUCTION_URL` (or `SITE_URL`), so canonical links, sitemap and og:image match your domain. Security headers and caching come from `vercel.json`. Verified locally: clean-room build identical to the main build, 80 functional checks, responsive audit, desktop pixel-identical to the uploaded version. Not tested on Vercel itself (no network access here).
