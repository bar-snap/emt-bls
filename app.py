
import streamlit as st

st.set_page_config(page_title="EMT Branching Scenario (BLS)", page_icon="🚑", layout="centered")

# ----------------------
# Simple Scenario Store (BLS-only)
# ----------------------
SCENARIO = {
    "meta": {
        "id": "bls_chest_pain_v1",
        "title": "BLS: Chest Pain, Borderline BP (Nitro Trap)",
        "author": "EMS Instructor",
        "version": "1.0",
        "als_eta_min": 30,
        "transport_min": 8
    },
    "start": "N1",
    "nodes": {
        "N1": {
            "description": (
                "62-year-old male on a couch, clutching chest, anxious.\n"
                "Chief complaint: crushing chest pain radiating to left arm.\n\n"
                "Vitals: BP 90/60, HR 112, RR 20, SpO2 96% RA, Pain 6/10.\n"
                "Skin cool/clammy. PMH: HTN, CAD. Meds: nitro PRN, aspirin daily. Allergies: NKDA.\n"
                "ALS ETA ~ 30 min; hospital ~ 8 min away."
            ),
            "question": "What is your first move? (BLS-level, no monitor/12-lead)",
            "choices": [
                {
                    "key": "A",
                    "text": "Assist patient with prescribed nitroglycerin now.",
                    "feedback": "Contraindicated: SBP < 100 mmHg risks hypotension and LOC.",
                    "effects": {"bp": -20, "hr": +10, "rr": +2, "spo2": 0, "pain": -1, "loc_delta": 0},
                    "next": "N2_Hypotension"
                },
                {
                    "key": "B",
                    "text": "Withhold nitro; O2 only if SpO2 < 94%; give ASA 324 mg if not taken; prepare rapid transport.",
                    "feedback": "Correct BLS management for chest pain with low BP; avoid preload reduction.",
                    "effects": {"bp": 0, "hr": -5, "rr": 0, "spo2": +1, "pain": -1, "loc_delta": 0},
                    "next": "N2_Transport"
                },
                {
                    "key": "C",
                    "text": "Have the patient walk to the stretcher to get moving.",
                    "feedback": "Exertion raises myocardial demand; avoid ambulation in suspected ACS.",
                    "effects": {"bp": -5, "hr": +15, "rr": +4, "spo2": -1, "pain": +1, "loc_delta": 0},
                    "next": "N2_Transport"
                },
                {
                    "key": "D",
                    "text": "Sit and gather full SAMPLE history before anything else.",
                    "feedback": "History matters, but start time-sensitive care and transport in parallel.",
                    "effects": {"bp": 0, "hr": 0, "rr": 0, "spo2": 0, "pain": 0, "loc_delta": 0},
                    "next": "N2_Transport"
                }
            ]
        },
        "N2_Hypotension": {
            "description": (
                "After nitro, patient reports dizziness; pale and weak.\n"
                "BP trending down, HR up. You are still on scene."
            ),
            "question": "Next best action at BLS level?",
            "choices": [
                {
                    "key": "A",
                    "text": "Lay flat, consider slight leg elevation, immediate transport.",
                    "feedback": "Best supportive care for post-nitro hypotension; move now.",
                    "effects": {"bp": +10, "hr": -5, "rr": 0, "spo2": 0, "pain": 0, "loc_delta": 0},
                    "next": "N3_Transport"
                },
                {
                    "key": "B",
                    "text": "Assist another nitro since pain continues.",
                    "feedback": "Unsafe - would further reduce BP and risk collapse.",
                    "effects": {"bp": -15, "hr": +10, "rr": +2, "spo2": -1, "pain": 0, "loc_delta": -1},
                    "next": "N3_Transport"
                },
                {
                    "key": "C",
                    "text": "Sit upright to ease breathing.",
                    "feedback": "Upright reduces preload and can worsen hypotension.",
                    "effects": {"bp": -5, "hr": +5, "rr": 0, "spo2": 0, "pain": 0, "loc_delta": 0},
                    "next": "N3_Transport"
                },
                {
                    "key": "D",
                    "text": "Delay transport to wait for medic on scene.",
                    "feedback": "Wrong priority; hospital is closer than ALS ETA.",
                    "effects": {"bp": -2, "hr": +2, "rr": 0, "spo2": 0, "pain": 0, "loc_delta": 0},
                    "next": "N3_Transport"
                }
            ]
        },
        "N2_Transport": {
            "description": (
                "You are packaging for transport. ALS still ~30 min out; hospital 8 min away.\n"
                "Pain persists; vitals borderline but stable."
            ),
            "question": "What is the best next step?",
            "choices": [
                {
                    "key": "A",
                    "text": "Assist nitro since chest pain persists.",
                    "feedback": "Still contraindicated at SBP ~90. Avoid nitro.",
                    "effects": {"bp": -10, "hr": +5, "rr": 0, "spo2": 0, "pain": -1, "loc_delta": 0},
                    "next": "N3_Transport"
                },
                {
                    "key": "B",
                    "text": "Reassure, monitor ABCs, continue transport, update dispatch/receiving facility.",
                    "feedback": "Ideal BLS care: supportive, minimize exertion, expedite transport.",
                    "effects": {"bp": 0, "hr": -2, "rr": 0, "spo2": 0, "pain": -1, "loc_delta": 0},
                    "next": "N3_Transport"
                },
                {
                    "key": "C",
                    "text": "Stand the patient up to load faster.",
                    "feedback": "Avoid unnecessary exertion; can worsen ischemia/hypotension.",
                    "effects": {"bp": -5, "hr": +10, "rr": +3, "spo2": -1, "pain": +1, "loc_delta": 0},
                    "next": "N3_Transport"
                },
                {
                    "key": "D",
                    "text": "Give aspirin 324 mg if not already.",
                    "feedback": "Appropriate BLS intervention; improves outcomes in suspected ACS.",
                    "effects": {"bp": 0, "hr": 0, "rr": 0, "spo2": 0, "pain": -1, "loc_delta": 0},
                    "next": "N3_Transport"
                }
            ]
        },
        "N3_Transport": {
            "description": (
                "En route: patient still notes mild chest pain; vitals borderline. "
                "ALS remains far; ED arrival in minutes."
            ),
            "question": "During transport, best course?",
            "choices": [
                {
                    "key": "A",
                    "text": "Repeat nitro to ease pain.",
                    "feedback": "Contraindicated at low SBP; risks decompensation.",
                    "effects": {"bp": -10, "hr": +5, "rr": +1, "spo2": -1, "pain": 0, "loc_delta": 0},
                    "next": "END"
                },
                {
                    "key": "B",
                    "text": "Continue ABC monitoring, reassure, O2 if SpO2 < 94%, rapid transport, hospital alert.",
                    "feedback": "Correct. Treat what you can at BLS and do not delay definitive care.",
                    "effects": {"bp": 0, "hr": -2, "rr": 0, "spo2": +1, "pain": -1, "loc_delta": 0},
                    "next": "END"
                },
                {
                    "key": "C",
                    "text": "Stop and wait for ALS intercept.",
                    "feedback": "Hospital is closer than ALS; do not delay.",
                    "effects": {"bp": 0, "hr": 0, "rr": 0, "spo2": 0, "pain": 0, "loc_delta": 0},
                    "next": "END"
                },
                {
                    "key": "D",
                    "text": "Silence the siren and chat about football to distract him.",
                    "feedback": "Comfort is fine, but do not minimize acuity; continue appropriate monitoring.",
                    "effects": {"bp": 0, "hr": 0, "rr": 0, "spo2": 0, "pain": 0, "loc_delta": 0},
                    "next": "END"
                }
            ]
        }
    }
}

