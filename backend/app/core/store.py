import uuid
from typing import List, Dict, Optional
from datetime import datetime, timedelta

# Realistic Mock Data Sources
GOVWIN_SOURCES = [
    {
        "title": "NASA SEWP VI - Enterprise IT Solutions",
        "client": "NASA",
        "desc": "Sixth generation of Solutions for Enterprise-Wide Procurements (SEWP) Government-Wide Acquisition Contract (GWAC). Scope includes comprehensive IT product and service solutions, cloud computing, and cybersecurity.",
        "val": "$20B Ceiling"
    },
    {
        "title": "AI Talent 2.0 - Artificial Intelligence Services",
        "client": "Department of Defense",
        "desc": "Basic Ordering Agreement (BOA) for AI talent services, seeking expertise in machine learning, data science, and neural network architecture to support multiple defense agencies.",
        "val": "$500M"
    },
    {
        "title": "Modern Software Delivery (MSD) MAIDIQ",
        "client": "US Army Contracting Command",
        "desc": "Development of a viable specialized solicitation for modern software delivery practices, Agile/DevSecOps services, and rapid prototyping.",
        "val": "$800M"
    },
    {
        "title": "Alliant 3 - IT Services GWAC",
        "client": "General Services Administration (GSA)",
        "desc": "Large-scale IDIQ for IT services including cloud migration, cybersecurity, software engineering, and systems creation. Successor to Alliant 2.",
        "val": "$75B Ceiling"
    },
    {
        "title": "Army Data Platform (ADP) Modernization",
        "client": "US Army Vantage",
        "desc": "Implementation of a new unified data platform for integrated analytics, decision support, and real-time dashboarding across all Army echelons.",
        "val": "$250M"
    },
    {
        "title": "SCITES - Cyber IT Enterprise Services",
        "client": "US Southern Command (SOUTHCOM)",
        "desc": "Comprehensive IT support, cybersecurity operations, and network defense services for SOUTHCOM headquarters and forward operating bases.",
        "val": "$100M / year"
    },
    {
        "title": "MOIES - IT Operations & Engineering",
        "client": "Missile Defense Agency (MDA)",
        "desc": "IT operations, infrastructure engineering, and specialized software development to support ballistic missile defense systems.",
        "val": "$450M"
    },
    {
        "title": "INL/WHP FA2 - Information Technology Services",
        "client": "Department of State",
        "desc": "Global IT support for the Bureau of International Narcotics and Law Enforcement Affairs, focused on Western Hemisphere programs.",
        "val": "$85M"
    },
    {
        "title": "Simulation and Advanced Software Services II",
        "client": "NASA Johnson Space Center",
        "desc": "Advanced simulation modeling, avionics software development, and real-time flight software support for Artemis and ISS missions.",
        "val": "$1.2B"
    },
    {
        "title": "Enterprise Cloud Transformation Services",
        "client": "Department of Transportation",
        "desc": "Seeking a vendor to migrate 800+ legacy applications to Azure Government Cloud. Must include security compliance (FedRAMP High) and devops automation.",
        "val": "$25M - $40M"
    },
    {
        "title": "Next-Gen 911 Infrastructure Upgrade",
        "client": "City of New York",
        "desc": "Modernizing emergency response systems with VoIP and real-time location tracking.",
        "val": "$85M"
    },
    {
        "title": "Digital Patient Health Records Platform",
        "client": "Veterans Affairs",
        "desc": "Unified portal for veteran health records, integrating with Cerner and legacy Vista systems.",
        "val": "$150M"
    },
    {
        "title": "Cybersecurity Operations Center Support",
        "client": "Department of Energy",
        "desc": "Staffing and tooling for 24/7 SOC operations, threat hunting, and incident response.",
        "val": "$8M / year"
    },
    {
        "title": "Cloud-Based ERP Solution",
        "client": "City of Sammamish, WA",
        "desc": "Implementation of a full-suite ERP including Financials, HR, and Payroll to replace legacy on-prem systems.",
        "val": "$3M"
    },
    {
        "title": "IT Gap Analysis & Strategic Planning",
        "client": "Tustin Police Department",
        "desc": "Comprehensive assessment of current IT infrastructure, dispatch systems, and records management to identify modernization gaps.",
        "val": "$150k"
    }
]

