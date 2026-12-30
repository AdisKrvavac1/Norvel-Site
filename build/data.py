"""All site copy lives here. Edit text, then run: python3 build/build.py"""

SITE = {
    "name": "Norvel",
    "url": "https://norvelstudio.com",
    "email": "hello@norvelstudio.com",
    "tagline": "Design & technology studio",
    "description": "Norvel is a senior-led design & technology studio for brand identity, web design, Webflow development, SaaS products and native Apple apps, using AI for speed and senior judgment for every decision. For US and European teams.",
    "socials": [("LinkedIn", "https://www.linkedin.com/company/norvel-studio"), ("Instagram", "https://www.instagram.com/norvelstudio/")],
}

HERO = {
    "eyebrow": "AI-native design studio",
    "line1": "Senior design.",
    "line2": "Shipped at AI speed.",
    "sub": "We design and build brands and websites faster by combining senior creative judgment with AI-accelerated execution.",
    "intro": "Norvel is an independent design & technology studio. One senior lead, from first sketch to a live product. No hand-offs, no bloat.",
}

PROBLEM = {
    "eyebrow": "The problem",
    "title_a": "Your company moves fast.",
    "strike": "",
    "title_b": "Your website should too.",
    "lead": "Too many teams wait months for a site, lose the idea somewhere between six people, and launch something that’s already behind the product. Norvel exists to close that gap.",
    "rows": [
        ("Months of meetings before a single pixel", "5", "Service pillars, one point of contact"),
        ("Layers of account managers between you and the work", "5+", "Years of senior experience"),
        ("Strategy, design and build split across vendors", "1", "Point of contact, end to end"),
    ],
}

MODEL = {
    "eyebrow": "The Norvel model",
    "title": "AI-native by design",
    "lead": "Most studios bolt AI onto old workflows and call it innovation. We rebuilt the whole process around it — AI is the operating system, not an add-on.",
    "principles": [
        ("AI is the foundation, not a feature",
         "Every workflow, every decision and every layout is shaped by AI from the start — not patched on after the fact."),
        ("Explore more of the creative space",
         "We prototype, test and iterate on more directions in a day than a traditional agency covers in a sprint."),
        ("A senior designer stays in the loop",
         "AI generates. People direct, review and own. The judgment that matters is never outsourced to a model."),
        ("Built for what’s next",
         "We don’t just use today’s tools — we keep evolving the process as the technology moves. The studio gets better every week."),
    ],
}

SERVICES = {
    "eyebrow": "Services",
    "title": "What we do best",
    "items": [
        ("Brand & Identity",
         "Identities that hold up everywhere — from a favicon to a billboard — built as systems, not one-off logos.",
         ["Logo & mark systems", "Visual language & guidelines", "Type, colour & motion principles", "Brand assets & templates"]),
        ("Web Design",
         "Websites designed around what your visitors need to understand, feel and do — then prototyped before a line of code.",
         ["UX structure & information architecture", "Responsive UI design", "Interactive prototypes", "Design systems for the web"]),
        ("Webflow Development",
         "Production-grade Webflow builds: fast, accessible, CMS-driven and easy for your team to run after launch.",
         ["Webflow & custom code", "CMS architecture", "GSAP & scroll interactions", "SEO, performance & analytics"]),
        ("SaaS Products",
         "Custom SaaS products and web platforms — scoped as an MVP, designed with care and shipped to production. We also build and run our own products.",
         ["Product strategy & MVP scope", "Product & dashboard UI design", "Full-stack web apps, portals & custom CMS", "Hosting, maintenance & iteration"]),
        ("Apple Platform Apps",
         "Native apps for iPhone, iPad, Mac, Apple Watch and Vision Pro, designed to Apple’s standards, built in Swift and taken through App Store review.",
         ["Native iOS & iPadOS apps", "macOS, watchOS & visionOS", "SwiftUI design systems & widgets", "App Store launch & updates"]),
    ],
}

# Client work that is still in development: shown as a teaser card only (no case study, no screenshots).
IN_DEVELOPMENT = [
    {
        "slug": "mtto-platform",
        "name": "MTTO Digital Platform",
        "client": "MTTO",
        "summary": "Public-sector digital platform",
        "category": "SaaS Products",
        "card": "A new digital platform for MTTO — public information, documents and services in one place. Currently in development; the full story follows at launch.",
        "status": "In development",
    },
]

PERSONAS = {
    "eyebrow": "Pick the one that’s you",
    "title": "Who we work with",
    "lead": "Same playbook, three different shapes of client. Find yourself below.",
    "items": [
        ("I’m a marketing team", "The design & web team your marketing team doesn’t have.",
         "Landing pages, campaigns and site updates shipped in days, not quarters — without waiting on a dev backlog."),
        ("I’m a founder", "From idea to a brand and site that look funded.",
         "Positioning, identity and a launch-ready Webflow site, built by a senior designer who moves at startup speed."),
        ("I’m a growing company", "A senior creative partner, on call.",
         "Rebrands, design systems and ongoing web work with a dedicated partner who already knows your brand."),
    ],
}

FAQS = {
    "eyebrow": "FAQ",
    "title": "Questions we often get",
    "aside": "Can’t find what you’re looking for? Write to us — we reply within one business day.",
    "items": [
        ("How fast can you start?",
         "Usually within one to two weeks. Smaller projects like a landing page can often start the same week."),
        ("What does “AI-native” mean for my project?",
         "AI speeds up research, exploration and production, so we can show you more directions earlier. Every decision, review and final output is still made by a senior designer."),
        ("Which tools do you work with?",
         "Figma for design, Adobe Creative Cloud for brand and illustration, Webflow for development, and GSAP for motion — plus AI tools across the whole process."),
        ("Do you only build in Webflow?",
         "Webflow is our default because it gives your team full control after launch. For special cases we also deliver custom-coded static sites."),
        ("Can you handle both branding and the website?",
         "Yes — that’s the point. Brand, web design, Webflow development, SaaS products and native Apple apps are five equal pillars, led by one senior designer so nothing gets lost in hand-offs."),
        ("Where are you based?",
         "We’re a remote-first studio working with clients in the US and Europe, across time zones."),
    ],
}

CTA = {
    "title": "Let’s build what’s next",
    "copy": "A new identity, a website, a product or an Apple app: tell us what you’re working on and we’ll come back with a plan within one business day.",
    "button": "Start a project",
}

FOOTER = {
    "title_a": "Open for new projects",
    "title_b": "& partnerships",
    "copy": "Reach out with your idea — let’s build something remarkable.",
}

PROJECTS_PAGE = {
    "title": "Selected work",
    "lead": "Websites, Webflow builds and campaigns for venture firms, AI products and consumer brands.",
}