# ----------------------
# State
# ----------------------
def init_state():
    if "started" not in st.session_state:
        st.session_state.started = False
        st.session_state.current = SCENARIO["start"]
        st.session_state.vitals = {"bp": 90, "bp_d": 60, "hr": 112, "rr": 20, "spo2": 96, "pain": 6, "loc": "Alert"}
        st.session_state.log = []

def apply_effects(effects: dict):
    v = st.session_state.vitals
    v["bp"] = max(50, v["bp"] + effects.get("bp", 0))
    v["bp_d"] = max(30, v["bp_d"] + int(effects.get("bp", 0) * 0.6))  # simple tether
    v["hr"] = max(30, v["hr"] + effects.get("hr", 0))
    v["rr"] = max(6,  v["rr"] + effects.get("rr", 0))
    v["spo2"] = max(70, min(100, v["spo2"] + effects.get("spo2", 0)))
    v["pain"] = max(0, min(10, v["pain"] + effects.get("pain", 0)))
    # LOC scale
    loc_delta = effects.get("loc_delta", 0)
    loc_scale = ["Unresponsive", "Pain", "Verbal", "Alert"]
    idx = loc_scale.index(st.session_state.vitals["loc"])
    new_idx = min(max(0, idx + loc_delta), len(loc_scale)-1)
    st.session_state.vitals["loc"] = loc_scale[new_idx]