TENDERS_SOURCES = [
    {
        "title": "Global Supply Chain Logistics Platform",
        "client": "Maersk Line",
        "desc": "RFP for a blockchain-based tracking system for container logistics.",
        "val": "$5M"
    },
     {
        "title": "Corporate ERP Migration (SAP S/4HANA)",
        "client": "Nestle USA",
        "desc": "Greenfield implementation of S/4HANA for North American operations.",
        "val": "$20M"
    },
    {
        "title": "Smart Grid IoT Metering",
        "client": "Pacific Gas & Electric",
        "desc": "Rollout of 2M smart meters with edge computing capabilities.",
        "val": "$45M"
    },
    {
        "title": "Banking Mobile App Redevelopment",
        "client": "Chase Commercial",
        "desc": "Overhaul of commercial banking mobile experience using React Native and microservices backend.",
        "val": "$8M"
    },
    {
        "title": "Retail Analytics AI Engine",
        "client": "Target Corp",
        "desc": "Computer vision system for foot traffic analysis and shelf stocking optimization in 1800 stores.",
        "val": "$12M"
    },
    {
        "title": "Healthcare Telemedicine Platform",
        "client": "Kaiser Permanente",
        "desc": "Secure, HIPAA-compliant video consultation platform with EHR integration.",
        "val": "$15M"
    },
    {
        "title": "Autonomous Fleet Management System",
        "client": "FedEx",
        "desc": "Software for managing autonomous delivery bots and last-mile logistics optimization.",
        "val": "$30M"
    },
    {
        "title": "Energy Trading Risk Management System",
        "client": "Chevron",
        "desc": "Real-time trading platform for crude and natural gas derivatives with high-frequency data ingestion.",
        "val": "$22M"
    },
    {
        "title": "Airline Crew Scheduling Optimizer",
        "client": "Delta Air Lines",
        "desc": "AI-driven system to optimize crew rotations, minimize delays, and ensure FAA compliance.",
        "val": "$18M"
    },
    {
        "title": "Automotive Manufacturing Digital Twin",
        "client": "Ford Motor Co",
        "desc": "Digital twin solution for assembly line simulation and predictive maintenance.",
        "val": "$40M"
    }
]

GLOBAL_BANK_DRAFT = """# Proposal Draft — v0.1 (AI Generated)

**Client:** Global Bank  
**Project:** Penetration Testing & Security Audit  
**Submission Date:** 15 Jan 2026  
**Generated By:** ✍️ Drafting Agent (SmartBid.AI)

## 1. Executive Summary

Global Bank operates in a highly regulated financial environment where security, compliance, and resilience are mission-critical. This proposal outlines a comprehensive penetration testing and security audit engagement designed to identify vulnerabilities, validate compliance, and strengthen the bank’s overall security posture.

Our approach combines industry-standard security frameworks, advanced testing methodologies, and experienced security professionals to deliver actionable insights with minimal operational disruption. By proactively identifying risks and recommending prioritized remediation strategies, we help Global Bank reduce exposure to cyber threats while meeting stringent regulatory requirements.

> **AI Note:** Generated using historical financial-sector proposals and RFP risk analysis.

## 2. Scope of Work

The proposed engagement includes the following key activities:

*   External and internal network penetration testing
*   Application security testing (web and API)
*   Cloud and infrastructure security review
*   Vulnerability validation and exploitation analysis
*   Executive-level risk reporting and remediation roadmap

All testing activities will be conducted in a controlled manner, aligned with Global Bank’s operational and compliance constraints.

> **AI Note:** Scope derived from extracted RFP requirements and industry best practices.

## 3. Compliance & Standards Alignment

The security assessment will align with relevant regulatory and industry standards, including:

*   ISO/IEC 27001 and 27002
*   OWASP Top 10
*   NIST Cybersecurity Framework
*   Applicable regional banking compliance requirements

A detailed compliance mapping will be provided, linking identified risks to specific regulatory clauses to support audit readiness.

> **AI Note:** Compliance references inferred from RFP clauses indicating banking-grade security requirements.

## 4. Methodology

Our penetration testing methodology follows a structured, phased approach:

1.  **Planning & Authorization** – Finalizing scope, rules of engagement, and access approvals
2.  **Threat Modeling** – Identifying likely attack vectors relevant to financial institutions
3.  **Testing & Exploitation** – Controlled exploitation to validate real-world impact
4.  **Analysis & Validation** – Eliminating false positives and assessing business impact
5.  **Reporting & Remediation Guidance** – Delivering prioritized findings and mitigation steps

This ensures both technical depth and business relevance.

## 5. Deliverables

At the conclusion of the engagement, Global Bank will receive:

*   Detailed technical vulnerability report
*   Executive summary with risk prioritization
*   Compliance mapping document
*   Remediation recommendations and security roadmap
*   Optional re-testing after fixes (if required)

## 6. Pricing Summary (Indicative)

| Item | Description | Estimated Cost |
| :--- | :--- | :--- |
| Security Audit & Penetration Testing | Full-scope engagement | $450,000 |

Final pricing may be adjusted based on confirmed scope and timelines.

> **AI Note:** Pricing aligned with recommended bid optimized for win probability.

## 7. Conclusion

SmartBid.AI recommends this structured security audit approach to help Global Bank proactively strengthen its defenses, maintain regulatory compliance, and reduce operational risk. We look forward to collaborating closely to deliver a secure, compliant, and resilient outcome.

**Status**: 🟡 Draft v0.1 – Pending Human Review
"""

