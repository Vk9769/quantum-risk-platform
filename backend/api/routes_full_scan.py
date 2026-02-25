from fastapi import APIRouter
import asyncio

# ================= DISCOVERY =================
from discovery.tls_scanner import scan_tls
from discovery.api_mapper import map_apis
from discovery.cbom_generator import generate_cbom

# ================= ANALYSIS =================
from analysis.risk_engine import calculate_risk
from analysis.quantum_timeline import estimate_quantum_break
from analysis.risk_visualizer import generate_risk_graph
from analysis.ai_explainer import generate_ai_explanation
from analysis.severity_engine import calculate_severity

# ================= CLASSIFICATION =================
from classification.classifier import classify

# ================= REMEDIATION =================
from remediation.config_generator import generate_remediation
from remediation.playbook_generator import generate_playbook

# ================= VALIDATION =================
from validation.oqs_validator import validate_config


router = APIRouter()


async def async_tls_scan(domain):
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, scan_tls, domain)


async def async_api_map(domain):
    loop = asyncio.get_event_loop()
    return await loop.run_in_executor(None, map_apis, domain)


@router.get("/full-scan")
async def full_scan(domain: str):

    # ================= 1️⃣ DISCOVERY (PARALLEL) =================

    tls_task = async_tls_scan(domain)
    api_task = async_api_map(domain)

    tls_data, api_map = await asyncio.gather(
        tls_task,
        api_task
    )

    # ================= 2️⃣ CBOM =================

    cbom = generate_cbom(tls_data)
    cbom["external_services"] = api_map.get("external_services", [])
    cbom["api_endpoints"] = api_map.get("api_endpoints", [])

    # ================= 3️⃣ ANALYSIS =================

    risk_score, risk_level = calculate_risk(cbom)

    quantum_timeline = estimate_quantum_break(cbom)
    risk_graph = generate_risk_graph(risk_score)

    severity_data = calculate_severity(risk_score)

    # ================= 4️⃣ CLASSIFICATION =================

    classification = classify(cbom)

    # ================= 5️⃣ REMEDIATION =================

    remediation_steps = generate_remediation(cbom)
    playbook = generate_playbook(cbom)

    # ================= 6️⃣ VALIDATION =================

    certification = validate_config(remediation_steps)

    # ================= 🤖 AI EXPLANATION =================

    ai_explanation = generate_ai_explanation(
        cbom,
        risk_level,
        classification,
        quantum_timeline
    )

    # ================= FINAL RESPONSE (DASHBOARD READY) =================

    return {
        "asset": {
            "domain": domain,
            "classification": classification,
            "severity": severity_data
        },

        "tls_details": tls_data,
        "cbom": cbom,

        "risk": {
            "score": risk_score,
            "level": risk_level,
            "quantum_break_estimate": quantum_timeline,
            "graph": risk_graph
        },

        "ai_security_assistant": {
            "explanation": ai_explanation,
            "playbook": playbook
        },

        "remediation_steps": remediation_steps,
        "certification_status": certification
    }