def render_vitals():
    v = st.session_state.vitals
    text = (
        f"**Vitals**  \n"
        f"- BP: **{v['bp']}/{v['bp_d']}** mmHg  \n"
        f"- HR: **{v['hr']}** bpm  \n"
        f"- RR: **{v['rr']}** /min  \n"
        f"- SpO2: **{v['spo2']}%**  \n"
        f"- Pain: **{v['pain']}/10**  \n"
        f"- LOC: **{v['loc']}**"
    )
    st.markdown(text)

def reset_scenario():
    keys = ["started", "current", "vitals", "log"]
    for k in keys:
        if k in st.session_state:
            del st.session_state[k]
    init_state()

# ----------------------
# UI
# ----------------------
init_state()

st.title("EMT Branching Scenario — BLS")
st.caption("Choices always progress; outcomes reflect your decisions.")

with st.expander("Scenario Info", expanded=False):
    st.json(SCENARIO["meta"])

if not st.session_state.started:
    st.write("Press **Start** to begin the case.")
    if st.button("Start", type="primary"):
        st.session_state.started = True
        st.rerun()
else:
    node_id = st.session_state.current
    node = SCENARIO["nodes"].get(node_id, None)

    if node_id == "END" or node is None:
        st.success("Scenario complete.")
        render_vitals()
        st.subheader("Debrief")
        for i, step in enumerate(st.session_state.log, 1):
            st.markdown(f"**Step {i}:** You chose **{step['choice']}** — {step['text']}")
            st.markdown(f"> Feedback: {step['feedback']}")
            pv = step["post_vitals"]
            st.markdown(f"*Post-choice vitals:* BP {pv['bp']}/{pv['bp_d']}, HR {pv['hr']}, RR {pv['rr']}, SpO2 {pv['spo2']}%, Pain {pv['pain']}/10, LOC {pv['loc']}")
            st.divider()
        if st.button("Restart", use_container_width=True):
            reset_scenario()
            st.rerun()
    else:
        # Narrative
        st.markdown("### Scene")
        st.write(node["description"])
        render_vitals()

        st.markdown("### Decision")
        st.write(node["question"])

        chosen = None
        for choice in node["choices"]:
            if st.button(f"{choice['key']}) {choice['text']}", use_container_width=True):
                chosen = choice

        if chosen:
            # Apply effects, log, and move on
            apply_effects(chosen.get("effects", {}))
            st.session_state.log.append({
                "node": node_id,
                "choice": chosen["key"],
                "text": chosen["text"],
                "feedback": chosen["feedback"],
                "post_vitals": st.session_state.vitals.copy()
            })
            st.session_state.current = chosen.get("next", "END")
            st.rerun()
