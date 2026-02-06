# HealthBizHub API Specification for Data Retrieval

## Structured Taxonomy Request - December 5, 2025

---

## 🎯 **Goal:**

Retrieve HealthBizHub data in proper hierarchical structure to rebuild database with correct categorization.

---

## 📊 **Required Structure:**

```
HealthBizHub
├── Affiliate Products --> Category
│   ├── Air Purification --> Specialities
│   │   ├── Air Purifiers --> Sub Specialities
│   │   │   └── Products: [Ideal Living - AirDoctor , Jaspr ]
│   ├── Equipment --> Specialities
│   │   ├── Allergy Relief --> Sub Specialities
│   │   │   └── Products: [Advanced Allergy Therapeutics]
│   │   ├── Body Composition --> Sub Specialities
│   │   │   └── Products: [InBody]
│   │   ├── Bone Density Sub Specialities
│   │   │   └── Products: [Performance Health Systems (Power Plate)]
│   │   ├── Brain Health --> Sub Specialities
│   │   │   └── Products:[Muse]
│   │   ├── Fitness Equipment --> Sub Specialities
│   │   │   └── Products: [Power WearHouse]
│   │   ├── Infrared Saunas --> Sub Specialities
│   │   │   └── Products: [Relax Saunas, Sunlighten]
│   │   ├── Lmphatic Drainage Solutions --> Sub Specialities
│   │   │   └── Products: [Medella Health Limited ]
│   │   ├── Red Light Therapy --> Sub Specialities
│   │   │   └── Products: [Kineon Inc. ]
│   │   ├── Shock Wave Therapy --> Sub Specialities
│   │   │   └── Products: [StemWave, Wasabi Method LLC ]
│   │   ├── Water Purifiers --> Sub Specialities
│   │   │   └── Products: [Ideal Living - AquaTru, ]
│   │   ├── Other Equipment --> Sub Specialities
│   │   │   └── Products: [MyVisionFirst]
│   ├── Food and Neutrition --> Specialities
│   │   ├── Coffee --> Sub Specialities
│   │   │   └── Products: [Purity Coffees]
│   │   ├── Clean Wines --> Sub Specialities
│   │   │   └── Products: [Dry Farm Wines ]
│   │   ├── Functional Seasoning --> Sub Specialities
│   │   │   └── Products: [Castle Hill Foods, Inc ]
│   │   ├── Hydrogen Water --> Sub Specialities
│   │   │   └── Products:[Mindbody Matrix Hydrogen Rich Water]
│   │   ├── On the Go Protien --> Sub Specialities
│   │   │   └── Products: [Carnivore Snax ]
│   │   ├── Organic Extra Virgin Oil --> Sub Specialities
│   │   │   └── Products: [Kasandrinos International ]
│   │   ├── Personalized Meal Plans for Clients --> Sub Specialities
│   │   │   └── Products: [That Clean Life]
│   │   ├── Others in Food and Neutritions --> Sub Specialities
│   │   │   └── Products: [RxSugar]
│   ├── Body Optimization --> Specialities
│   │   ├── Brain Retraining --> Sub Specialities
│   │   │   └── Products: [Gupta Program ]
│   │   ├── Essential Oils --> Sub Specialities
│   │   │   └── Products: [Vibrant Blue Oils]
│   │   ├── Infrared --> Sub Specialities
│   │   │   └── Products: [Recharge Health AS ]
│   │   ├── LED Light Therapy --> Sub Specialities
│   │   │   └── Products:[Mitolux LLC, Zero Gravity]
│   │   ├── Skincare --> Sub Specialities
│   │   │   └── Products: [Auro Wellness, KLEOS+KLEA]
│   │   ├── Others in Body Optimization --> Sub Specialities
│   │   │   └── Products: [Queen of the Thrones]
│   ├── pets --> Specialities
│   │   ├── Pet Food --> Sub Specialities
│   │   │   └── Products: [The Original Crockpet Diet Inc.]
│   ├── Supplements --> Specialities
│   │   ├── Speciality Supplements --> Sub Specialities
│   │   │   └── Products: [Axolt, Berkeley Life, Bioharvest Sciences, Bioniq ,  Biotics Research, BUBS Naturals, BWH Labs, Calocurb, Calroy Health Sciences, Healthgevity, MYOS MD, MyVitalC, Natural Health Products LLC, Nature Provides, Neurobiologix, Nuzest USA, Orasana, Qualia Life Sciences, Reignite Wellness by JJ Virgin, Rootless, Timeline, Touchstone Essentials, True Cellular Formulas, Upgraded Formulas, Vitaboom, Wonderfeel Biosciences ]
│   │   ├── White Lable Supplements --> Sub Specialities
│   │   │   └── Products: [BWH Labs, Nature Provides, Nutragem, NutriDyn, Personalized and Compounded Nutrients, Xymogen]
│   ├── Testing --> Specialities
│   │   ├── Bio Energetics --> Sub Specialities
│   │   │   └── Products: [Energy 4 Life (Formerly NES Health) ]
│   │   ├── Genitics Testing --> Sub Specialities
│   │   │   └── Products: [Neurobiologix ]
│   │   ├── Health Tracker --> Sub Specialities
│   │   │   └── Products: [PNOĒ]
│   │   ├── Lab Testing --> Sub Specialities
│   │   │   └── Products:[Diagnostic Solutions Laboratory, Genova Diagnostics, HealSoma, Vibrant Wellness ]
│   │   ├── Preventive Cancer Screening --> Sub Specialities
│   │   │   └── Products: [Cancer Check Labs ]
│   ├── Wearables --> Specialities
│   │   ├── Data Analytics Platform --> Sub Specialities
│   │   │   └── Products: [Heads Up, Theia Health]
│   ├── Vision --> Specialities
│   │   ├── Digital Performance Lenses --> Sub Specialities
│   │   │   └── Products: [MyVisionFirst]
│   │   ├── Virtual Vision Training --> Sub Specialities
│   │   │   └── Products: [ScreenFit]
├── Business Services --> Category
│   ├── AI --> Specialities
│   │   ├── AI-Powered Healthcare Platforms --> Sub Specialities
│   │   │   └── Products: [Bioinsights]
│   │   ├── AI Video Production --> Sub Specialities
│   │   │   └── Products: [Geffner Productions]
│   │   ├── Business Automation & Scalling --> Sub Specialities
│   │   │   └── Products: [Delphi, Mike Koenigs]
│   │   ├── Lead Conversion --> Sub Specialities
│   │   │   └── Products: [Complete Outreach LLC]
│   │   ├── Others in AI --> Sub Specialities
│   │   │   └── Products: [Conversion Central]
│   ├── Business Operations --> Specialities
│   │   ├── CRM Automation --> Sub Specialities
│   │   │   └── Products: [DeltaRev]
│   │   ├── Marketing & Referral Systems --> Sub Specialities
│   │   │   └── Products: [GIFT·OLOGY Group]
│   │   ├── Messaging Strategy for Businesses --> Sub Specialities
│   │   │   └── Products: [Intrigue Agency]
│   │   ├── Online Advertising --> Sub Specialities
│   │   │   └── Products: [Microsite + CRTX]
│   │   ├── Operational Efficency --> Sub Specialities
│   │   │   └── Products: [Run Like Clockwork]
│   │   ├── Sales --> Sub Specialities
│   │   │   └── Products: [Closers.io]
│   │   ├── Speciality Compounding Pharmacy --> Sub Specialities
│   │   │   └── Products: [Foothills Professional Pharmacy]
│   ├── Digital Marketing --> Specialities
│   │   ├── Branding --> Sub Specialities
│   │   │   └── Products: [Conversion Central, Greenspan Consulting, Left Right Labs, Virtuwell Balance]
│   │   ├── Client Conversions --> Sub Specialities
│   │   │   └── Products: [New Information, Tuckdin Marketing LLC]
│   │   ├── Copywriting --> Sub Specialities
│   │   │   └── Products: [Conviction Marketing Agency, Viral Integrity Digital Marketing / Copy Agency]
│   │   ├── Graphic Design --> Sub Specialities
│   │   │   └── Products: [Emiko Design Studio]
│   │   ├── Public Relations --> Sub Specialities
│   │   │   └── Products: [Society22 PR]
│   │   ├── Video Production --> Sub Specialities
│   │   │   └── Products: [Geffner Productions]
│   │   ├── Video Testimonials --> Sub Specialities
│   │   │   └── Products: [Share.One]
│   ├── eCommerce --> Specialities
│   │   ├── eCommerce --> Sub Specialities
│   │   │   └── Products: [Alively, GetHealthy.store]
│   ├── Education --> Specialities
│   │   ├── Hormone Therapy Certification for Providers --> Sub Specialities
│   │   │   └── Products: [BHRT Training Academy]
│   │   ├── Signature Talk Coaching --> Sub Specialities
│   │   │   └── Products: [Wise Whisper]
│   │   ├── Storytelling --> Sub Specialities
│   │   │   └── Products: [The Bo Eason Experience]
│   │   ├── Others in Education --> Sub Specialities
│   │   │   └── Products: [Cynthia Garcia, Dr. Doni, KnoWEwell PBC, The Confident Clinician]
│   ├── Financial --> Specialities
│   │   ├── Financial Strategists --> Sub Specialities
│   │   │   └── Products: [Garrett Gunderson]
│   │   ├── Payment Processing --> Sub Specialities
│   │   │   └── Products: [International Payments Solutions]
│   │   ├── Wealth Management --> Sub Specialities
│   │   │   └── Products: [Big Life Financial]
│   │   ├── Others in Financial --> Sub Specialities
│   │   │   └── Products: [Linza Advisors Inc., Prime Corporate Services, Rising Oak Advisory]
│   ├── Franchise Services --> Specialities
│   │   ├── IV Therapy --> Sub Specialities
│   │   │   └── Products: [IVitamin]
│   ├── Fulfillment --> Specialities
│   │   ├── Fulfillment --> Sub Specialities
│   │   │   └── Products: [Shipfusion]
│   ├── Legal --> Specialities
│   │   ├── Asset Protection --> Sub Specialities
│   │   │   └── Products: [Legally Mine LLC]
│   │   ├── Legal Templates --> Sub Specialities
│   │   │   └── Products: [Lisa Fraley Legal Coach LLC, The AWB Firm]
│   ├── Podcast --> Specialities
│   │   ├── Podcast Editing and Production --> Sub Specialities
│   │   │   └── Products: [Scott McFall Productions]
│   │   ├── Podcast Guesting --> Sub Specialities
│   │   │   └── Products: [PodWritten]
│   │   ├── Podcast Management Services --> Sub Specialities
│   │   │   └── Products: [McFall Podcast Productions]
│   ├── Practice Management --> Specialities
│   │   ├── Practice Management --> Sub Specialities
│   │   │   └── Products: [Cerbo, HIPAAMATE, Practice Better]
│   ├── Publishing --> Specialities
│   │   ├── Book Publishing --> Sub Specialities
│   │   │   └── Products: [90-Minute Books, Scribe Media]
│   ├── Social Media --> Specialities
│   │   ├── YouTube --> Sub Specialities
│   │   │   └── Products: [Vidfluence]
│   ├── Virtual Assistant Services --> Specialities
│   │   ├── Virtual Assistant Services --> Sub Specialities
│   │   │   └── Products: [REVA Global Medical, Virtual Rockstar, WeAssist.io]
├── Health Biz Buzz --> Category
│   ├── Blog --> Specialities
│   │   └── Blogs Health Biz Buzz: [How Smart Practitioners Are Adding $30K-$50K Annually With Better Supplement Strategies, The Visibility Problem No One Talks About, The Quiet Revolution: How Five Companies Are Building the Future of Healthcare (One Practice at a Time), How Four Innovative Companies Are Redefining the Future of Functional Medicine, WHAT'S ACTUALLY KILLING YOUR IMMUNITY, From Content to Influence: Mastering the Thought Leadership Ladder, Unlocking Patient Trust Through Data, Why Your Practice Needs More Than A Scale, The $5.2 Million Lawsuit That Changed Everything: Why Health Entrepreneurs Need Asset Protection Now, Early Cancer Detection: The Service Your Health Practice Should Be Offering, Stop DIY-ing Your Marketing Funnels, Do This Instead, Membership Medicine: How Wellness Practitioners Are Building $75K Monthly Recurring Revenue, How Health Coaches Are Out-Earning Doctors, The Conference Trap: Why Smart Health Entrepreneurs Are Skipping CE Events (And What They're Doing Instead), Med School in... 24 Years?? From 'Failure' to Breakthrough, From Hockey Rink to Healthcare Revolution, Want to Scale? — The Amazon Cheat Code, Why Your Wellness Business Is Invisible (And How to Fix It), 73% of Wellness Entrepreneurs Fail. The Winners Do These 3 Things., From “Can’t Afford It” to “I’m In!” — The Patient Financing Strategy You’re Not Using (Yet), 7 Summer Faves to Share (Some Even Pay You Back), Clean Air, Clean Water, and Reducing Your Toxic Burden—With Helen Christoni of Ideal Living, The Molecule That Changed Everything: Glutathione, Innovation & Integrity, The Future of Brain Health: How Muse Is Revolutionizing Meditation, Sleep & Patient Care, Learn How to Unlock the Power of Your Expertise with a 90-Minute Book, Set Up Your Branded Online Store Without Inventory, Hassle, Or Tech Headaches, Turning Up the Heat on Your Cash Flow, A Deep Dive on Ai: The Opportunities, The Freedom, The Hurdles, Important Details & Health Biz Hub Happenings in 2025!, Gratitude/Holiday Catalog, Stop SENDING newsletters! Turn them into “Blogs” to Drive Traffic & Leads, Navigating Business Challenges in Health Entrepreneurship: Learnings from the Trenches]
```