class BidStore:
    def __init__(self):
        self.bids: List[Dict] = []
        self.tenders: List[Dict] = []
        self._seed_data()

    def _seed_data(self):
        # 1. Active Pipeline (The Kanban Board) - Rich Data
        self.bids = [
            
           {
                "id": "bid-2",
                "client": "Global Bank",
                "summary": "Penetration Testing & Security Audit.",
                "stage": "drafting", # Moved to drafting to match the prompt
                "agent_status": "Drafting Response",
                "date": "1 week ago",
                "messages": 3,
                "files": 5,
                 "value": "$450k",
                "win_prob": 45,
                "deadline": "15 Jan 2026",
                "analytics": {
                    "win_probability": 45,
                    "risks": [
                        {"risk": "Compliance Strictness", "impact": "High", "mitigation": "Partner with Legal Firm", "category": "Compliance"},
                        {"risk": "Data Privacy", "impact": "Critical", "mitigation": "Anonymize Test Data", "category": "Security"},
                        {"risk": "Timeline Compression", "impact": "Medium", "mitigation": "Parallel Testing Streams", "category": "Operational"}
                    ],
                    "competitiveness": "Medium - Many niche security firms bidding. Key differentiator: AI-driven remediation roadmap."
                },
                "draft": {
                    "version": "v0.1",
                    "content": GLOBAL_BANK_DRAFT
                },
                "pricing": {
                     "min": 400000, "max": 500000, "recommended": 450000,
                     "justification": "Based on 800 hours @ $500/hr blended rate for specialized security consultants.",
                     "competitors": [
                         {"name": "SecureCorp", "est_price": "$480k", "strength": "Established Reputation"},
                         {"name": "HackDefend", "est_price": "$420k", "strength": "Low Cost Provider"}
                     ]
                },
                "agents": [
                    {"name": "Discovery Agent", "status": "Idle", "action": "Scanning for addendums...", "color": "blue"},
                    {"name": "Analysis Agent", "status": "Active", "action": "Mapping NIST controls to RFP", "color": "purple"},
                    {"name": "Drafting Agent", "status": "Active", "action": "Refining Executive Summary", "color": "orange"},
                    {"name": "Pricing Agent", "status": "Idle", "action": "Monitoring competitor rates", "color": "green"}
                ]
            },
            {
                "id": "bid-1",
                "client": "Acme Corp",
                "summary": "Cloud Migration RFP - Enterprise Scale.",
                "stage": "drafting",
                "agent_status": "Drafting Response",
                "date": "2 days ago",
                "messages": 12,
                "files": 4,
                "value": "$1.2M",
                "win_prob": 78,
                "deadline": "20 Dec 2025",
                "analytics": {
                    "win_probability": 78,
                    "risks": [
                        {"risk": "Tight Timeline", "impact": "High", "mitigation": "Add 2 senior devs", "category": "Operational"},
                        {"risk": "Legacy Data Format", "impact": "Medium", "mitigation": "Use automated ETL tools", "category": "Technical"}
                    ],
                    "competitiveness": "High - Our cloud experience is a strong match."
                },
                "draft": {
                    "version": "v2.1",
                    "content": "# Executive Summary\n\nAcme Corp's move to the cloud represents a pivotal moment... \n\n## Our Approach\nWe propose a phased migration strategy..."
                },
                "pricing": {
                    "min": 1000000,
                    "max": 1400000,
                    "recommended": 1200000,
                    "justification": "Based on 2000 hours @ $150/hr + Infrastructure costs.",
                    "competitors": [
                        {"name": "TechGiant", "est_price": "$1.5M", "strength": "Brand Name"},
                        {"name": "BudgetDev", "est_price": "$900k", "strength": "Low Cost"}
                    ]
                },
                "agents": [
                    {"name": "Discovery Agent", "status": "Idle", "action": "Monitoring", "color": "blue"},
                    {"name": "Drafting Agent", "status": "Active", "action": "Editing Technical Approach", "color": "orange"}
                ]
            },
             {
                "id": "bid-4",
                "client": "EduTech Inc",
                "summary": "LMS AI features integration.",
                "stage": "review",
                "agent_status": "Manager Review",
                "date": "3 weeks ago",
                "messages": 24,
                "files": 8,
                 "value": "$1.5M",
                "win_prob": 92,
                 "analytics": {}, "draft": {}, "pricing": {}, "agents": []
            },
             {
                "id": "bid-5",
                "client": "LogisticsCo",
                "summary": "Route Optimization Engine.",
                "stage": "analysis",
                "agent_status": "Calculating Pricing",
                "date": "4 days ago",
                "messages": 5,
                "files": 1,
                 "value": "$800k",
                "win_prob": 65,
                 "analytics": {}, "draft": {}, "pricing": {}, "agents": []
            }
        ]

        # 2. Discovery Feed - Massive Scraped List
        for i, src in enumerate(GOVWIN_SOURCES):
            self.tenders.append({
                "id": f"gov-{i}",
                "source": "GovWin",
                "link": "https://iq.govwin.com/neo/opportunity/view...",
                "title": src["title"],
                "client": src["client"],
                "deadline": (datetime.now() + timedelta(days=10 + i*5)).strftime("%Y-%m-%d"),
                "value": src["val"],
                "match_score": 85 + (i % 10), 
                "status": "new",
                "description": src["desc"]
            })
            
        for i, src in enumerate(TENDERS_SOURCES):
             self.tenders.append({
                "id": f"comm-{i}",
                "source": "Tenders.com",
                "link": "https://www.tenders.com/global/...",
                "title": src["title"],
                "client": src["client"],
                "deadline": (datetime.now() + timedelta(days=20 + i*2)).strftime("%Y-%m-%d"),
                "value": src["val"],
                "match_score": 60 + (i*5),
                "status": "new",
                "description": src["desc"]
            })

    def get_bids(self):
        return self.bids

    def get_bid(self, bid_id: str):
        return next((b for b in self.bids if b["id"] == bid_id), None)

    def add_bid(self, bid: Dict):
        self.bids.insert(0, bid)
        return bid
        
    def update_bid_stage(self, bid_id: str, stage: str):
        bid = self.get_bid(bid_id)
        if bid:
            bid["stage"] = stage
            if stage == "analysis": bid["agent_status"] = "Analyzing..."
            if stage == "drafting": bid["agent_status"] = "Drafting..."
            if stage == "review": bid["agent_status"] = "Ready for Review"
            return bid
        return None

    def get_tenders(self):
        return self.tenders

    def convert_tender_to_bid(self, tender_id: str):
        tender = next((t for t in self.tenders if t["id"] == tender_id), None)
        if not tender:
            return None
        
        new_bid = {
            "id": str(uuid.uuid4()),
            "client": tender["client"],
            "summary": tender["title"],
            "stage": "analysis", # Start at Analysis to show immediate agent action
            "agent_status": "Initializing Agents...",
            "date": datetime.now().strftime("%d %b"),
            "messages": 0,
            "files": 0,
            "win_prob": tender["match_score"], 
            "value": tender["value"],
            "deadline": tender["deadline"],
            "analytics": {
                 "win_probability": tender["match_score"],
                 "risks": [{"risk": "Unknown Scope", "impact": "Medium", "mitigation": "Request Briefing", "category": "General"}],
                 "competitiveness": "Unknown"
            },
            "draft": {"content": "Pending Analysis..."},
            "pricing": {"min": 0, "max": 0, "recommended": 0, "competitors": []},
            "agents": [
                 {"name": "Discovery Agent", "status": "Active", "action": "Parsing requirements", "color": "blue"},
                 {"name": "Analysis Agent", "status": "Pending", "action": "Waiting for data", "color": "purple"}
            ]
        }
        
        self.bids.insert(0, new_bid)
        self.tenders = [t for t in self.tenders if t["id"] != tender_id]
        return new_bid

store = BidStore()