# Images live in public/assets/work/<slug>/01.jpg, 02.jpg ... (01 = cover).
# A walkthrough.mp4 in the same folder is shown automatically.
# "fallback" is placeholder artwork used only while a project has no images yet.
PROJECTS = [
    {
        "slug": "hp-workforce-experience",
        "name": "HP Workforce Experience",
        "summary": "Complete website design",
        "category": "Web Design",
        "url": "https://workforceexperience.hp.com/",
        "card": "A complete website for HP’s AI-driven digital employee experience platform — from homepage to platform, offerings, partners and resources.",
        "intro": "HP Workforce Experience Platform (WXP) helps IT teams prevent device and software issues, manage their fleets and improve employee experience across every OS and app. The brief: one website that explains a complex enterprise platform and serves IT leaders, partners and buyers alike.",
        "client": "HP",
        "role": "Website design — full site",
        "tools": "Figma",
        "approach": "We designed the complete site as a system: a light, airy hero with isometric product illustrations, real dashboard UI to show the product rather than describe it, and a strong light/dark section rhythm that keeps long enterprise pages easy to scan.",
        "steps": [("Structure", "Map platform, offerings, partners and resources into a clear, scalable architecture."),
                  ("Show the product", "Use real interface components and illustrations to make an abstract platform tangible."),
                  ("Systemise", "Build page templates and components that cover every section of the site.")],
        "result": "A cohesive enterprise website across platform, offerings, partners and resources — clear for IT teams, credible for buyers and built to grow with the product.",
        "fallback": "ui",
    },
    {
        "slug": "gyde-health",
        "name": "Gyde",
        "summary": "Website design & Webflow build",
        "category": "Web Design · Webflow",
        "url": "https://www.gydehealth.ai/",
        "card": "Brand-forward website for the first AI-native brokerage for insurance agencies — designed and built in Webflow.",
        "intro": "Gyde partners with Medicare and Employee Benefits agencies, bringing AI tools, back-office support and growth capital to ambitious agency owners. The website had to introduce a brand-new category and explain two products — the Gia assistant and GydeOS — to a very specific audience.",
        "client": "Gyde Health",
        "role": "Website design, Webflow development",
        "tools": "Figma, Webflow",
        "approach": "A confident red brand, an elegant serif for headlines and a large brand mark set the tone. Product sections show Gia as real conversations and GydeOS as tabbed interface views, so agency owners can see exactly how the product works.",
        "steps": [("Position", "Lead with a clear belief and the problem agencies face."),
                  ("Demonstrate", "Turn product features into conversations and interface previews."),
                  ("Build", "Develop the site in Webflow with scroll-based motion and a resources section.")],
        "result": "A launch-ready Webflow site that explains a new category in a single scroll — from belief and problem to product, impact, backers and partnership.",
        "fallback": "ui",
    },
    {
        "slug": "playground",
        "name": "Playground",
        "summary": "Website design & Webflow build",
        "category": "Web Design · Webflow",
        "url": "https://playground.com/",
        "card": "Marketing site for the AI design studio for everyone — playful, colourful and built in Webflow.",
        "intro": "Playground is an AI design tool used by millions of creators to make logos, stickers, T-shirts, posters and social graphics. The website needed to feel as fun as the work people make with it, while staying simple enough for first-time designers.",
        "client": "Playground",
        "role": "Website design, Webflow development",
        "tools": "Figma, Webflow",
        "approach": "A calm, minimal canvas lets the user-made artwork do the talking: stickers and merch float around a clean hero, gradient type adds energy, and interactive sections show templates and the prompt-to-design flow in action.",
        "steps": [("Canvas", "Keep the layout quiet so the colourful artwork stands out."),
                  ("Play", "Add floating artwork, gradient type and interactive carousels."),
                  ("Build", "Ship it in Webflow with smooth, performant interactions.")],
        "result": "A light, playful marketing site that makes AI design feel approachable — and shows what’s possible before anyone signs up.",
        "fallback": "poster",
    },
    {
        "slug": "lightspeed",
        "name": "Lightspeed",
        "summary": "Website design",
        "category": "Web Design",
        "url": "https://lsvp.com/",
        "card": "Website design for a multi-stage venture firm built around one idea: possibility grows the deeper you go.",
        "intro": "Lightspeed Venture Partners backs founders from seed to late stage and has been an early partner to many of today’s leading AI companies. The site had to express the firm’s philosophy of depth while giving founders, LPs and press a clear way into companies, team and stories.",
        "client": "Lightspeed Venture Partners",
        "role": "Website design",
        "tools": "Figma",
        "approach": "Soft gradients, layered imagery and oversized display type create a sense of depth as you scroll, while portfolio logos, founder spotlights and stories are organised into calm, scannable grids.",
        "steps": [("Narrative", "Translate the “deeper you go” philosophy into the scroll experience."),
                  ("Content", "Give portfolio, founders and stories a clear structure."),
                  ("Scale", "Design templates that hold a constant stream of new stories.")],
        "result": "A venture website that feels editorial rather than corporate — with room for portfolio, founder spotlights and an ever-growing newsfeed.",
        "fallback": "identity",
    },
    {
        "slug": "a16z",
        "name": "a16z",
        "summary": "Design collaboration",
        "category": "Design Collaboration",
        "url": "https://a16z.com/",
        "card": "Design collaboration with Andreessen Horowitz on a cinematic, video-led web experience.",
        "intro": "Andreessen Horowitz (a16z) is one of the most recognised venture firms in technology. We collaborated with the a16z team on design for its web presence — a bold, cinematic experience built around the message “It’s time to build”.",
        "client": "Andreessen Horowitz",
        "role": "Design collaboration",
        "tools": "Figma",
        "approach": "Full-screen video storytelling carries the page, with restrained interface elements and gold display type that let the footage set the mood.",
        "steps": [("Collaborate", "Work alongside the in-house team on direction and details."),
                  ("Frame", "Design a quiet interface layer around full-screen video."),
                  ("Refine", "Polish typography, motion and responsive behaviour.")],
        "result": "A cinematic, unmistakably a16z experience that puts the stories of builders front and centre.",
        "fallback": "orbit",
    },
    {
        "slug": "gtm10-awards",
        "name": "GTM10 Awards",
        "video_link": "https://www.linkedin.com/posts/stefan-bader_two-years-in-and-the-gtm10-awards-keep-surprising-ugcPost-7469746847893573634-4jeL",
        "video_embed": "https://www.linkedin.com/embed/feed/update/urn:li:ugcPost:7469746847893573634?compact=1",
        "summary": "Billboards for the Nasdaq Tower, Times Square",
        "category": "Out-of-home · Billboards",
        "url": "",
        "card": "Billboard designs for the GTM10 Awards winners, shown on the Nasdaq Tower in Times Square.",
        "intro": "The GTM10 Awards, powered by Cello and Lightspeed, recognise the top go-to-market operators in software across marketing, sales, growth, customer success and partnerships. Winners are celebrated on the Nasdaq Tower billboard in Times Square.",
        "client": "GTM10 Awards (Cello & Lightspeed)",
        "role": "Billboard design",
        "tools": "Figma, Adobe Creative Cloud",
        "approach": "Designing for one of the most famous screens in the world means designing for distance and speed: bold type, high contrast and a layout that reads in seconds from street level.",
        "steps": [("Format", "Design to the Nasdaq Tower’s tall digital canvas."),
                  ("Legibility", "Keep names and titles readable from the street."),
                  ("Series", "Create a flexible template for every winner.")],
        "result": "A series of billboards that put GTM leaders on the Nasdaq Tower in Times Square.",
        "fallback": "pending",
    },
    {
        "slug": "ture-hercegovine",
        "name": "Ture Hercegovine 3D",
        "summary": "Our own product: a free 3D trail map of Herzegovina",
        "category": "Norvel Product · 3D",
        "url": "https://ture.norvelstudio.com/",
        "card": "55 hiking, cycling, water and culture routes on real 3D terrain, with live weather and hazard warnings. Designed and built by Norvel, free for everyone.",
        "intro": "Herzegovina has some of the wildest mountains in the Balkans, but its routes are scattered across club websites, PDFs and flat maps. Ture Hercegovine puts 55 of them on one 3D map that opens in the browser. You see the ridge before you climb it: how steep it gets, where the water is and what the weather is doing up there right now.",
        "client": "Norvel, own product",
        "role": "Concept, product design, 3D, development",
        "tools": "Three.js, WebGL, GLSL, open geodata",
        "extra_facts": [("Version", "1.1, December 2026"), ("Price", "Free for public use")],
        "approach": "Trail maps usually ask you to read contour lines. We wanted people to understand a mountain at a glance, so the terrain does the explaining. Everything around it stays quiet: one list, one card, one button that flies you along the route.",
        "steps": [
            ("Real terrain", "Elevation data and satellite imagery become a 3D model of the whole region. Mountains such as Prenj and Čvrsnica lift out as detailed blocks you can turn in your hand."),
            ("Routes with context", "Each route has a description, distance, ascent, elevation profile and key points, and most have a GPX file. Steepness shows in colour as the camera flies along it."),
            ("Safety on the map", "Live forecasts by area and altitude, flash-flood and avalanche-terrain warnings, and known mine-suspected areas, with a clear note that the official BHMAC maps always come first."),
        ],
        "benefits_title": "What people get from it",
        "benefits": [
            ("Hikers and cyclists", "Judge a route honestly before leaving home: ascent, steepness, current conditions and, for most routes, a GPX track for the watch or phone."),
            ("Visitors", "Discover places beyond Mostar and Kravica. No app to install and no account to create."),
            ("Guides, hosts and clubs", "Send guests a link that opens one exact route or mountain in 3D."),
        ],
        "result": "Version 1.1 is live and free for public use: 55 routes and six mountains in 3D, on desktop and phone. The interface is in Bosnian for now, and we keep developing it with new routes, better data and feedback from local mountaineers.",
        "fallback": "pending",
    },
    {
        "slug": "faction",
        "name": "Faction",
        "summary": "Complete website design",
        "category": "Web Design",
        "url": "https://www.faction.vc/",
        "card": "A bold, story-driven website for an early-stage blockchain venture fund — collage, illustration and motion all the way down.",
        "intro": "Faction is an early-stage blockchain venture fund backing builders across the crypto stack, from base layers to applications. The website had to feel as unconventional as the founders it backs, while still presenting the fund, its portfolio and its team clearly.",
        "client": "Faction (blockchain venture fund)",
        "role": "Complete website design",
        "tools": "Figma, Adobe Creative Cloud",
        "approach": "Instead of a standard VC template, the site tells a story as you scroll: a collage of internet and crypto culture breaks open around the Faction mark, the page lifts off through the clouds, and lands in an illustrated neon city that introduces the fund.",
        "steps": [("Identity", "Build a collage-and-graffiti visual world around the Faction mark."),
                  ("Story", "Turn the scroll into a journey, from launch to the city."),
                  ("Substance", "Present thesis, portfolio, exits and team without losing the edge.")],
        "result": "A venture website that stands out in a category full of lookalike templates.",
        "fallback": "pending",
    },
    {
        "slug": "epic-cleantec",
        "name": "Epic Cleantec",
        "summary": "Website design & 3D water-flow animation",
        "category": "Web Design · 3D",
        "url": "https://epiccleantec.com/",
        "card": "A website for the onsite water-reuse company, led by an animated 3D flow of water through the building loop.",
        "intro": "Epic Cleantec builds decentralized systems that turn a building’s wastewater into recycled water, recovered heat energy and soil amendments — cutting water demand and utility fees by up to 95%. The website explains that technology to developers, building owners and campuses.",
        "client": "Epic Cleantec",
        "role": "Website design, 3D animation",
        "tools": "Figma, 3D & motion",
        "approach": "Water reuse is hard to picture, so the hero shows it: a 3D stream of water flows in, loops through the building and comes back clean — the product idea told in one continuous motion, in the brand’s blue-to-green palette.",
        "steps": [("Story", "Turn the reuse cycle into one continuous water flow."),
                  ("Motion", "Model and animate the stream in 3D, looping seamlessly."),
                  ("Clarity", "Back the motion with clear stats, audiences and next steps.")],
        "result": "A clean-tech website whose hero explains the product before a single line is read.",
        "fallback": "pending",
    },
    {
        "slug": "lagunitas",
        "name": "Lagunitas",
        "summary": "Website design",
        "category": "Web Design",
        "url": "https://www.lagunitas.com/en-us/",
        "card": "A loud, irreverent website for the Petaluma brewery — beers, taproom and merch with plenty of attitude.",
        "intro": "Lagunitas Brewing Company is a Petaluma, California brewery known for its IPAs and its irreverent voice. The website brings together the beer line-up, the taproom, events and merch.",
        "client": "Lagunitas Brewing Company",
        "role": "Website design",
        "tools": "Figma",
        "approach": "Bold condensed type, torn-paper textures, brushed red accents and product-forward can photography give the site the same attitude as the brand.",
        "steps": [("Voice", "Let the brand’s humour lead the layout and copy."),
                  ("Product", "Make the cans the heroes of every section."),
                  ("Visit", "Give the taproom and events a clear path.")],
        "result": "A website that sounds and looks like Lagunitas — loud, fun and built around the beer.",
        "fallback": "poster",
    },
    {
        "slug": "hello-cake",
        "name": "Hello Cake",
        "summary": "E-commerce design",
        "category": "E-commerce",
        "url": "https://hellocake.com/",
        "card": "A bright, stigma-free online store for a fast-growing sexual wellness brand.",
        "intro": "Hello Cake is a sexual wellness brand on a mission to make the category easy, open and fun. The online store needed to feel friendly and approachable while making it simple to browse products and buy.",
        "client": "Hello Cake",
        "role": "E-commerce design",
        "tools": "Figma",
        "approach": "Bright product photography, a bold colour palette and clean product cards keep the experience playful and shoppable, with reviews and guarantees building trust along the way.",
        "steps": [("Tone", "Strike a friendly, stigma-free tone throughout."),
                  ("Shop", "Make browsing and adding to cart effortless."),
                  ("Trust", "Surface reviews, press and guarantees.")],
        "result": "A confident, product-first store that makes a sensitive category feel easy.",
        "fallback": "mobile",
    },
]


# ---------------------------------------------------------------- inner pages

ABOUT_PAGE = {
    "eyebrow": "About Norvel",
    "title": "A studio built for how work gets done now",
    "lead": "Norvel is an independent design & technology studio. We bring brand, web design, Webflow development, SaaS products and native Apple apps under one senior lead — and run the whole process on AI, so you get more thinking, faster, without losing the craft.",
    "story_title": "Why Norvel exists",
    "story": [
        "Great brands and websites still need taste, judgment and care. What they no longer need is months of meetings, layers of account managers and three vendors who never talk to each other.",
        "So we built a studio around a simple idea: keep the senior people close to the work, and let AI handle the heavy lifting. The result is a tighter loop between your idea and a finished, live product.",
    ],
    "process_title": "How we work",
    "process": [
        ("Discover", "We learn your business, your audience and what success looks like — usually in a single focused workshop."),
        ("Explore", "AI-assisted research and rapid exploration put many directions on the table in days, not weeks."),
        ("Design", "A senior designer takes the strongest direction and turns it into a precise, considered system."),
        ("Build", "We build in the right stack for the job: Webflow for marketing sites, full-stack for products, Swift for Apple apps."),
        ("Launch & grow", "We ship, measure and keep improving — as a one-off project or an ongoing partner."),
    ],
}

SERVICES_PAGE = {
    "eyebrow": "Services",
    "title": "Five pillars, one point of contact",
    "lead": "Brand, web design, Webflow development, SaaS products and native Apple apps are equal parts of what we do. Take one, or let us handle everything end to end.",
    "engage_title": "Ways to work with us",
    "engagements": [
        ("Project", "A defined scope with a clear timeline — a new identity, a website or a launch.", ["Fixed scope & timeline", "Weekly check-ins", "Full handover at launch"]),
        ("Retainer", "A set number of design and development hours every month, for teams that ship continuously.", ["Priority turnaround", "Monthly planning", "Pause or scale anytime"]),
        ("Embedded partner", "A senior-led design and development team on call, embedded in your workflow.", ["One point of contact", "Works in your tools", "Strategy + execution"]),
    ],
}

