import json
from pathlib import Path

root = Path(r"E:\Github Automation\FluxxyyLab-skill")
out = root / "data" / "persona_catalog.json"

clusters = [
    ("founder_ceo", ["startup_ceo", "smb_ceo", "enterprise_ceo", "competitor_ceo"], 24),
    ("product", ["growth_pm", "platform_pm", "consumer_pm", "b2b_pm"], 24),
    ("engineering", ["frontend_eng", "backend_eng", "mobile_eng", "data_eng", "security_eng", "devops_eng"], 36),
    ("marketing", ["performance_marketer", "content_marketer", "brand_marketer", "lifecycle_marketer"], 24),
    ("influencer_creator", ["micro_creator", "mid_creator", "macro_creator", "niche_creator"], 24),
    ("trader_investor", ["retail_trader", "swing_trader", "value_investor", "growth_investor", "risk_averse_investor"], 30),
    ("sales_gtm", ["sdr", "ae", "sales_manager", "partnerships_lead"], 24),
    ("support_success", ["support_rep", "customer_success", "onboarding_specialist"], 18),
    ("finance_procurement", ["cfo", "procurement_head", "budget_owner"], 18),
    ("policy_legal", ["regulator", "privacy_counsel", "compliance_officer", "policy_advisor"], 24),
    ("general_consumers", ["student", "parent", "freelancer", "small_business_owner", "budget_user", "power_user", "skeptic"], 42),
    ("regional_segments", ["north_america", "europe", "india", "se_asia", "latin_america", "africa"], 36),
]

regions = ["NA", "EU", "IN", "SEA", "LATAM", "MEA"]
ages = ["18-24", "25-34", "35-44", "45-54", "55+"]
risk_biases = ["low", "medium", "high"]
adoption_styles = ["early", "mainstream", "late", "skeptical"]

personas = []
idx = 1
for cluster, archetypes, count in clusters:
    for i in range(count):
        archetype = archetypes[i % len(archetypes)]
        persona = {
            "id": f"P{idx:03d}",
            "cluster": cluster,
            "archetype": archetype,
            "region": regions[i % len(regions)],
            "age_band": ages[i % len(ages)],
            "risk_bias": risk_biases[i % len(risk_biases)],
            "adoption_style": adoption_styles[i % len(adoption_styles)],
            "debate_weight": round(0.8 + ((i % 7) * 0.07), 2)
        }
        personas.append(persona)
        idx += 1

assert len(personas) == 324

payload = {
    "name": "FluxxyyLab Persona Catalog",
    "version": "1.0.0",
    "total_personas": len(personas),
    "personas": personas
}

out.write_text(json.dumps(payload, indent=2), encoding="utf-8")
print(f"Wrote {len(personas)} personas -> {out}")
