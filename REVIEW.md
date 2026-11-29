# Pneuma Labs website: review before go-live

Nothing here has been pushed, deployed or published. This is a local folder with one local git commit.

Every claim on the site comes from three files:
- `pneuma-hq/facts/FACTS.md` (cited below as "FACTS L<line>")
- `pneuma-hq/facts/company.md` (cited as "company")
- `pneuma-hq/products/catalog.md` (cited as "catalog")

To preview, open `index.html` in a browser. Placeholders show as dashed amber boxes that start with `[WAYNE: …]`.

---

## 1. Placeholders (12 on the site, 4 distinct)

| # | Placeholder | Where | What to do |
|---|---|---|---|
| 1 | `[WAYNE: Google Calendar booking link]` | The "Book a 20-minute call" band (`id="book"`) at the bottom of every page except 404 (8 pages) | Create a Google Calendar appointment schedule for 20 minutes. In each page, replace the placeholder with the link, and change the primary button's `href="#book"` to the booking URL if you want it to open the calendar directly. Today, every "Book a 20-minute call" and "Talk to us" button goes to `#book` on the same page. |
| 2 | `[WAYNE: hello@pneumalabs.app?]` | `index.html` (contact section), `contact.html` | Confirm the address, set up the mailbox or forwarding at the registrar, then replace it with `<a href="mailto:…">…</a>`. Your personal Gmail is deliberately not on the site. |
| 3 | `[WAYNE: name the partner?]` | `work/propflow.html`, "Built" field | FACTS L12 says PropFlow was built "with a partner", but the partner is not named. Name them, or change the field to "Pneuma Labs, with a partner". |
| 4 | `[WAYNE: confirm stage]` | `products.html`, Chat Your Finances card | The catalog says "README says Phase 0; FACTS says built Jan–Jun 2026". Tell me which is true. |

Also missing, but with no visible placeholder:
- **Open Graph image.** None is set because the site uses no images. Links shared on LinkedIn or WhatsApp will show text only. Add a 1200×630 `og-image.png` and an `og:image` tag if you want a preview card.

---

## 2. Naming and permission questions ("may we name them?")