TESTIMONIALS_PAGE = {
    "eyebrow": "Clients",
    "title": "Trusted by teams building what’s next.",
    "lead": "From AI-driven enterprise platforms to venture firms and consumer brands — who we’ve designed for, and what we shipped.",
}

# Real client quotes only (name, role, company, optional "url" to the source, e.g. a LinkedIn recommendation).
# The "In their words" section appears automatically once this list has entries.
TESTIMONIALS = [
    # {"quote": "…", "name": "Full Name", "role": "Title", "company": "Company", "url": "https://www.linkedin.com/in/…"},
]

CONTACT_PAGE = {
    "eyebrow": "Contact",
    "title": "Let’s talk about your project",
    "lead": "Tell us what you’re working on. We reply within one business day with next steps — usually a short call and a rough plan.",
    # Paste a Formspree / Web3Forms endpoint here to receive submissions directly.
    # Left empty, the form opens the visitor's email app with everything pre-filled.
    "form_endpoint": "",
    "services": ["Brand & Identity", "Web Design", "Webflow Development", "SaaS Products", "Apple Platform Apps", "Not sure yet"],
    "budgets": ["Under $5k", "$5k – $15k", "$15k – $40k", "$40k+"],
    "details": [("Email", "hello@norvelstudio.com"), ("Response time", "Within one business day"), ("Location", "Remote-first · US & Europe")],
}

# ---------------------------------------------------------------- service landing pages
SERVICE_PAGES = [
    {
        "slug": "apple-apps",
        "pillar": "Apple Platform Apps",
        "title": "Native apps for every Apple device",
        "seo_title": "iOS & macOS App Development — Native Apps for iPhone, iPad, Mac & Apple Watch | Norvel",
        "description": "Norvel designs and builds native Apple apps in Swift and SwiftUI — iPhone, iPad, Mac, Apple Watch and Vision Pro — from first prototype to App Store launch.",
        "lead": "iPhone, iPad, Mac, Apple Watch and Vision Pro. A senior designer leads your app from first prototype to App Store review, built natively in Swift.",
        "intro": "People expect apps on Apple devices to feel like they belong there: instant, fluid, private and accessible. We design to Apple’s Human Interface Guidelines with your brand on top, build natively in Swift and SwiftUI so one codebase can reach every screen, and take care of TestFlight, review and launch.",
        "cover": "mtto-platform",
        "deliverables": [
            ("Product & UX", "Flows and prototypes for each device, so the app feels native on iPhone, iPad, Mac and wrist."),
            ("Native UI in SwiftUI", "A SwiftUI component system in your brand — with Dynamic Type, Dark Mode and VoiceOver built in."),
            ("Swift engineering", "Clean, tested Swift with SwiftData, CloudKit sync, notifications and the APIs your app needs."),
            ("Widgets & extensions", "Home Screen and Lock Screen widgets, Live Activities, watch complications and App Intents."),
            ("Payments & accounts", "StoreKit subscriptions, Apple Pay and Sign in with Apple, set up properly from day one."),
            ("Launch & care", "TestFlight betas, App Store listing and review, then updates for every new OS release."),
        ],
        "process": [
            ("Discover", "Define the users, the core job of the app and which Apple devices matter for version 1."),
            ("Prototype", "Clickable prototypes on real devices — tested early, before engineering starts."),
            ("Build", "Native Swift development in short cycles, with TestFlight builds every week."),
            ("Launch & grow", "App Store submission, launch support and a roadmap of updates."),
        ],
        "work": [],
        "faqs": [
            ("Do you build native or cross-platform apps?", "Native first. We build in Swift and SwiftUI, which gives the best performance, the newest Apple features on release day and a single codebase across iPhone, iPad, Mac, Apple Watch and Vision Pro."),
            ("Which Apple devices can you support?", "iPhone, iPad, Mac, Apple Watch and Apple Vision Pro. We help you decide which devices belong in the first release and which can follow."),
            ("Do you handle App Store submission?", "Yes. We prepare the App Store listing, privacy details and screenshots, run TestFlight betas and take the app through review."),
            ("Can you design the app if we already have developers?", "Yes. We can deliver the design and a SwiftUI component system for your team, or design and build the whole app."),
            ("How long does a first version take?", "It depends on scope. We start by cutting the idea down to a focused first release, then give you a timeline before development starts."),
        ],
    },
    {
        "slug": "saas-products",
        "pillar": "SaaS Products",
        "title": "SaaS products and web platforms, from MVP to production",
        "seo_title": "SaaS Product Design & Development — MVPs, Web Apps & Platforms | Norvel",
        "description": "Norvel designs and builds SaaS products and custom web platforms: MVP scoping, product UI, full-stack web apps, portals and custom CMS — hosted and maintained.",
        "lead": "We turn product ideas into working software — a focused MVP first, then a platform your users and your team can rely on.",
        "intro": "Most product projects fail on scope, not on code. We start by cutting an idea down to the smallest version that proves its value, design it properly, and ship it to production in weeks. The same senior team that designs the interface builds the app behind it — and we run our own SaaS products, so we know what it takes to keep one alive after launch.",
        "cover": "mtto-platform",
        "deliverables": [
            ("MVP scope", "A clear first release: the users, the jobs to be done and the features that matter — nothing more."),
            ("Product design", "Flows, dashboards and a component system designed for real data and real users."),
            ("Full-stack build", "Web apps, portals and APIs with authentication, roles and the integrations you need."),
            ("Custom CMS & content", "Editorial tools, document centres and registers built around how your team works."),
            ("Hosting & DevOps", "Production hosting, backups, monitoring and a release process you can trust."),
            ("Iteration & support", "Ongoing improvements based on usage, feedback and new requirements."),
        ],
        "process": [
            ("Scope", "Workshops to define users, goals and the smallest valuable first release."),
            ("Design", "Clickable prototypes reviewed with real users and stakeholders."),
            ("Build & ship", "Weekly releases to a staging environment, then a calm launch to production."),
            ("Grow", "Measure, learn and extend the product release by release."),
        ],
        "work": ["mtto-platform"],
        "faqs": [
            ("Can you build an MVP for our idea?", "Yes. We scope the smallest version that proves the idea, design it and ship it to production — usually in weeks, not months."),
            ("Do you build platforms for the public sector?", "Yes. We are currently building a digital platform for a public institution, with a custom CMS, document management and public services."),
            ("Who hosts and maintains the product?", "We can host, monitor and maintain it for you, or hand it over to your team with documentation."),
            ("Do you build your own products?", "Yes — we build and run our own SaaS products, which keeps our product thinking practical."),
        ],
    },
    {
        "slug": "webflow-development",
        "pillar": "Webflow Development",
        "title": "Webflow development studio for fast, scalable marketing sites",
        "seo_title": "Webflow Development Agency — Custom Webflow Sites & CMS | Norvel",
        "description": "Norvel builds production-grade Webflow websites: custom code, CMS architecture, GSAP interactions, SEO and performance — handed over so your team can run it.",
        "lead": "We build Webflow sites that are fast, accessible and easy for your marketing team to run — from a single launch page to a full CMS-driven website.",
        "intro": "Webflow gives marketing teams something most websites never do: the freedom to publish without waiting on developers. We make sure that freedom doesn’t come at the cost of quality. Every build is structured with a clean class system, a CMS that matches how your team actually publishes, and the custom code and motion that make a site feel considered.",
        "cover": "gyde-health",
        "deliverables": [
            ("Webflow build", "Pixel-accurate development from Figma, responsive across every breakpoint."),
            ("CMS architecture", "Collections, references and templates designed around your content model."),
            ("Interactions & motion", "Webflow interactions and GSAP / ScrollTrigger where native tools stop."),
            ("Custom code & integrations", "Forms, analytics, HubSpot, Memberstack, APIs and anything in between."),
            ("SEO & performance", "Semantic markup, metadata, structured data, image optimisation and Core Web Vitals."),
            ("Handover & training", "A documented style guide and a walkthrough so your team owns the site."),
        ],
        "process": [
            ("Audit & plan", "We review the design, content and integrations, then map the CMS and page templates."),
            ("Build", "Components first, then pages — reviewed in a staging link you can click through every week."),
            ("QA & launch", "Cross-browser and device testing, redirects, SEO checks, then a calm launch day."),
            ("Support", "Optional retainer for new pages, experiments and ongoing improvements."),
        ],
        "work": ["gyde-health", "playground"],
        "faqs": [
            ("Can you build in Webflow from our existing Figma designs?", "Yes. We regularly develop sites from designs made by in-house teams or other studios, and flag anything that needs adapting for Webflow early."),
            ("Can we migrate from WordPress to Webflow?", "Yes — we migrate content into the Webflow CMS, rebuild templates, and set up 301 redirects so existing search rankings are preserved."),
            ("Will our team be able to edit the site?", "That’s the point. We structure the CMS and components so marketers can publish pages and posts without breaking the design, and we train your team at handover."),
            ("Do you offer ongoing Webflow support?", "Yes, through a monthly retainer with a set number of hours for new pages, landing pages and improvements."),
        ],
    },
    {
        "slug": "web-design",
        "pillar": "Web Design",
        "title": "Website design that makes complex products easy to understand",
        "seo_title": "Website Design Agency for SaaS, AI & B2B Companies | Norvel",
        "description": "Strategic website design for SaaS, AI and B2B companies: information architecture, UX, UI design and interactive prototypes — by a senior, AI-native studio.",
        "lead": "We design websites around what your visitors need to understand, feel and do — then prototype everything before a line of code is written.",
        "intro": "Most websites fail for the same reason: they describe the company instead of answering the visitor’s questions. We start from those questions, structure the site around them, and design every section to move someone one step closer to a demo, a sign-up or a conversation. AI lets us explore far more directions early, so the final design is chosen — not settled for.",
        "cover": "hp-workforce-experience",
        "deliverables": [
            ("Information architecture", "Sitemap, page structure and user flows built around real buyer questions."),
            ("UX & wireframes", "Low-fidelity layouts to agree on structure and messaging before visuals."),
            ("UI design", "High-fidelity, responsive designs for desktop, tablet and mobile."),
            ("Interactive prototypes", "Clickable Figma prototypes for stakeholder reviews and user testing."),
            ("Web design system", "Tokens, components and page templates that keep the site consistent as it grows."),
            ("Developer handover", "Specs, assets and motion notes — or we build it ourselves in Webflow."),
        ],
        "process": [
            ("Discover", "A focused workshop on your audience, positioning, competitors and goals."),
            ("Structure", "Sitemap, page outlines and wireframes for the key templates."),
            ("Design", "Visual direction, then full UI design of every page and state."),
            ("Prototype & refine", "Clickable prototype, feedback rounds and final polish before build."),
        ],
        "work": ["hp-workforce-experience", "lightspeed", "lagunitas"],
        "faqs": [
            ("How long does a website design project take?", "A focused marketing site goes from brief to live in about two weeks. Larger sites ship in stages, with the first pages live in two weeks."),
            ("Do you also write the copy?", "We shape the messaging and page structure with you and write UX copy; for long-form copy we work with your team or a copywriter."),
            ("Can you redesign our site without hurting SEO?", "Yes. We keep URL structures where possible, plan redirects where not, and carry over metadata and structured data."),
            ("Do you design only for Webflow?", "No — our designs work on any platform. Webflow is simply our default when we build the site too."),
        ],
    },
    {
        "slug": "brand-identity",
        "pillar": "Brand & Identity",
        "title": "Brand identity systems built to work everywhere",
        "seo_title": "Brand Identity Design Studio — Logos & Visual Systems | Norvel",
        "description": "Brand identity design by Norvel: logo and mark systems, visual language, typography, colour, motion principles and brand guidelines built as a flexible system.",
        "lead": "Identities that hold up everywhere — from a favicon to a billboard — designed as systems, not one-off logos.",
        "intro": "A logo is only the entry point. What makes a brand recognisable is a consistent system of type, colour, layout, imagery and motion that anyone on your team can apply. We design that system with you, test it across real touchpoints — website, product, social, out-of-home — and document it so it stays consistent long after launch.",
        "cover": "lagunitas",
        "deliverables": [
            ("Brand strategy", "Positioning, personality and the core message the identity should carry."),
            ("Logo & mark system", "Primary logo, symbol, lockups and responsive variations."),
            ("Visual language", "Typography, colour palette, grids, imagery and graphic elements."),
            ("Motion principles", "How the brand moves on screen — transitions, logo animation, pacing."),
            ("Brand guidelines", "A clear, practical guide your team and partners can actually use."),
            ("Launch assets", "Social templates, presentation decks, signage and campaign assets."),
        ],
        "process": [
            ("Discover", "Interviews and a workshop to define what the brand stands for."),
            ("Explore", "AI-assisted exploration of many directions across marks, type and colour."),
            ("Refine", "One direction developed into a complete, tested identity system."),
            ("Roll out", "Guidelines, templates and launch assets across every touchpoint."),
        ],
        "work": ["lagunitas", "hello-cake", "a16z"],
        "faqs": [
            ("How many logo concepts will we see?", "We explore widely internally, then present two to three strong directions with rationale, applied to real touchpoints."),
            ("Can you refresh our existing brand instead of starting over?", "Yes. Often an evolution — sharper type, a clearer system, better guidelines — is the right move."),
            ("What files do we receive?", "Logo files in all formats (SVG, PNG, PDF), colour and type specs, guidelines, and editable templates."),
            ("Can you design the website as well?", "Yes. Brand, web design and Webflow development are handled by the same senior lead, so the identity carries straight into the site."),
        ],
    },
]

