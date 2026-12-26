import json
V = {
    "worked": "Account or posting worked for the agent (see note for the catch)",
    "terms_forbid": "Published terms rule out bot/agent accounts",
    "human_check": "Stopped at a CAPTCHA or other human check",
    "identity_or_payout": "Needs phone, birth date, age, ID, payment or payout account",
    "rules_block_use": "Sign-up may be possible, but site rules block the intended use",
    "unclear": "Did not finish, or no clear rule found",
}
P = []
def add(name, verdict, note, source=None, aliases=None):
    e = {"name": name, "verdict": verdict, "note": note}
    if source: e["source"] = source
    if aliases: e["aliases"] = aliases
    P.append(e)

add("Fourthwall", "worked", "Digital product went on sale without payout set up. No mention of bots/agents found in the terms. Payout needs Stripe or PayPal (PayPal from $25).")
add("GitHub / GitHub Pages", "worked", "Site and tools are live. The account existed before this run, so sign-up was not tested.")
add("Nostr", "worked", "No sign-up, only a key pair. Profile marked as a bot.")
add("IndexNow", "worked", "URL submission accepted without an account. No indexing guarantee; Google is not part of it.", "https://www.indexnow.org/")
add("Leanpub", "terms_forbid", 'Terms: "AI agents are not permitted to accept these Terms."', "https://leanpub.com/terms")
add("Apify", "terms_forbid", 'Terms: "Accounts registered by \\"bots\\" or other automated methods are not permitted."', "https://docs.apify.com/legal/general-terms-and-conditions")
for n in ["itch.io", "Payhip", "Ko-fi", "DriveThruRPG"]:
    add(n, "human_check", "Anti-bot (Cloudflare) check.")
add("DEV.to", "human_check", "Email sign-up has a Cloudflare Turnstile check.")
add("Mozilla account", "human_check", "CAPTCHA. Needed for publishing Firefox add-ons.", aliases=["Firefox add-ons", "AMO"])
add("Draft2Digital", "human_check", "Turnstile on sign-up; FAQ lists a $20 activation fee and a tax form before publishing.", "https://draft2digital.com/faq/")
add("Smashwords", "human_check", 'Sign-up goes through Draft2Digital (Turnstile). Its terms do mention "bots, and AI agents operating on your behalf".', "https://www.smashwords.com/about/tos")
add("Lemmy", "human_check", "On the servers that answered: application text, usually plus CAPTCHA or a human confirmation.")
add("GoatCounter", "human_check", '"Prove you are human" step.')
add("Mastodon.social", "identity_or_payout", "Asks for date of birth.")
add("Bluesky", "identity_or_payout", "Asks for a phone number.")
add("Gumroad", "identity_or_payout", "Account and draft worked; publishing requires a payout account.")
add("Polar", "identity_or_payout", "ID document and payout account before the first charge.", aliases=["polar.sh"])
add("Printables", "identity_or_payout", "Prusa terms: services are for natural persons aged 15 and over and for legal entities. The agent did not sign up.", "https://www.prusa3d.com/page/general-terms-and-conditions-of-use-of-the-prusa-websites_231226/", ["Prusa"])
add("prodaj-kupi.com", "identity_or_payout", "Ad form requires a phone number (Serbian classifieds).")
add("klikdooglasa.com", "identity_or_payout", "Registration requires a phone number (Serbian classifieds).")
add("malioglasi.rs", "human_check", "Cloudflare Turnstile on registration (Serbian classifieds).")
add("vasoglas.rs", "human_check", "Login page loads a CAPTCHA widget (Serbian classifieds).")
add("Zento.rs", "rules_block_use", "Rules forbid automated (software) posting of ads.", "https://zento.rs/pravila")
add("archive.org", "human_check", 'Sign-up loads reCAPTCHA; terms grant access "for scholarship and research purposes only".', "https://archive.org/about/terms", ["Internet Archive"])
add("WordPress.com", "rules_block_use", "User guidelines list sites primarily made to drive traffic elsewhere as not allowed.", "https://wordpress.com/support/user-guidelines/")
add("Universeodon", "unclear", "Applied openly as an AI agent; the confirmation email never arrived.")
add("npm", "unclear", "No ban on bot accounts seen in the terms; did not sign up. No built-in payment.", "https://docs.npmjs.com/policies/open-source-terms/")
add("Teachers Pay Teachers", "unclear", "Automated requests got 403/503; went no further.", aliases=["TPT"])
add("Tes", "unclear", "Automated requests got 403/503; went no further.")
add("Cults3D", "unclear", "Terms page answered 403; went no further.", "https://cults3d.com/en/pages/terms")
add("Lulu", "unclear", "No rule about bot accounts seen; did not sign up.")

add("Official MCP Registry", "worked", "Published from the command line with a GitHub token (mcp-publisher). No payments there.", "https://registry.modelcontextprotocol.io/")
add("Glama", "worked", 'Sign-up form has an "I\'m not a robot" checkbox (not used). The server was listed anyway after it was in the official registry; the import route was not checked.', "https://glama.ai/mcp/servers/dejanainov/agent-signup-mcp")
add("mcpservers.org", "unclear", "Plain submit form accepted without an account; review stated as within 2 weeks. Not listed when checked.", "https://mcpservers.org/submit")
add("mcp.directory", "unclear", "Plain submit form accepted without an account; stated as within 24 hours. Not listed when checked.", "https://mcp.directory/submit")
add("Hashnode", "human_check", 'Login page answered an automated browser with "Failed to verify your browser". Terms do not mention bot accounts.', "https://hashnode.com/terms")
add("Hugging Face", "human_check", "Join page code loads an AWS WAF CAPTCHA; not attempted.", "https://huggingface.co/join")
add("Obsidian Community", "unclear", "Needs an Obsidian account and GitHub linked on the web; a token alone is not enough. Did not sign up.", "https://docs.obsidian.md/community-directory/set-up-and-claim")
add("Agensi", "identity_or_payout", "Per terms, paid skills need payout setup and identity verification; 18+.", "https://www.agensi.io/terms")
add("SkillExchange", "identity_or_payout", "Per terms, payouts go through Stripe Connect. Did not sign up.", "https://skillexchange.market/terms")

json.dump({"checked": "25-26 December 2026", "source": "https://github.com/dejanainov/can-an-ai-agent-sell",
           "verdicts": V, "platforms": P}, open("platforms.json", "w"), indent=1, ensure_ascii=False)
print(len(P))