| Name used on the site | Where | Source | Question |
|---|---|---|---|
| **Nairobi City County** | Home, work index, case study, products | FACTS L10, L284 ("in use"); catalog ("Live for Nairobi City County") | May we name the county publicly as a client? The brief asked for it by name, so I kept the name. If not, use "a Kenyan county government". I did **not** link `nccg-revenue.vercel.app` (catalog: "client owns it?"). |
| **British International Investment** | **Not named.** The site says "a UK development finance institution". | FACTS L14, L225, L272 | May we name BII? FACTS L225 says the toolkit is a prototype "still in review/proposal stage". Naming the client on a prototype still in review seemed risky, so the case study says "Prototype, in review" and never says institutions use it. |
| **Federal Ministry of Education, Nigeria** (RICC) | Work index, about | FACTS L16, L153, L283 (URL allowed) | It was built through ProDG Studios. The site says so clearly. May we name the ministry on a company site? |
| **Federal Ministry of Industry, Trade and Investment, Nigeria** (trademark registry) | About | FACTS L17, L220 | Same question. Worded as an "upgrade", per the correction at L220. |
| **Action Lab** (NGAO) | Work index | FACTS L19, L103, L193 | May we name them? The test link (L103) is not used. |
| **ProDG Studios** | Home, work index, about | FACTS L15, L112 | Fine for a bio, I think. Confirm you're happy to have it on the company site. |
| **Climate Shapers Africa** | Home, about | FACTS L147, L208, L363 | L363 allows showing Climate Shapers outputs. Confirm. |
| **Kenya Climate and Nature Directory** | About | FACTS L23, L228 | Confirm. |
| **Kenya Bankers Association** | **Not named.** The site says "a Kenyan banking industry body" (home) and "banks" (about). | FACTS L21, L256 | May we name KBA? The stakeholder banks (NCBA, Equity, Victoria) are not named anywhere. Tanzania Bankers Association is not mentioned (L256). |
| **Strathmore** (course evaluation product) | **Not named.** The site says "a Kenyan university". | catalog ("Live at Strathmore"; "Strathmore owns it?"), FACTS L231 | May we say it is live at Strathmore? Can we sell it at all? |
| **Keystone Technologies (Uganda), Unispace (Rwanda)** | **Not used** | FACTS L142–146 ("Company names may be used") | That permission was for CVs. Do you want them named on the PropFlow case study as partners? |
| **CrossVest / Venture Garden Group** | **Not mentioned anywhere** | FACTS L57–63 (CONFIDENTIAL) | Left out on purpose. |
| **MessageHeard** | About (one line; end client's show not named) | FACTS L113, L201, L222 | OK to name the platform? |
| **Rwanda CEO training** | PropFlow case study ("trained five CEOs in Rwanda, including property owners and their CTOs") | FACTS L140 | OK to state publicly? The CEOs are not named. |

---

## 3. Claims I was unsure about (with source lines)

1. **"Founder" title.** FACTS L66 says never say "Founder" on CVs, letters, portfolio or LinkedIn. L72 and L316 allow it for company bids. company.md says "Founder and Lead Product Engineer". The brief asked for "founder & lead product engineer". The site uses "founder and lead product engineer" (home, about) and "Wayne founded Pneuma Labs in Nairobi in 2026" (about; company: "Founded: 2026"). **Confirm the company website is an exception to L66.** If it isn't, change these to "Lead Product Engineer".
2. **Track record numbers.** "8 projects / 8 clients / 6 countries / 5 sectors" comes from FACTS L9 and company.md. The counts of 6 countries and 5 sectors are my own tallies of the lists in those lines. FACTS L297 lists a different set of 8 countries (UK, US, Kenya, Uganda, Rwanda, Burundi, DRC, Nigeria) for Wayne's overall career. I used the Pneuma Labs list, as the brief said. The home page label says only "projects", not "delivered".
3. **Company voice versus Wayne's own work.** The brief's "evidence" lists include work done outside Pneuma Labs: RICC and NGAO (ProDG Studios), the BII toolkit (consultant role, FACTS L14), climate-stress analytics and the climate data platform (Climate Shapers, FACTS L21–22), and Chat Your Finances (a personal project with one other developer, FACTS L30). On the work and about pages these are credited to "our founder" or "Wayne". The service cards on the home page list them as evidence without saying who did them. Confirm you're comfortable with that.
4. **NSE research system.** FACTS L11 says it is "used by analysts in Kenya as decision support". FACTS L240 says it was later sold to another business and is still running. The site says "It now belongs to another business." Is that OK to say publicly? The live URL is not linked.
5. **NGAO "3,000+ active users".** From FACTS L205 and L282. The site credits Wayne as "the full-stack developer on the ProDG Studios team" (L193) and never calls it our platform.
6. **Revenue assistant "the problem" paragraph.** FACTS gives the 7 Excel layouts (L10) but not the client's pain in their own words. "Answering a plain question meant working across those files" is my framing. Please confirm or reword it.
7. **Climate toolkit "how it stays clear and consistent".** FACTS has no safety or accuracy controls for this project, only features (L14). This section describes only guided workflows and linked records, which are in L14. "So each one is entered once and used across modules" is my reading of "linked records". Please confirm.
8. **PropFlow stack.** FACTS L12 does not list a frontend framework, so none is shown (no Next.js). The site says it is hosted on Render (L12). L327 says it "used to be hosted on Azure". Where is it hosted now?
9. **PropFlow users "in Kenya, Uganda, Rwanda and the UK".** From FACTS L108 and L261 (one UK user). No user counts are given.
10. **"We maintain it after launch"** (PropFlow). From FACTS L46 and L338.
11. **About page education.** It says "Grade A average" (FACTS L41) and "alongside three years of production work" (L279 and L335). It lists the CHFI, Google Cybersecurity, Simplilearn Full-Stack and Simplilearn Project Management certificates (L41, L276). WorldQuant is left out because it is unverified (L253, L331).
12. **"Building production software since 2023"** comes from FACTS L279.
13. **AI proposes, code decides.** The phrase comes from FACTS L12 and company.md. The general description on the home page ("output that fails the check is thrown away") paraphrases the PropFlow rule. The two concrete examples are from L10 and L12.
14. **How-we-work step descriptions.** The six steps come from FACTS L9. The one-line descriptions under each step are my wording, for example "We check the answers against your records, not just the screens". They describe a method, not a claim about any client. Edit them if they don't match how you work.

---

## 4. Products page: NOT TO GO LIVE until Wayne confirms which products are sellable

`products.html` lists 8 products from catalog.md. The NSE research agent (sold) and BobTheAccountant (unknown) are left out. **Every product's status in the catalog is "confirm", not "sellable".** Until you confirm:
- The page carries `<meta name="robots" content="noindex">` and an HTML comment saying it must not go live.
- **Before publishing, either remove `products.html` and its "Products" link in the header and footer of all 9 pages, or confirm each product.**

Open questions per card (from catalog.md):
- PropFlow: does the partner agree to it being sold (catalog question 7)?
- Avodah poultry assistant: it was a capstone, so who holds the team rights? The site says "knowledge base awaiting expert validation" and does not name SAFIC or KALRO.
- County revenue platform: does the client own it, and can we resell it to other counties?
- Course evaluation: does Strathmore own it? The 75% figure is not used (FACTS L251).
- Harambee Shop: the catalog stage is a "14-day launch plan… pilot at Strathmore", which the site words as "Preparing a pilot". It is a Pneuma Labs product (FACTS L285). Is the B2C framing right for this site?
- Chat Your Finances: what stage is it at (placeholder 4)? Can it be sold, since it was built with another developer?
- Citizen tally portal: is it a client project from Reuben's spec (catalog)? The site says "official election results forms" and "for the August 2027 election" (catalog: election day 10 Aug 2027). The IEBC is not named.
- Breach Alert: the stage is shown as "Built" (catalog).

No prices appear anywhere. pricelist.md was not provided.

---

## 5. Deliberately left out

Date of birth, phone number, home address, personal Gmail, referees, CrossVest/VGG, the NGAO test link, the NGAO demo figures, the RICC deduplication numbers (L284), Tanzania Bankers Association, WorldQuant, the 75% figure, client logos, testimonials, team members other than Wayne, and prices.

---

## 6. Go-live on GitHub Pages with pneumalabs.app

I checked these steps against GitHub's docs on 30 Nov 2026 ("Managing a custom domain for your GitHub Pages site" and "Verifying your custom domain for GitHub Pages", docs.github.com). The IP addresses below are copied from those pages.

### A. Before you publish
1. Fill placeholders 1–4. Decide on the products page (section 4) and on the naming questions (section 2).
2. Search the folder for `[WAYNE:`. The result must be empty before go-live.

### B. Create the repository and push
3. On GitHub, create a repository, for example `pneuma-site`. It must be public for free GitHub Pages.
4. In this folder:
   ```
   git remote add origin https://github.com/<your-username>/pneuma-site.git
   git push -u origin main
   ```
5. In the repo, go to **Settings → Pages**. Under "Build and deployment", set **Source: Deploy from a branch**, **Branch: `main`**, **Folder: `/ (root)`**, then save.

### C. Verify the domain (recommended; protects against takeover)
6. Go to **your profile Settings → Pages** (account settings, not the repo) → **Add a domain** → enter `pneumalabs.app`.
7. GitHub shows a TXT record. At your registrar, add:
   - Type `TXT`, name `_github-pages-challenge-<your-username>` (the full name is `_github-pages-challenge-<your-username>.pneumalabs.app`), with the value GitHub shows you.
8. Wait for DNS to update (up to 24 hours), then click **Verify**. Leave the TXT record in place permanently.

### D. Set the custom domain, then DNS (in this order)
GitHub says to add the custom domain in Pages settings **before** creating the DNS records.

9. In **repo Settings → Pages → Custom domain**, enter `pneumalabs.app` and save. The `CNAME` file in this folder already contains `pneumalabs.app`.
10. At your registrar, remove any default or parking A, AAAA or CNAME records on the apex (`@`) and on `www`. Then add:

| Type | Name / host | Value |
|---|---|---|
| A | `@` | `185.199.108.153` |
| A | `@` | `185.199.109.153` |
| A | `@` | `185.199.110.153` |
| A | `@` | `185.199.111.153` |
| AAAA | `@` | `2606:50c0:8000::153` |
| AAAA | `@` | `2606:50c0:8001::153` |
| AAAA | `@` | `2606:50c0:8002::153` |
| AAAA | `@` | `2606:50c0:8003::153` |
| CNAME | `www` | `<your-username>.github.io` (no repo name) |

   - **Do not** create a wildcard record (`*.pneumalabs.app`). GitHub warns this creates an immediate takeover risk.
   - Keep the A records alongside the AAAA records. GitHub recommends both.
11. Check DNS from a terminal: `nslookup pneumalabs.app` should return the four 185.199.x.153 addresses.

### E. HTTPS
12. Back in **repo Settings → Pages**, wait for the DNS check to pass and the certificate to be issued. GitHub says this can take up to 24 hours. Then tick **Enforce HTTPS**.
13. **`.app` domains only work over HTTPS.** The whole `.app` top-level domain is on the browser HSTS preload list, so browsers refuse plain HTTP. The site will not load at all until GitHub has issued the certificate. This is expected, not a fault.

### F. Check after launch
14. Visit `https://pneumalabs.app`, `https://www.pneumalabs.app` (should redirect), `/work/`, `/products.html` (if kept), and a made-up URL such as `/nope` (should show the 404 page).
15. Paste the home URL into the LinkedIn Post Inspector to check the share preview.