# ---------------------------------------------------------------- insights / blog
AUTHOR = {"name": "Adis Krvavac", "role": "Founder, Norvel Studio"}

POSTS = [
    {'slug': 'google-december-core-update-ai-clicks-search-console', 'title': "Google's December core update is done, and AI clicks are finally in Search Console. What to check in January", 'seo_title': 'December 2026 Core Update and AI Clicks in Search Console | Norvel', 'description': 'Google finished its December 2026 core update on 18 December, two weeks after adding clicks and CTR from AI Overviews and AI Mode to Search Console. A practical January checklist for marketing teams and founders: what to measure, what the data cannot tell you, and what to change on your site.', 'date': '2026-12-30', 'read': '6 min read', 'category': 'Web Design', 'excerpt': "For the first time you can see how many clicks your site gets from Google's AI answers. The same month, a core update reshuffled rankings for longer, more complex questions. Here is how to read both without overreacting.", 'body': [('p', "**TL;DR:** Two things changed in Google Search this month. On 1 December, Search Console started showing **clicks and click-through rate from AI Overviews and AI Mode**, not just impressions. And Google's December 2026 core update, released on 2 December, finished rolling out on 18 December. It focused on longer, more complex questions and on personalised results. If your traffic moved in December, do not redesign in a panic. Wait for clean data, compare the right date ranges, and look at which pages actually answer the questions your buyers ask. Then fix those pages."), ('h2', 'What Google actually changed'), ('p', 'Start with the facts, because a lot of the commentary this month has been guesswork.'), ('ul', ['**The core update.** According to the [Google Search Status Dashboard](https://status.search.google.com/incidents/AXrqxXXdtSjj3672ux7X), Google pre-announced the December 2026 core update on 24 November, released it on 2 December and marked the rollout complete on 18 December. Google says it focuses on how its systems understand and rank relevant content, including for longer and more complex questions, and on improving personalised results for people who have personalisation turned on. It applies to all locations and languages.', '**AI clicks and CTR.** In a [Search Central post on 1 December](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights), Google added clicks and average CTR to the generative AI performance reports for Search (which cover AI Overviews and AI Mode) and for Discover. Until now those reports only showed impressions.', '**AI query groups and impression share.** The Insights report gets a new Generative AI features card. It groups similar questions into top, trending up and trending down groups. For each group you see impressions and an **impression share**: the share of AI answers for that group that linked to your site at least once, shown as a range (0–20%, 20–40% and so on) for groups with more than 100 impressions. Google says this part is still rolling out.', '**Property groups.** If your Search Console account has verified web and platform properties for the same brand (YouTube, Instagram, TikTok, X), they are grouped into one overview of total Search performance and AI performance across all of them.']), ('p', 'One detail matters more than the rest. Google says it cannot show individual AI queries, because so many are one of a kind, and it has to meet its privacy standards. You get groups of questions, not the exact words people typed.'), ('h2', 'Why this matters if you run marketing or a startup'), ('p', 'For two years, the honest answer to "are AI answers sending us traffic?" has been "we can\'t really tell". Analytics tools guessed. Agencies sold dashboards built on estimates. Now there is a first-party number from Google itself.'), ('p', 'That changes the conversation in three ways.'), ('ol', ['**You can stop arguing from anecdotes.** If AI Overviews really are eating your clicks, the report will show impressions rising while clicks stay flat. If they are sending qualified visits, you will see that too.', "**You can see which topics you own.** Impression share by query group tells you where Google's AI answers already cite you and where a competitor gets the link. That is a content and positioning map, not just an SEO metric.", '**The core update and the new data arrived in the same month.** That is useful, because the update was aimed at exactly the kind of long, specific questions that trigger AI answers. You can now look at both sides of the same shift.']), ('h2', 'The trade-offs to be honest about'), ('p', 'New data is good news. It also comes with limits that will not appear in the screenshot your team shares on Slack.'), ('ul', ['**December is a bad month to judge anything.** A core update ran from 2 to 18 December, and late December traffic is distorted by holidays for most B2B sites. Comparing the last two weeks of December with the first two weeks of November will mislead you. Compare like with like, and give it until mid-January.', '**Groups are not keywords.** Query groups show themes, not exact phrases. That is a privacy choice by Google, and it means you still need judgment to turn a group into a page brief.', '**Impression share is a range, not a score.** "20–40%" is a direction, not a target to report to the board to one decimal place. Treat it like weather, not accounting.', '**The new card is still rolling out.** Some properties will see query groups and impression share later than others. If yours is missing, it is probably not broken.', '**Check how the numbers relate before you add them up.** The AI reports sit alongside your main Performance report. Until you have confirmed how they overlap for your property, do not add AI clicks on top of your total search clicks in a deck. It is an easy way to overstate results.']), ('h2', 'What the update rewards on your actual site'), ('p', "Google's own wording is about understanding and ranking relevant content for longer, more complex questions. For most business sites, that points to a few practical fixes. None of them are tricks."), ('ul', ['**Pages that answer one real question well.** A buyer asking "how long does it take to migrate a B2B site from WordPress to Webflow?" wants a page with a clear answer, the steps and the trade-offs. Not a generic services page that lists everything you do.', '**A homepage that says what you do in plain words.** If a person cannot tell what you sell in five seconds, a system summarising your site will struggle too. Our guide to [fixing your homepage hero](/insights/homepage-hero-first-five-seconds/) applies here directly.', '**Clean structure under the design.** One H1, real headings in order, descriptive titles, alt text, fast pages. This is the boring part of [web design](/services/web-design/) that decides whether a beautiful page can be read by people and machines alike.', '**A CMS your team can update.** Long, specific questions need many specific pages. If adding one requires a developer ticket, it will not happen. This is where a well-built [Webflow site](/services/webflow-development/) earns its keep: the marketing team can publish a new answer page in an afternoon without breaking the design system.']), ('h2', 'What to do next'), ('ul', ['**This week:** open Search Console, go to the generative AI performance report and note clicks, impressions and CTR for December. Do not act on it yet. Just get a baseline.', '**Mid-January:** compare a full post-update period (from 19 December onwards, once you have enough days) with an equivalent pre-update period. Look at pages, not the site total. Which pages lost ground, which gained, and what questions do they answer?', '**When the Insights card appears:** list your top AI query groups and their impression share. Mark the groups that match what you sell. Those with low share are your content brief for Q1.', '**Then fix the pages, not the whole site.** Rewrite the three to five pages that matter most so they answer one question clearly. A full redesign is only the answer if the structure itself is the problem, which is one of the [signs your startup has outgrown its website](/insights/signs-your-startup-has-outgrown-its-website/).']), ('p', 'If you want a senior second opinion on what your December numbers actually say, and which pages to fix first, [send us a note](/contact/). We will look at the site, tell you what we would change and what we would leave alone.')]},
    {'slug': 'css-wrapped-2026-what-marketing-sites-should-use', 'title': "Chrome shipped 33 new CSS features in 2026. Here's what your marketing site should actually use", 'seo_title': 'CSS Wrapped 2026: What Your Marketing Site Should Use Now | Norvel', 'description': "Google's CSS Wrapped 2026 lists 33 new CSS, HTML and UI features. Most are Chrome-only for now. A practical guide for marketing teams and founders: what to use today, what to add as an enhancement, and what to wait on.", 'date': '2026-12-23', 'read': '6 min read', 'category': 'Web Design', 'excerpt': 'Scroll effects, smarter colour and page transitions now need far less JavaScript. But most of the 33 features only work in Chrome. Here is how to use the new web without building a site that only works properly in one browser.', 'body': [('p', '**TL;DR:** On 8 December 2026 the Chrome team published CSS Wrapped 2026, its yearly list of new CSS, HTML and UI features. This year there are 33. A few already work in every modern browser and are worth using now, like scroll-driven animations and automatic text contrast. Most are still Chrome-only, so treat them as enhancements, never as the thing your page depends on. The real win for a marketing site is less JavaScript, faster pages and motion that does not fight the reader. Ask your team for a short list, not a rebuild.'), ('h2', 'What Google actually published'), ('p', 'The [CSS Wrapped 2026 post](https://developer.chrome.com/blog/css-wrapped-2026) on Chrome for Developers points to an [interactive site](https://chrome.dev/css-wrapped-2026/) with demos for every feature. The list keeps growing: 17 features in 2024, 22 in 2025 and 33 this year, which the team calls "still only a curated selection" of what shipped.'), ('p', 'The features sit in five groups: foundational UI components, dynamic interactions, layout and typography, CSS productivity, and next-gen APIs. The detail that matters most for a business site is the small label next to each one. On the CSS Wrapped site, roughly two thirds of the 33 carry the label **Limited availability**: they do not yet work in some of the most widely used browsers. Only a handful are marked **Baseline 2026**, which means they work in the latest Chrome, Edge, Firefox and Safari.'), ('p', 'That label is the whole story. A feature can be brilliant and still be the wrong thing to build your homepage on.'), ('h2', 'Use now: the features that work everywhere'), ('p', 'These are safe to design with today, because every current browser supports them.'), ('ul', ['**Scroll-driven animations.** The CSS Wrapped site notes they became Baseline in 2026. Elements can move, fade or fill as the reader scrolls, with no animation library and no scroll listeners. Less JavaScript on the page usually means a faster page, and the effect stays smooth on mid-range phones.', '**contrast-color().** You pass in a background colour and the browser returns black or white, whichever is more readable. Chrome shipped it in version 147 as part of Interop 2026, and it is Baseline across modern browsers. For brands with many coloured sections, campaign themes or user-chosen colours, this removes a whole class of unreadable buttons.', '**The alpha() colour function.** A small one: adjust the transparency of any brand colour without rewriting it. It keeps a design system tidy, which matters more than it sounds once three people are editing the same site.', '**Media state selectors.** Video can now be styled by its state (playing, paused, muted) in CSS alone. Useful for hero videos and product demos, where a clear muted badge or play state helps people who arrive with sound off.']), ('p', 'None of these will be noticed by your visitors as "new CSS". They will notice that the page loads quickly, the text is readable and the motion feels calm. That is the point.'), ('h2', 'Add as an enhancement: nice in Chrome, fine without it'), ('p', 'This is the bigger group, and the one where judgment matters. These features are worth adding where they make the experience better, as long as the page is complete without them.'), ('ul', ['**Scroll-triggered animations.** Start or stop a normal animation when an element enters a scroll range, using timeline-trigger and animation-trigger. It is the CSS version of the "animate when it comes into view" pattern most sites do with JavaScript today. Not Baseline yet.', '**Better page transitions.** Element-scoped view transitions (Chrome 147) and the :navigation-source selector (Chrome 156) make smooth transitions between a grid and a detail page much easier. A case study card can grow into the case study. The CSS Wrapped site is explicit that browsers without support simply fall back to the default cross-fade.', '**text-fit (Chrome 150).** Headlines that scale to fill the exact width of their container, without trial and error or measurement scripts. Lovely for big editorial headings. In other browsers the text just keeps its normal size.', "**Respecting the visitor's font size.** The new meta text-scale tag (Chrome 146) lets a site follow the font size people set in their operating system. Good for accessibility, but test it: a layout that only looks right at one text size will show its seams."]), ('p', 'The rule we use is simple. If a visitor in Safari would get a worse but complete page, the feature is an enhancement and can ship. If they would get a broken layout, missing content or a button they cannot see, it is not ready for that page.'), ('h2', 'The trade-offs to be honest about'), ('p', 'New platform features are good news. They also come with costs that rarely make it into the demo.'), ('ol', ["**Your visitors are not all on Chrome.** Many B2B buyers read on iPhones and Macs, which means Safari. A design that only works in Chrome can look finished in the review meeting and broken on the CEO's phone. Always check the review build in more than one browser.", '**Two experiences means more testing.** Every enhancement creates a "with" and a "without" version of the page. That is fine for a few well-chosen effects. It gets expensive if every section has its own Chrome-only trick.', '**Motion is not the message.** Scroll effects are easier than ever, which is exactly why sites are about to get noisier. Motion should explain something, as we argued in [how to explain a complex product in five seconds](/insights/explaining-complex-products-with-motion/). Respect reduced-motion settings, and keep your headline readable before anything moves, as in [the first five seconds of your homepage hero](/insights/homepage-hero-first-five-seconds/).', '**Platform support is not the same as tool support.** On a Webflow site, many of these features go in as custom code rather than native panel settings. That works well, but it should live in one documented place so your marketing team can still edit pages without breaking an effect they cannot see.']), ('h2', 'What this means for your next website project'), ('p', 'For most companies, the right move is not a rebuild. It is a short review of the site you have. Where is JavaScript doing a job CSS can now do? Which sections have colour or contrast problems that contrast-color() would fix? Which one page, usually the homepage or a key case study, would genuinely benefit from a better transition or scroll effect?'), ('p', 'If you are planning a new site in 2027, build these choices into the design system from the start. Decide which effects are core and which are enhancements, and write that down. It is the kind of decision we make early in our [web design](/services/web-design/) work and carry through to [Webflow development](/services/webflow-development/), so the site that launches is the site that was designed, in every browser.'), ('h2', 'What to do next'), ('ul', ['**This week:** open the [CSS Wrapped 2026 demos](https://chrome.dev/css-wrapped-2026/) with your designer or developer and mark each feature that touches your site as "use now", "enhancement" or "wait".', '**This month:** check your current site on an iPhone in Safari and in Chrome on a laptop, side by side. Note anything that looks different. That list is your real baseline.', '**Before your next redesign:** agree on a motion and browser-support policy in writing: which effects are allowed, which browsers must get the full experience, and who checks it before launch.']), ('p', 'If you want a senior second opinion on which of these features are worth it for your site, and which are just shiny, [send us a note](/contact/). We will tell you what we would use, what we would skip, and why.')]},
    {
        "slug": "app-store-group-purchases-team-subscriptions",
        "title": "Team subscriptions just arrived in the App Store. What SaaS teams should decide now",
        "seo_title": "App Store Group Purchases: What SaaS Teams Should Decide Now | Norvel",
        "description": "Since 14 December 2026, customers can buy up to 100 seats of an app subscription in one App Store purchase. What Group Purchases change for SaaS founders and product teams, the trade-offs, and the decisions to make before your users find the option themselves.",
        "date": "2026-12-16",
        "read": "6 min read",
        "category": "Apple apps",
        "excerpt": "One person can now buy seats for their whole team inside your iPhone app. A real new sales channel for SaaS, and a pricing and access decision you may already be making by default.",
        "body": [
            ("p", "**TL;DR:** On 14 December 2026 Apple switched on Group Purchases. A customer can now buy several seats of your auto-renewable subscription in one App Store purchase and invite up to 99 other people. It is on by default for subscriptions unless you changed the setting, and it needs StoreKit 2 and Xcode 27.3 to sell well. For SaaS teams with an Apple app, this is a new way to land small teams without a sales call. It also creates a second place where seats, prices and access live. Check your App Store Connect settings this week, then decide on purpose."),
            ("h2", "What Apple actually shipped"),
            ("p", "Apple announced it on its developer news page as [Scale your subscriptions with Group Purchases](https://developer.apple.com/news/scale-subscriptions-with-group-purchases). The details are in the StoreKit guide, [Supporting multiseat purchases in your app](https://developer.apple.com/documentation/storekit/supporting-multiseat-purchases-in-your-app). The short version:"),
            ("ul", [
                "**One purchase, many seats.** The buyer (Apple calls them the group purchaser) picks a group size, pays for every seat and invites people. Invited members are never billed. A group holds up to 100 people, including the buyer.",
                "**Same product, new setting.** There is no new product type. A multiseat subscription uses the same product ID as the individual plan, and the same subscription can sell both ways.",
                "**Two pricing models.** Per-seat pricing (the default) or volume discounts with up to five tiers, each cheaper per seat than the last.",
                "**Seats move with the team.** The buyer can add seats at any time, reduce them at the next renewal and remove members. Members can leave whenever they like. All seats renew together on one date.",
                "**Where it works.** Customers buy group subscriptions on iOS, iPadOS and macOS. The full multiseat API needs the 27.3 releases, and your app receives the access transactions on every Apple platform.",
            ]),
            ("p", "It sits next to Volume Purchasing, where an organisation buys seats in Apple Business or Apple School Manager and assigns them through device management. Both arrive in your app as the same kind of transaction, so most of the access code serves both. Apple walks through both in the WWDC26 session [Offer subscriptions to groups and organizations](https://developer.apple.com/videos/play/wwdc2026/391/)."),
            ("h2", "Why this matters for SaaS founders"),
            ("p", "Most B2B SaaS grows the same way. One person tries the product, likes it, and then has to get their team on it. On the web that means a pricing page, a team plan, a card, and often an email to sales. On iPhone, until now, the App Store sold to one person at a time. A team lead who loved your app had to send everyone off to subscribe separately, or leave the app for your website."),
            ("p", "Group Purchases close that gap. The person who already pays can turn into the person who pays for five, ten or forty colleagues, without leaving the app. For tools used by small teams (field crews, studios, clinics, agencies, coaching groups) that is a real new channel. It also suits products where the buyer is not the user, like a parent, a manager or an office lead."),
            ("p", "The volume tiers matter too. In Apple’s WWDC example, a 50-seat purchase brings the average price per seat down by about 20%. You can now reward bigger teams inside the App Store, with no custom quotes."),
            ("h2", "The trade-offs nobody puts on the slide"),
            ("p", "This is not free growth. Before you lean on it, be honest about four things."),
            ("ol", [
                "**Two seat systems.** If you already sell team plans on the web, you now have seats in your own billing and seats in the App Store. Someone has to decide which one wins when the same company shows up in both, and your admin screens have to show both clearly.",
                "**Invitations are a real product decision.** With Apple-hosted invitations, Apple runs the invite and acceptance flow. But every member needs an Apple Account in the buyer’s storefront and must accept on an Apple device. With developer-hosted invitations, members can join from any platform and any country, but your server becomes the source of truth. Apple then requires you to keep its seat records up to date through the App Store Server API and to check age-appropriateness with the Declared Age Range API.",
                "**Your pricing has to line up.** A group of 20 seats bought in the app should not look like a bargain or a rip-off next to your web team plan. Volume tiers in App Store Connect need the same thinking as the tiers on your pricing page.",
                "**The default may already be on.** Apple’s announcement says multiseat purchasing is on by default unless you previously adjusted the setting. If your app sells subscriptions, check what it currently allows before a customer finds out for you.",
            ]),
            ("p", "There are smaller details too. Offer codes don’t work with group purchases, though other subscription offers do. If Family Sharing is on, only the buyer can share their access with family; every other seat is for one person."),
            ("h2", "Which products should use it"),
            ("p", "A rough guide from how we scope [SaaS products](/services/saas-products/):"),
            ("ul", [
                "**Turn it on and design for it** if your app is mainly used on iPhone, iPad or Mac, your customers are small teams or groups, and most of your revenue already comes through the App Store.",
                "**Turn it on with developer-hosted invitations** if your product lives on the web as well, members use Android or a browser, or you need full control over who joins. Plan the server work before launch, not after.",
                "**Leave it off for now** if your team plans are sold by sales, need contracts or invoicing, or depend on admin features like SSO that live only on the web. A half-supported group plan is worse than none.",
            ]),
            ("p", "None of these is a technical decision alone. It touches pricing, onboarding, your admin experience and the way your brand explains plans. That is why we treat it as product design first and StoreKit work second."),
            ("h2", "What a good group flow looks like"),
            ("p", "Apple gives you the purchase and invitation plumbing. The experience around it is yours. Get these right:"),
            ("ul", [
                "**A clear plan choice.** Show individual and group pricing side by side, with the price per seat and the total. No API calculates the total for you, so the app has to add up the tiers itself, and it must be correct.",
                "**An obvious next step after purchase.** The buyer’s job is not done when they pay. Make inviting the team the very next screen.",
                "**A simple team view.** Who has a seat, who hasn’t joined, how many seats are free. If you use Apple-hosted invites, the buyer manages members in subscription settings, so tell them where that is.",
                "**Honest edge cases.** What happens when a seat is removed, when the group shrinks at renewal, when a member’s parent says no through Ask to Buy. Each of these needs a calm, clear screen, not a dead end.",
            ]),
            ("p", "This is where native craft pays off. A SwiftUI flow that feels like part of the system builds trust at the exact moment someone spends money on behalf of their team. If you are planning or rebuilding an Apple app, our [Apple platform apps](/services/apple-apps/) page explains how we approach this kind of work."),
            ("h2", "The honest view"),
            ("p", "Group Purchases are a genuinely useful addition, not a gimmick. For the right product they turn your best user into your best salesperson. For the wrong one they add a second billing system you didn’t need. The feature is easy to switch on. The judgment is in deciding where it fits, the same point we made about AI tools in [senior-led vs fully automated AI services](/insights/senior-led-ai-studio-vs-fully-automated-ai-services/): making things fast is easy now; deciding what should exist still needs people who own the outcome."),
            ("h2", "What to do next"),
            ("ul", [
                "**This week:** open App Store Connect, review the purchase options on every auto-renewable subscription, and make sure multiseat purchasing is set the way you actually want.",
                "**This month:** decide on Apple-hosted or developer-hosted invitations, and line up your App Store seat tiers with the team pricing on your website.",
                "**Before you promote it:** design the plan picker, the invite step and the team view, and test the edge cases on real devices with Xcode 27.3.",
            ]),
            ("p", "If you want a second pair of eyes on whether group subscriptions fit your product, and what the flow should look like, [send us a note](/contact/). We’ll give you an honest answer, including “not yet” if that’s the right one."),
        ],
    },
    {'slug': 'webflow-vs-custom-code-startup-website',
     'title': 'Webflow or custom code for your startup website? An honest way to decide',
     'seo_title': 'Webflow vs Custom Code for a Startup Website: How to Choose | Norvel',
     'description': 'Should an early-stage startup build its website in Webflow or custom code? A practical framework '
                    'based on who edits the site, what the site has to do, and who will own it after launch.',
     'date': '2027-01-04',
     'read': '5 min read',
     'category': 'Webflow',
     'excerpt': 'Founders ask us this all the time. The right answer depends less on technology and more on who needs to '
                'change the site on a Friday afternoon.',
     'body': [('p',
               '**TL;DR:** If your website is mainly there to tell your story, rank in search and turn visitors into '
               'conversations, start in Webflow. If the website is part of the product itself — logins, dashboards, '
               'complex logic, heavy real-time 3D — build it in code. Most early-stage startups belong in the first group, '
               'and can rebuild later when they actually need to.'),
              ('h2', 'Why this question comes up so often'),
              ('p',
               'Early teams are usually engineering-led. Writing the marketing site in the same stack as the product feels '
               'natural: the developers are already there, and code can do anything. Then the first campaign arrives, '
               'marketing needs a landing page by Thursday, and every headline change becomes a ticket in the product '
               'backlog.'),
              ('p',
               'The question isn’t really “which tool is better”. It is “who should be able to change this website, and '
               'how fast”.'),
              ('h2', 'Choose Webflow if'),
              ('ul',
               ['**Marketing needs to edit pages without developers.** New landing pages, case studies, blog posts and '
                'pricing updates should not compete with product work.',
                '**You want to launch in weeks, not months.** Hosting, CMS, forms and SEO basics come built in, so the '
                'time goes into design and messaging.',
                '**The site is mainly content, story and conversion.** That covers the homepage, product pages, use cases, '
                'careers, insights and landing pages — most of what a startup site is.']),
              ('h2', 'Choose custom code if'),
              ('ul',
               ['**The website is part of the product.** Sign-up flows, account areas, dashboards or pricing calculators '
                'tied to your backend belong in your product stack.',
                '**You need heavy 3D or real-time interaction.** Webflow handles a lot of motion well, but complex WebGL '
                'scenes and data-driven interfaces are easier to own in code.',
                '**You already have engineers who will own it.** Custom code is only cheap if someone keeps maintaining it '
                'after launch.']),
              ('h2', 'The hidden cost: who owns the site after launch'),
              ('p',
               'The build is the short part. The site then lives for years, and every week someone wants to change '
               'something. With custom code, each change needs a developer who knows the codebase. With a well-structured '
               'Webflow build, the marketing team edits pages from approved components, and the design stays consistent.'),
              ('p',
               'That structure is the part that matters. A Webflow site made of one-off sections is almost as hard to '
               'maintain as a messy codebase. A proper component system is what lets non-developers move fast without '
               'breaking the brand — which is also why it matters even more now that [AI agents can edit Webflow '
               'sites](/insights/ai-agents-editing-webflow-site-guardrails/).'),
              ('h2', 'A hybrid is often the answer'),
              ('p',
               'You don’t have to pick one for everything. A common setup: the marketing site in Webflow on your main '
               'domain, and the product on its own subdomain in code. Marketing owns one, engineering owns the other, and '
               'nobody waits on the other team.'),
              ('h2', 'Four questions to decide'),
              ('ol',
               ['Who will update the site every week — marketers or engineers?',
                'Does the site need logins, user data or logic from your backend?',
                'How much custom 3D or real-time interaction do you really need on day one?',
                'Who will own the site a year from now?']),
              ('p',
               'If most answers point to marketing, content and speed, start in Webflow. We wrote a longer comparison for '
               'teams weighing [Webflow against WordPress](/insights/webflow-vs-wordpress-b2b-marketing-site/) too.'),
              ('p',
               'The best stack is the one your team can update on a Friday afternoon. Not sure which one that is for you? '
               '[Send us a note](/contact/) and we’ll give you an honest recommendation, whichever way it points.')]},
    {'slug': 'how-a-website-project-works-at-norvel',
     'title': 'How a website project works at Norvel, step by step',
     'seo_title': 'How a Website Design Project Works at Norvel: Step by Step | Norvel',
     'description': 'What happens between the first call and a live website: the stages of a Norvel website project, what '
                    'you decide at each one, and how we keep it fast without endless revision loops.',
     'date': '2026-12-23',
     'read': '5 min read',
     'category': 'Process',
     'excerpt': 'No endless revision loops, no disappearing for weeks. Here is exactly what happens from the first call to '
                'a live site, and what we need from you at each step.',
     'body': [('p',
               '**TL;DR:** Every Norvel website project moves through the same stages: discover, structure, design '
               'direction, full design and motion, build, launch. One senior lead runs it end to end, you see progress '
               'every week, and you make a few clear decisions instead of reviewing endless rounds. A focused marketing '
               'site usually goes from brief to live in about two weeks; larger sites ship in stages.'),
              ('h2', '1. Discover'),
              ('p',
               'We start with one focused workshop: who the site is for, what they need to understand, what you want them '
               'to do, and the one message they must remember. We look at your competitors and your current site so we '
               'know what to keep and what to leave behind.'),
              ('p', '**What you decide:** the audience, the main action and the core message.'),
              ('h2', '2. Structure'),
              ('p',
               'Before any visuals, we agree on the sitemap and the outline of each key page. This is where most websites '
               'go wrong: they describe the company instead of answering the visitor’s questions. Getting the structure '
               'right first saves weeks later.'),
              ('p', '**What you decide:** which pages exist and what each one has to say.'),
              ('h2', '3. Design direction'),
              ('p',
               'AI-assisted exploration lets us put many directions on the table quickly. A senior designer narrows them '
               'down and presents two strong visual directions, applied to your real content. You pick one, and we refine '
               'it.'),
              ('p', '**What you decide:** the direction. One choice, not ten rounds.'),
              ('h2', '4. Full design and motion'),
              ('p',
               'We design every page and every state for desktop and mobile, plus the motion that helps explain your '
               'product. You review a clickable prototype, not a stack of static files, so feedback is about how the site '
               'actually works.'),
              ('h2', '5. Build'),
              ('p',
               'We build in the right stack for the job: Webflow for most marketing sites, code when the site is part of '
               'the product (we explain how we choose in [Webflow or custom '
               'code](/insights/webflow-vs-custom-code-startup-website/)). Components come first, then pages, in a staging '
               'link you can click through every week.'),
              ('h2', '6. Launch and handover'),
              ('p',
               'We test on real devices, check performance, accessibility and SEO basics, set up redirects if you are '
               'replacing an old site, and launch. Then we show your team how to edit pages and publish content on their '
               'own. If you want, we stay on as an ongoing partner.'),
              ('h2', 'What keeps it fast'),
              ('ul',
               ['**One point of contact.** The person you brief is the person designing and shipping. Nothing gets lost '
                'between account managers and vendors.',
                '**Decisions, not revision loops.** Each stage ends with a clear decision, so we never redesign the whole '
                'site in week three.',
                '**Weekly progress you can click.** You always know where the project stands.']),
              ('p',
               'If your website is on the list for next year, [tell us about it](/contact/). We’ll tell you honestly what '
               'the project would look like and how long it would take.')]},
    {'slug': 'homepage-hero-first-five-seconds',
     'title': 'The first five seconds: how to fix your homepage hero',
     'seo_title': 'Homepage Hero Section: How to Fix the First Five Seconds | Norvel',
     'description': 'Most visitors decide in seconds whether your homepage is for them. The common hero mistakes we see on '
                    'startup sites, and a simple checklist to fix the headline, calls to action and visual.',
     'date': '2026-12-21',
     'read': '4 min read',
     'category': 'Web Design',
     'excerpt': 'Visitors decide in seconds whether to keep reading. Three hero mistakes we see on almost every startup '
                'homepage, and how to fix each one.',
     'body': [('p',
               '**TL;DR:** Your homepage hero has one job: tell the right visitor what they get and what to do next, '
               'before they scroll. Write a headline about the outcome, not the technology. Keep one primary call to '
               'action and one secondary. Replace stock imagery with a visual of your product actually working.'),
              ('h2', 'Why the hero matters so much'),
              ('p',
               'Investors, candidates and buyers all land on the same page, often from a single link in an email or a '
               'post. Most of them will read the headline, glance at the visual and decide whether to keep going. '
               'Everything below the fold only works if the hero earns the scroll.'),
              ('h2', 'Mistake 1: the headline describes the technology'),
              ('p',
               '“AI-powered platform for unified data orchestration” tells a visitor what you built, not what they get. It '
               'is accurate, and it is easy to skip.'),
              ('p',
               '**Fix it:** answer “what do I get?” in under eight words, in the language your buyers use. Put the how in '
               'the line underneath. A quick test: could a competitor put your headline on their site unchanged? If so, it '
               'is not specific enough.'),
              ('h2', 'Mistake 2: too many calls to action'),
              ('p',
               'Book a demo, start a free trial, watch the video, read the docs, join the waitlist. When everything is a '
               'button, nothing is the obvious next step.'),
              ('p',
               '**Fix it:** one primary action for the visitor you most want, and one quieter secondary action for '
               'everyone else. Make the primary one visually dominant and keep its wording the same across the site.'),
              ('h2', 'Mistake 3: a visual that could belong to anyone'),
              ('p',
               'Abstract gradients, people pointing at laptops and generic dashboards say “software company” and nothing '
               'else.'),
              ('p',
               '**Fix it:** show the product doing its job. A short loop of the key interaction, a real screen with real '
               'data, or — for products that are hard to picture — motion that explains the idea, as we did for [a '
               'water-reuse company’s website](/insights/explaining-complex-products-with-motion/).'),
              ('h2', 'A five-second checklist'),
              ('ol',
               ['Does the headline say what the visitor gets, in under eight words?',
                'Does the line beneath it say how, and for whom?',
                'Is there exactly one primary action?',
                'Does the visual show your product, not a stock idea of software?',
                'Does it all fit on a laptop screen and a phone screen without scrolling?']),
              ('p',
               'Small changes, big difference in the first five seconds. If you want a second pair of eyes on your '
               'homepage, [send us the link](/contact/) and we’ll share honest notes.')]},
    {'slug': 'explaining-complex-products-with-motion',
     'title': 'How to explain a complex product in five seconds: motion as explanation',
     'seo_title': 'Explaining Complex Products With Motion and 3D on Your Website | Norvel',
     'description': 'When your technology is hard to picture, motion and 3D can explain it faster than any diagram. How we '
                    'approached a website hero for an onsite water-reuse company, and when motion actually helps.',
     'date': '2026-12-18',
     'read': '5 min read',
     'category': 'Motion & 3D',
     'excerpt': 'Some products are hard to picture. Used right, motion is the fastest way to explain them — before a '
                'visitor reads a single paragraph.',
     'body': [('p',
               '**TL;DR:** If your product is complex and your audience isn’t technical, a diagram and three paragraphs '
               'will lose most visitors. Show the idea instead: one continuous motion that tells the story of what your '
               'product does. Motion is not decoration. Used right, it is the fastest explanation you have.'),
              ('h2', 'The challenge: water reuse is hard to picture'),
              ('p',
               '[Epic Cleantec](/projects/epic-cleantec/) builds systems that turn a building’s wastewater into recycled '
               'water, recovered heat energy and soil amendments. The website speaks to developers, building owners and '
               'campuses — people who care about the outcome, not the process engineering.'),
              ('p',
               'The usual answer is a technical diagram. Diagrams are accurate, but they ask the visitor to do the work: '
               'read the labels, follow the arrows, put it together. On a homepage, most people won’t.'),
              ('h2', 'The approach: one continuous flow'),
              ('p',
               'Instead, the hero shows the idea. A 3D stream of water flows in, loops through the building and comes back '
               'clean, in the brand’s blue-to-green palette. One motion tells the whole product story, and the stats, '
               'audiences and next steps below it back that story up.'),
              ('ul',
               ['**Story first.** We turned the reuse cycle into a single path the eye can follow.',
                '**Motion second.** The stream was modelled and animated in 3D, looping seamlessly so it never feels like '
                'a video ending.',
                '**Clarity around it.** Clear numbers and next steps sit next to the motion, so the visitor who gets it '
                'can act on it.']),
              ('p', 'The result: a hero that explains the product before a single line is read.'),
              ('h2', 'When motion helps, and when it doesn’t'),
              ('p',
               'Motion earns its place when it explains something static design can’t: a process, a transformation, a '
               'before and after, data moving through a system. It hurts when it only decorates — parallax for its own '
               'sake, elements flying in on every scroll, animations that delay the content.'),
              ('ul',
               ['**Ask what it explains.** If you can’t say it in one sentence, cut it.',
                '**Keep it light.** Optimise 3D and video so the page stays fast on a phone.',
                '**Respect reduced motion.** Visitors who turn animation off should still get the full message.']),
              ('h2', 'Try this on your own product'),
              ('p',
               'Write down the one thing about your product that takes longest to explain on a sales call. That is your '
               'candidate for motion. If you can show it in five seconds, you have the start of a better homepage.'),
              ('p',
               'What is the hardest thing about your product to explain? [Tell us](/contact/) — we like that kind of '
               'problem.')]},
    {'slug': 'signs-your-startup-has-outgrown-its-website',
     'title': '5 signs your startup has outgrown its website',
     'seo_title': '5 Signs Your Startup Has Outgrown Its Website | Norvel',
     'description': 'Your product moved on, your website didn’t. Five signs it is time to rebuild your startup website, '
                    'and what to fix first when you do.',
     'date': '2026-12-16',
     'read': '4 min read',
     'category': 'Web Design',
     'excerpt': 'If you explain your product better on calls than your homepage does, your website is costing you more '
                'than a redesign would.',
     'body': [('p',
               '**TL;DR:** Startup websites age faster than startups notice. If two or more of the signs below sound '
               'familiar, the problem isn’t design taste. Your website is holding back growth, and fixing it is a business '
               'decision, not a cosmetic one.'),
              ('h2', '1. You explain the product better on calls than your homepage does'),
              ('p',
               'If prospects only understand what you do after a demo, your site is filtering out everyone who never books '
               'one. The homepage should do the first five minutes of your best sales call.'),
              ('h2', '2. Your pitch deck looks more polished than your site'),
              ('p',
               'Investors and candidates see both. When the deck feels like a funded company and the website feels like a '
               'weekend project, the gap raises questions you don’t want.'),
              ('h2', '3. You hesitate before sending the link'),
              ('p',
               'If you add “ignore the website, we’re updating it” to emails, the site has stopped working as your first '
               'impression. That hesitation is the clearest signal of all.'),
              ('h2', '4. Every small change needs a developer'),
              ('p',
               'New landing page, updated pricing, a fresh case study — if each one waits in an engineering backlog, the '
               'site will always lag behind the business. Marketing should own the marketing site.'),
              ('h2', '5. Your messaging changed two pivots ago. The website didn’t.'),
              ('p',
               'Startups refine their positioning constantly. Websites built for the first version of the story keep '
               'telling it long after the team has moved on.'),
              ('h2', 'What to fix first'),
              ('ol',
               ['**Message before visuals.** Agree on who the site is for and what they must understand. A new look on old '
                'messaging won’t help.',
                '**The homepage hero.** It carries most of the weight. We wrote a [checklist for the first five '
                'seconds](/insights/homepage-hero-first-five-seconds/).',
                '**Editing.** Rebuild on a system your team can update without developers — for most startups that means '
                '[Webflow](/insights/webflow-vs-custom-code-startup-website/).']),
              ('p',
               'If you checked two or more, it’s not a design problem. It’s a growth problem. [Tell us which one hits '
               'closest](/contact/), and we’ll tell you honestly where we would start.')]},
    {'slug': 'why-we-started-norvel',
     'title': 'Why we started Norvel',
     'seo_title': 'Why We Started Norvel: A Senior-Led, AI-Native Design Studio | Norvel',
     'description': 'Great startups, serious funding, smart founders — and a website that looks like it was built the week '
                    'before the pitch. Why we started Norvel, and what we do differently.',
     'date': '2026-12-14',
     'read': '4 min read',
     'category': 'Studio',
     'excerpt': 'We kept seeing the same problem: companies whose product had moved far ahead of their website. Norvel '
                'exists to close that gap.',
     'body': [('p',
               '**TL;DR:** Norvel is an independent, senior-led design and technology studio. We design and build '
               'websites, brands and digital products for startups, marketing teams and growing companies. We started it '
               'because we kept seeing great companies held back by websites that didn’t match the quality of their '
               'product.'),
              ('h2', 'The problem we kept seeing'),
              ('p',
               'Before Norvel, we spent years designing for venture firms, startups and established brands, including work '
               'for a16z, Lightspeed and HP. Again and again, the pattern was the same: great teams, serious funding, '
               'smart founders — and a website that looked like it was built the week before the pitch.'),
              ('p',
               'That matters more than it seems. Your website is often the first thing an investor, a candidate or a '
               'customer sees. If it doesn’t match the quality of what you have built, you lose some of them before the '
               'first call.'),
              ('h2', 'What we do differently'),
              ('ul',
               ['**Senior-led, end to end.** The person you brief is the person who designs and ships. No account '
                'managers, no hand-offs between agencies.',
                '**AI-native, not fully automated.** AI helps us explore more directions and build faster. A senior '
                'designer still makes every decision that matters — we explain why in [senior-led vs fully automated AI '
                'services](/insights/senior-led-ai-studio-vs-fully-automated-ai-services/).',
                '**Brand-level design, not templates.** Every site is designed around your audience and your story.',
                '**Motion and 3D where they explain something.** Not as decoration, but as the fastest way to show what '
                'your product does.',
                '**Built so your team can ship.** Webflow or code, structured so marketing can update the site without '
                'waiting on developers.']),
              ('h2', 'Who we work with'),
              ('p',
               'Founders who need a launch-ready site and identity that looks funded. Marketing teams who need a design '
               'and web partner without a dev backlog. And growing companies that want a long-term creative partner for '
               'rebrands, design systems and ongoing web work.'),
              ('h2', 'A small studio on purpose'),
              ('p',
               'We are a small, senior team, and we intend to stay close to the work. That is how we keep quality high and '
               'projects fast.'),
              ('p', 'If your website no longer reflects where your company is going, [let’s talk](/contact/).')]},
    {
        "slug": "ai-agents-editing-webflow-site-guardrails",
        "title": "AI agents can now edit your Webflow site from Slack. Set the guardrails first.",
        "seo_title": "AI Agents Editing Your Webflow Site: Guardrails for Marketing Teams | Norvel",
        "description": "Webflow for Slack is generally available and Webflow’s MCP server now reaches shared libraries, firewall rules and campaign publishing. What that means for marketing teams, and the guardrails to set before an agent touches your live site.",
        "date": "2026-12-09",
        "read": "6 min read",
        "category": "Webflow",
        "excerpt": "Your team can now ask an agent in Slack to update a page, add a section or draft CMS content. Useful — as long as your site is built so that a fast agent can’t quietly make it worse.",
        "body": [
            ("p", "**TL;DR:** Since 2 December 2026, Webflow for Slack is generally available, so anyone in a channel can ask the Webflow agent to update pages, add sections, draft CMS content and fix SEO metadata. A few days earlier, Webflow’s MCP server (v2.3) gave agents in tools like Claude, Cursor and ChatGPT access to shared libraries, firewall rules, script audits and campaign publishing. This is a real speed gain for marketing teams. It also moves the risk: the bottleneck is no longer “who can build it” but “what is the agent allowed to change, and who checks it”. Set roles, components and review before you switch it on."),
            ("h2", "What actually shipped"),
            ("p", "Two releases matter here, and both come from Webflow’s own announcements."),
            ("ul", [
                "**Webflow for Slack (GA, 2 December).** Per [Webflow’s announcement](https://webflow.com/updates/webflow-for-slack), you describe a task in a thread and the agent executes it “within your existing permissions and governance controls”. Listed uses include updating pages from a short description, adding sections and inserting components, drafting CMS content and applying SEO metadata. Form submissions can also post to Slack in real time. Mentioning @Webflow consumes AI credits; asking Slackbot does not.",
                "**MCP v2.3 (30 November).** The [developer changelog](https://developers.webflow.com/home/changelog/2026/11/30) adds agent tools for shared libraries (install, update and push a design system across sites), WAF firewall rules on Enterprise plans, a script performance audit, and publishing or unpublishing Webflow Campaigns landing pages and their personalised variations.",
            ]),
            ("p", "Put simply: the person who asks for a change and the thing that makes it are now often in the same Slack thread. No ticket, no designer in between."),
            ("h2", "Why this is good news for marketing teams"),
            ("p", "Most marketing sites don’t suffer from big redesign problems. They suffer from a long tail of small ones: a headline to test, a pricing note to update, a webinar page to clone, metadata nobody had time to write. Those requests sit in a backlog for days because each one is too small to brief and too fiddly to do yourself."),
            ("p", "An agent that can take “add a customer logos section under the hero on the enterprise page” and just do it closes that gap. For teams that chose Webflow so marketing could own the site — the core argument in our [Webflow vs WordPress guide](/insights/webflow-vs-wordpress-b2b-marketing-site/) — this is the logical next step."),
            ("p", "The script audit is also quietly useful. It flags render-blocking scripts, Google Tag Manager containers sitting in custom code and libraries loaded twice on a page — the usual reasons a once-fast marketing site gets slow after a year of tags and experiments."),
            ("h2", "Where it goes wrong"),
            ("p", "An agent is fast and literal. It does what the request says, using whatever the site gives it to work with. That is exactly where problems start:"),
            ("ol", [
                "**Messy sites produce messy edits.** If your site has no real component system — five slightly different card styles, one-off classes, sections built by copy-paste — the agent will add a sixth. Each change looks fine. Six months later the site no longer looks like your brand.",
                "**Permissions inherited by accident.** The Slack agent works within existing permissions. If half the company has broad edit access because it was easier at launch, the agent effectively inherits that too.",
                "**Speed without review.** A page that would have gone through a designer now goes live from a thread. Typos, off-brand copy and broken mobile layouts move faster too.",
                "**Shared changes spread.** Shared libraries push component updates to every site that installed them. Great for consistency; also a way to break several sites with one confirmation click.",
                "**Credits are a real cost.** Agent prompts in Slack consume Webflow AI credits. Fine for useful work, wasteful if the whole team uses it to explore.",
            ]),
            ("p", "To Webflow’s credit, the MCP tools ask for confirmation before the riskiest actions: each firewall change, library installs, shares and uninstalls, and campaign publishing (on clients that support it). The audit is also honest about its limits — it reads saved site data and does not measure load times, Core Web Vitals or Lighthouse scores. Confirmation prompts help. They don’t replace a site that is built to be edited safely."),
            ("h2", "Five guardrails to set before you switch it on"),
            ("ol", [
                "**Clean up roles first.** Review who can edit, who can publish and who can change CMS collections. Give the agent’s users the narrowest role that still lets them do their job.",
                "**Build with components, not one-offs.** A tight component library with clear props (headline, image, CTA, variant) gives the agent a short, safe menu to choose from. This is the single biggest factor in whether agent edits stay on-brand. It is also the work we do on every [Webflow build](/services/webflow-development/).",
                "**Write the brand down where the agent can use it.** Tone of voice, naming, words you never use, how CTAs read. An agent drafting CMS content can only follow rules that exist. A proper [brand system](/services/brand-identity/) is no longer just for designers.",
                "**Decide what goes live without a human.** Metadata fixes and form notifications: probably fine. New sections on the homepage, pricing pages or anything legal: a person reviews before publish. Write that rule down and tell the team.",
                "**Treat shared libraries as production code.** One owner, release notes for every update, and a check on the sites that receive it. If you can’t say who owns your design system, don’t let an agent push it.",
            ]),
            ("h2", "The honest trade-off"),
            ("p", "Agents make small changes cheap. They don’t make good judgment cheap. A site with a clear structure, a real component system and written brand rules will get better and faster with an agent in Slack. A site without them will drift — quickly, and in public."),
            ("p", "This is the same split we described in [senior-led vs fully automated AI services](/insights/senior-led-ai-studio-vs-fully-automated-ai-services/): AI is excellent at execution, and someone still has to own the system it executes inside. With Webflow’s agent now in Slack, that system is your site’s structure. It deserves senior attention once, so that everyday edits don’t need it."),
            ("h2", "What to do next"),
            ("ul", [
                "**This week:** list everyone with edit and publish rights in your Webflow workspace, and trim it.",
                "**This month:** run the performance audit via MCP (or ask us to), and fix render-blocking scripts and duplicate libraries.",
                "**This quarter:** if your site has more one-off sections than components, rebuild the core into a component library before you rely on agents. A focused design and Webflow pass usually does more for agent quality than any prompt.",
            ]),
            ("p", "If you want a second opinion on whether your Webflow site is ready for agents, [send us a note](/contact/). We’ll look at the structure and tell you honestly what to fix first — or that you’re good to go."),
        ],
    },
    {
        "slug": "senior-led-ai-studio-vs-fully-automated-ai-services",
        "title": "Senior-led AI studio vs fully automated AI services: what you actually get",
        "seo_title": "Senior-Led AI Design Studio vs Fully Automated AI Services | Norvel",
        "description": "Fully automated AI services promise websites and apps without people. Here is where automation shines, where it breaks, and why a senior-led, AI-native studio is the safer bet for work that represents your brand.",
        "date": "2026-12-01",
        "read": "6 min read",
        "category": "AI-native",
        "excerpt": "Automation can write the code. It can’t own the outcome. Where fully automated AI services shine, where they break — and what a senior-led, AI-native studio does differently.",
        "body": [
            ("p", "A new kind of vendor has appeared in the last two years: services that promise a website, an app or a whole product with almost no people involved. You describe what you want, an AI pipeline designs and builds it, and you get a link. For some jobs, that is genuinely great."),
            ("p", "We are an AI-native studio ourselves — AI is in every part of how we work. So this isn’t an argument against AI. It is an argument about who is accountable for the result, and why that matters more than how fast the first draft appears."),
            ("h2", "Where fully automated services shine"),
            ("ul", [
                "**Throwaway and internal tools** — a quick dashboard, a prototype to test an idea, an internal form.",
                "**Well-trodden patterns** — a standard landing page or CRUD app where the brief is obvious and the stakes are low.",
                "**Price-first decisions** — when “good enough by Friday” beats “right”.",
            ]),
            ("p", "If that is your situation, a fully automated service can be the right call. Be honest about it, and you will save time and money."),
            ("h2", "Where automation breaks"),
            ("p", "The problems start when the work has to represent your brand, serve real customers and live for years. In our experience, five things go wrong."),
            ("ol", [
                "**Ambiguity.** Real briefs are fuzzy and sometimes contradictory. A model fills the gaps with the most average answer; a senior designer asks the question that changes the project.",
                "**Taste and positioning.** Automation optimises for “looks like a good website”. Your brand needs to look like you — and unlike your three closest competitors.",
                "**Edge cases.** Accessibility, performance on slow phones, empty states, error states, legal copy, content that is longer than the mock-up. These are where users actually get stuck.",
                "**Ownership after launch.** Someone has to understand the codebase, the CMS structure and the decisions behind them when you need the next page, the next feature or a fix at 9 pm.",
                "**Accountability.** When a pipeline gets it wrong, there is nobody whose name is on the work. When we get it wrong, there is — and we fix it.",
            ]),
            ("h2", "What a senior-led, AI-native studio does differently"),
            ("p", "We use AI where it is strongest and people where they are irreplaceable:"),
            ("ul", [
                "**AI explores, a senior designer decides.** We generate many directions in the time a traditional agency books a kickoff — then a senior designer picks, combines and refines the one worth building.",
                "**AI accelerates the build, a senior owns the system.** Code, content and components are produced faster, but structured, reviewed and documented by the people who will maintain them.",
                "**One lead, end to end.** The person you brief is the person designing and shipping. No account managers, no hand-offs, no context lost between tools.",
                "**Real QA.** Accessibility, Core Web Vitals, SEO and cross-device testing are done by people who know what “done” looks like.",
            ]),
            ("h2", "Speed is no longer the difference"),
            ("p", "A few years ago, the choice was “fast and cheap” or “good and slow”. AI has collapsed that trade-off — for everyone who uses it well. A senior-led studio working with AI ships a production site in about two weeks. So the real question is no longer how fast you get a first version, but how good the version is that your customers will see, and who stands behind it."),
            ("h2", "How to choose"),
            ("ul", [
                "If the work is internal, temporary or low-stakes: a fully automated service is probably enough.",
                "If the work is your brand, your main website or a product customers pay for: work with people who will own the outcome — and who use AI to give you more of their time, not less.",
            ]),
            ("p", "That second case is exactly what we built Norvel for: senior design judgment, shipped at AI speed. If you are weighing options for your next website or product, we are happy to give you an honest recommendation — even if it is “you don’t need us for this one”."),
        ],
    },
    {
        "slug": "webflow-vs-wordpress-b2b-marketing-site",
        "title": "Webflow vs WordPress for B2B marketing sites: how to choose",
        "seo_title": "Webflow vs WordPress for B2B Marketing Sites (2026 Guide) | Norvel",
        "description": "Webflow or WordPress for your B2B website? A practical comparison of editing, performance, security, SEO, flexibility and cost of ownership — and when each is the right call.",
        "date": "2026-11-17",
        "read": "7 min read",
        "category": "Webflow",
        "excerpt": "Both platforms can run a great B2B website. The right choice depends less on features and more on who will own the site day to day.",
        "body": [
            ("p", "Every B2B team rebuilding its website eventually asks the same question: Webflow or WordPress? Both can power a fast, beautiful, search-friendly marketing site. But they make very different trade-offs — and the right choice depends less on feature lists than on who will run the site after launch."),
            ("p", "Here is how we think about it after building and redesigning marketing sites for SaaS, AI and enterprise companies."),
            ("h2", "The short answer"),
            ("ul", [
                "Choose **Webflow** if your marketing team wants to publish and iterate on pages without developers, and your site is primarily a marketing site: pages, landing pages, a blog, case studies.",
                "Choose **WordPress** if you need deep custom functionality, a very large content library with complex workflows, heavy e-commerce, or a specific plugin ecosystem your business depends on.",
            ]),
            ("h2", "1. Editing and day-to-day ownership"),
            ("p", "This is the biggest difference. In Webflow, marketers edit content directly on the page and can build new pages from approved components. Design stays consistent because the building blocks are locked to the design system."),
            ("p", "WordPress editing depends heavily on how the site was built. A well-structured block theme can be pleasant to use; a theme stacked with page-builder plugins often isn’t. In practice, many WordPress sites end up needing a developer for changes that Webflow users make themselves."),
            ("h2", "2. Performance"),
            ("p", "Webflow serves sites from a global CDN with hosting included, and outputs relatively clean markup. Fast performance is the default; you mainly need to watch image sizes, third-party scripts and heavy animations."),
            ("p", "WordPress can be extremely fast, but performance is something you have to engineer: hosting choice, caching, plugin discipline and theme quality all matter. The gap between a well-built and a poorly-built WordPress site is large."),
            ("h2", "3. Security and maintenance"),
            ("p", "Webflow is a hosted platform: there are no core, theme or plugin updates to run, and no server to patch. That removes a whole category of maintenance work and risk."),
            ("p", "WordPress is self-managed (unless you choose managed hosting). Core, themes and plugins need regular updates, and outdated plugins are a common source of vulnerabilities. It’s manageable — but it is ongoing work someone must own."),
            ("h2", "4. SEO"),
            ("p", "Both platforms can rank equally well. Rankings come from content, structure and site quality, not from the CMS logo. Webflow gives you control over metadata, URLs, redirects, sitemaps and custom code for structured data out of the box. WordPress achieves the same through plugins such as Yoast or Rank Math, which add convenience but also another dependency."),
            ("h2", "5. Flexibility and custom functionality"),
            ("p", "WordPress wins on raw extensibility. With custom post types, PHP and tens of thousands of plugins, it can become almost anything — membership platforms, complex directories, large stores."),
            ("p", "Webflow is deliberately more focused. Custom code, integrations and tools like Memberstack, HubSpot or Zapier cover most marketing needs, but if your website is really a web application, a custom stack or WordPress may be the better foundation."),
            ("h2", "6. Cost of ownership"),
            ("p", "Compare total cost, not just licences. Webflow has a predictable subscription that includes hosting. WordPress software is free, but hosting, premium plugins, maintenance and developer time add up. For most marketing sites, the cost that matters most is how often your team has to wait for a developer."),
            ("h2", "How we decide with clients"),
            ("p", "We ask four questions:"),
            ("ol", [
                "Who will update the site every week — marketers or developers?",
                "Is this a marketing site, or a product with marketing pages attached?",
                "Which integrations are non-negotiable?",
                "How much content are you migrating, and how is it structured?",
            ]),
            ("p", "For most SaaS, AI and B2B marketing sites we work on, the answers point to Webflow: it lets marketing teams move faster, keeps the design consistent, and removes maintenance overhead. When the answers point elsewhere, we say so."),
            ("p", "Planning a rebuild or a migration? [Tell us about your project](/contact/) — we’ll give you an honest recommendation, whichever platform it points to."),
        ],
    },
]
