"""Generate both lecture decks (Version A: boxes on the step slides;
Version B: box slides right after the step that uses them)."""
import json, os, sys

NOW = "2026-12-04T18:01:08Z"
ROOT = "/home/claude/lecture"

# ------------------------------------------------------------------ helpers
def ref(box):
    """Coloured box reference, e.g. ref('A.3')."""
    cls = {"A": "ra", "B": "rb", "C": "rc", "D": "rd"}[box[0]]
    return f'<span class="{cls}"><b>Box {box}</b></span>'

FOOT = '<p class="foot">Minor OT triage clinic · Referrals to the minor OT</p>'

def section(sid, body, notes, cls="", trans="fade"):
    c = f' class="{cls}"' if cls else ""
    return (f'<section id="{sid}"{c} data-transition="{trans}">\n{body}\n{FOOT}\n'
            f'<aside>{notes}</aside>\n</section>\n')

def stephead(num, eyebrow, title):
    return (f'<div class="stephead">\n<p class="num">{num}</p>\n<div class="sq">'
            f'<p class="eyebrow">{eyebrow}</p>\n<h2 class="t">{title}</h2></div>\n</div>')

def rows(items, small=False):
    cls = "rows small" if small else "rows"
    out = [f'<div class="{cls}">']
    for c, d in items:
        out.append(f'<div class="row"><p class="c">{c}</p>'
                   f'<x-shape kind="arrow-right" class="arr"></x-shape>'
                   f'<p class="d">{d}</p></div>')
    out.append("</div>")
    return "\n".join(out)

def yn(no_text):
    return ('<div class="yn"><p class="yes">YES: STOP and refer as shown</p>'
            f'<p class="no">NO: {no_text}</p></div>')

def cont(text):
    return f'<p class="cont">{text}</p>'

def box(letter, title, inner, extra_cls=""):
    k = letter[0].lower()
    return (f'<div class="box {k} {extra_cls}">\n<p class="bh">Box {letter} · {title}</p>\n'
            f'<div class="bb">\n{inner}\n</div>\n</div>')

def kv(label, html):
    return f'<p class="kvp"><b>{label}</b> {html}</p>'

# ------------------------------------------------------------------ box content
A3_LIST = ('<ul class="bl">'
           '<li>Pigmented lesion with <b>any one ABCDE warning sign of melanoma (skin cancer)</b>: <b>A</b>symmetry · irregular <b>B</b>order · <b>C</b>olor variation · <b>D</b>iameter over 6 mm · <b>E</b>volving (any change in size, shape or color)</li>'
           '<li>Ulcer or lesion not healed after 4 weeks</li>'
           '<li>Bleeding without trauma</li>'
           '<li>Palpable regional lymph node over 1 cm</li></ul>')
A4_LIST = ('<ul class="bl">'
           '<li>5 cm or larger in its <b>longest diameter</b></li>'
           '<li>Deep to fascia; hard or fixed</li>'
           '<li>Painful without infection</li>'
           '<li>Growing, or clearly larger within 3 months</li>'
           '<li>Recurrence after excision</li>'
           '<li>Palpable regional lymph node over 1 cm</li></ul>')
B_USE = (f'A lump with any red flag ({ref("A.4")}), or uncertain diagnosis, depth or size; '
         'lipoma 5 cm or larger (longest diameter), deep to fascia, or intramuscular; any groin lump '
         f'(rule out hernia or aneurysm). Skin lesions go to {ref("C")} instead.')
B_DO = ('<ol class="bl">'
        '<li>Request a soft tissue ultrasound.</li>'
        '<li>Book a revisit OPD 2 within 4 weeks.</li>'
        f'<li><b>Write the note in the system before the patient leaves</b> ({ref("D")}).</li></ol>')
B_REV = ('Make the diagnosis with the result, then escalate: specialist OPD, or minor OT '
         'only if the inclusion criteria are met.')
C_REF = ('Surgical dermatology clinic, <b>Dermatology Department</b>, OPD 10, Mondays. '
         '<b>This is a Dermatology Department clinic, not part of the Department of Surgery.</b>')
C_USE = (f'A <b>skin lesion</b> (epidermis or dermis) with any skin red flag ({ref("A.3")}), '
         'a non-healing lesion, suspected skin cancer, or a diagnosis the triage doctor '
         'cannot make.')
D_NOTE = ('<b>Every patient seen in this clinic MUST have a note written in the system</b>, '
          'and every referral to minor OT before booking: history, examination, working '
          'diagnosis, and plan (reason for minor OT).')
D_REV = 'Record what was requested and why, so the revisit doctor can act on it.'
D_FIELDS = ('Site; size (cm); duration; growth or change; imaging if any; current '
            'medications (especially anticoagulants / antiplatelets); comorbidities; allergies.')
D_INC = ('No note or missing fields: returned to the referrer to complete. '
         'The patient is not discharged.')
A1 = 'Longest diameter, measured with a tape and recorded in cm in the note.'
A2 = ('In the subcutaneous tissue and mobile. Fixed, tethered, or unclear depth is not '
      'superficial.')

# ------------------------------------------------------------------ slides
S = {}

S["cover"] = f'''<section id="cover" class="cover" data-transition="fade">
<p class="eyebrow light">General Surgery · Jaber Al-Ahmad Hospital</p>
<h1 class="ct">Minor OT Triage Clinic Referral Protocol</h1>
<p class="csub">Referrals to the minor OT: who we refer, and where everyone else goes</p>
<div class="cline"></div>
<p class="cby">Dr. Mohammed Alterki · Assistant Registrar, General Surgery</p>
<p class="cby">Dr. Futoon Almutairi · Assistant Registrar, General Surgery</p>
<p class="cby">Dr. Zaid Idrees · Assistant Registrar, General Surgery</p>
<aside>Welcome. This session covers one thing: how the triage clinic decides which patients are referred to the minor OT, and where every other patient goes instead. By the end you should be able to take any referral and run it through six yes or no questions.</aside>
</section>
'''

S["scope"] = section("scope", f'''<p class="eyebrow">What this lecture covers</p>
<h2 class="t">This lecture is about referrals to the minor OT</h2>
<div class="cards3">
<div class="card"><p class="clab">Minor OT takes</p><p class="cbody">A closed list of benign, superficial lesions removed under <b>local anesthesia alone</b>: lipoma, epidermoid or sebaceous cyst, skin tag, ingrown toenail (not infected).</p></div>
<div class="card"><p class="clab">Everyone else</p><p class="cbody">Is referred to the right service: casualty, another specialty, a consultant-led unit, or an ultrasound and revisit.</p></div>
<div class="card"><p class="clab">Who decides</p><p class="cbody">Junior doctors in a high-flow triage clinic. The protocol turns every decision into a question you can answer YES or NO.</p></div>
</div>''',
 "Make the scope clear first. This is not a full surgical guideline: it is the triage clinic's referral protocol for the minor OT. Anything not on the closed list does not go to minor OT.", cls="alt")

NOTE_HEAD = '''<p class="eyebrow">Before anything else</p>
<p class="must">You <u>MUST</u> write a note in the system for every patient, especially those booked for a revisit.</p>'''

S["noteA"] = section("note", NOTE_HEAD + "\n" + box("D", "Notes and referral fields",
    kv("Note in the system:", D_NOTE) + "\n" + kv("Revisit patients:", D_REV) + "\n"
    + kv("Required fields:", D_FIELDS) + "\n" + kv("Incomplete referral:", D_INC), "wide"),
 "This is the one rule that applies to every patient, whatever the outcome. Box D says what goes in the note. Revisit patients matter most: the doctor who sees them next has only your note to act on.")

S["noteB"] = section("note", NOTE_HEAD + f'''
<p class="lead">This applies whatever the outcome: minor OT, another service, or a revisit. The revisit doctor has only your note to act on.</p>
<p class="pointer">What the note must contain is in {ref("D")}, on the next slide.</p>''',
 "This is the one rule that applies to every patient, whatever the outcome. The details of what goes in the note are in Box D, which is on the next slide.")

S["boxD"] = section("boxD", f'''<p class="eyebrow">Reference box</p>
<h2 class="t">{ref("D")} Notes and referral fields</h2>
''' + box("D", "Notes and referral fields",
    kv("Note in the system:", D_NOTE) + "\n" + kv("Revisit patients:", D_REV) + "\n"
    + kv("Required fields:", D_FIELDS) + "\n" + kv("Incomplete referral:", D_INC), "wide"),
 "Box D. Every patient gets a note; every minor OT referral gets a note before booking. For revisits, write what you requested and why. Missing note or fields: the referral goes back to the referrer, and the patient is not discharged.", cls="boxslide")

S["howto"] = section("howto", f'''<p class="eyebrow">How to use the protocol</p>
<h2 class="t">Six questions, in order. Start at step 1.</h2>
<div class="hw">
<div class="hwrules">
<div class="rule yesr"><p class="rk">YES</p><p class="rt"><b>STOP.</b> Refer to the service shown. Do not go to the next step.</p></div>
<div class="rule nor"><p class="rk">NO</p><p class="rt"><b>Go to the next step.</b> Only if all six steps are NO: refer to the minor OT.</p></div>
<p class="unsure">Unsure? Treat it as <b>YES</b>.</p>
</div>
<ol class="qlist">
<li>Is it infected?</li>
<li>Is the patient under 12 years old?</li>
<li>Is the lesion at a special site?</li>
<li>Is there a red flag, or is the diagnosis unclear?</li>
<li>Is it outside what minor OT does?</li>
<li>Is the patient unfit for local anesthesia alone?</li>
</ol>
</div>''',
 "The whole protocol is these six questions. You only move forward on a NO. Any YES ends the triage: refer the patient as the step says. If you are unsure, that counts as YES. Only a patient with six NOs is referred to the minor OT.", cls="alt")

S["step1"] = section("step1", stephead("1", "Step 1 of 6", "Is it infected?") + "\n" + rows([
    ("Abscess at any site (including pilonidal), paronychia, infected ingrown toenail, infected or inflamed cyst",
     "<b>Casualty</b>, per the Department of Surgery abscess I&amp;D protocol"),
]) + "\n" + cont("Once settled, re-refer a toenail or cyst to this clinic (cyst: 6 weeks or more).") + "\n" + yn("go to step 2"),
 "Infection first. Abscesses and anything acutely infected are casualty work under the department's abscess protocol, not triage clinic work. A toenail or cyst can come back to us once settled; cysts after at least 6 weeks.", cls="step")

S["step2"] = section("step2", stephead("2", "Step 2 of 6", "Is the patient under 12 years old?") + "\n" + rows([
    ("Age under 12 years, <b>except if circumcision; see step 5</b>",
     "<b>Pediatric surgery</b>, New Maternity Hospital"),
]) + "\n" + yn("go to step 3"),
 "Children under 12 go to pediatric surgery at the New Maternity Hospital. The one exception is circumcision, which has its own rule in step 5.", cls="step")

S["step3a"] = section("step3a", stephead("3", "Step 3 of 6 · Head and neck", "Is the lesion at a special site?") + "\n" + rows([
    ("Face", "<b>Plastics triage OPD</b> (Wed) or <b>surgical dermatology</b>, Dermatology Department (OPD 10, Mon)"),
    ("Ear or nose", "<b>ENT</b> or <b>plastics triage OPD</b> (Wed)"),
    ("Around the eye (periorbital)", "<b>Ophthalmology</b>"),
    ("Neck lumps, lymph nodes, thyroid, salivary glands", "<b>ENT</b> or <b>endocrine surgical unit</b>"),
]) + "\n" + cont("Step 3 continues on the next two slides."),
 "Some sites belong to another specialty, whatever the lesion. Head and neck first: face to plastics triage or surgical dermatology, ear and nose to ENT or plastics, periorbital to ophthalmology, neck lumps to ENT or the endocrine surgical unit.", cls="step")

S["step3b"] = section("step3b", stephead("3", "Step 3 of 6 · Breast, genital area, vessels", "Is the lesion at a special site?") + "\n" + rows([
    ("Breast, <b>except gynecomastia; see step 5</b>", "<b>Breast surgical unit</b>"),
    ("Genital or perianal", "<b>Urology</b> or <b>colorectal surgical unit</b>"),
    ("Axilla, cubital or popliteal fossa, posterior neck triangle; over a major vessel, nerve, or implant (port, pacemaker)",
     "<b>Consultant-led surgical unit</b>"),
]) + "\n" + cont("Step 3 continues on the next slide."),
 "Breast lumps go to the breast surgical unit; gynecomastia is handled in step 5. Genital and perianal lesions go to urology or colorectal. Anything near major vessels, nerves or an implant goes to the consultant-led unit, not minor OT.", cls="step")

S["step3c"] = section("step3c", stephead("3", "Step 3 of 6 · Hand and diabetic foot", "Is the lesion at a special site?") + "\n" + rows([
    ("Hand, fingers, palm, <b>except if vascular lesion; see step 4</b>",
     "<b>Orthopedic triage clinic</b> (no appointment needed)"),
    ("Foot in a diabetic patient: any diabetes-related problem (e.g. ulcer, non-healing wound, callus, numb or poorly perfused foot)",
     "<b>Consultation to diabetic foot</b>"),
]) + "\n" + yn("go to step 4"),
 "Hand lesions go to the orthopedic triage clinic, which needs no appointment, except vascular lesions such as a glomus tumour, which follow step 4. A diabetic patient with a diabetes-related foot problem gets a consultation to the diabetic foot team.", cls="step")

VASC = ("<b>Vascular lesion:</b> Kaposi sarcoma, haemangioma, glomus tumour (fingernail mass), "
        "vascular malformation, pyogenic granuloma, pulsatile or compressible bluish lump",
        "<b>Vascular surgery</b>")
SKIN = (f"<b>Skin lesion:</b> any red flag ({ref('A.3')}), or diagnosis unclear",
        f"<b>Surgical dermatology</b>, Dermatology Department (OPD 10, Mon) ({ref('C')})")
LUMP = (f"<b>Lump:</b> any red flag ({ref('A.4')}); diagnosis, depth or size unclear; lipoma 5 cm or larger (longest diameter), deep to fascia, or intramuscular; groin lump",
        f"<b>Soft tissue ultrasound, then revisit OPD 2</b> within 4 weeks ({ref('B')})")
S4T = "Is there a red flag, or is the diagnosis unclear?"

# Version B: one step 4 slide, boxes follow
S["step4"] = section("step4", stephead("4", "Step 4 of 6", S4T) + "\n" + rows([VASC, SKIN, LUMP], small=True) + "\n"
    + cont(f"{ref('A.3')}, {ref('A.4')}, {ref('B')} and {ref('C')} are on the next three slides.") + "\n" + yn("go to step 5"),
 "Step 4 separates three kinds of lesion. Vascular lesions go to vascular surgery. A skin lesion with a red flag from Box A.3, or one you cannot diagnose, goes to surgical dermatology. A lump with a red flag from Box A.4, or any doubt about it, gets an ultrasound and a revisit. The next slides show the boxes.", cls="step")

S["boxA34"] = section("boxA34", f'''<p class="eyebrow">Reference box · used in step 4</p>
<h2 class="t">{ref("A.3")} and {ref("A.4")} Red flags</h2>
<div class="boxes">
''' + box("A.3", "Red flags: skin lesion", A3_LIST) + "\n" + box("A.4", "Red flags: lump", A4_LIST) + "\n</div>",
 "Two separate red flag lists. A.3 is for skin lesions. ABCDE is the checklist for spotting a possible melanoma in a pigmented lesion: Asymmetry, irregular Border, Color variation, Diameter over 6 mm, Evolving. Any one of the five is a red flag. Non-healing ulcers and bleeding without trauma are red flags too. A.4 is for lumps: 5 cm or more in its longest diameter, deep or fixed, painful, growing, recurrent. A palpable regional node over 1 cm counts in both.", cls="boxslide")

S["boxB"] = section("boxB", f'''<p class="eyebrow">Reference box · used in step 4</p>
<h2 class="t">{ref("B")} Soft tissue ultrasound pathway</h2>
''' + box("B", "Soft tissue ultrasound pathway",
    kv("Use for:", B_USE) + "\n" + '<p class="kvp"><b>What to do:</b></p>\n' + B_DO + "\n" + kv("At the revisit:", B_REV), "wide"),
 "Any lump you are not sure about goes this way. Request the soft tissue ultrasound, book the revisit in OPD 2 within 4 weeks, and write the note before the patient leaves. At the revisit, the result decides: specialist OPD, or minor OT if the inclusion criteria are met.", cls="boxslide")

S["boxC"] = section("boxC", f'''<p class="eyebrow">Reference box · used in step 3 and step 4</p>
<h2 class="t">{ref("C")} Surgical dermatology referral</h2>
''' + box("C", "Surgical dermatology (Dermatology Department)",
    kv("Refer to:", C_REF) + "\n" + kv("Use for:", C_USE), "wide"),
 "Surgical dermatology is run by the Dermatology Department, not by surgery: OPD 10 on Mondays. Use it for skin lesions with a Box A.3 red flag, non-healing lesions, suspected skin cancer, or any skin lesion you cannot diagnose.", cls="boxslide")

# Version A: step 4 split, boxes on the slides
S["step4a"] = section("step4a", stephead("4", "Step 4 of 6 · Vascular lesions", S4T) + "\n" + rows([VASC]) + "\n"
    + cont("Step 4 continues: skin lesions, then lumps."),
 "Step 4 has three parts. First, vascular lesions: Kaposi sarcoma, haemangioma, glomus tumour under the nail, vascular malformations, pyogenic granuloma, and any pulsatile or compressible bluish lump. All go to vascular surgery.", cls="step")

S["step4b"] = section("step4b", stephead("4", "Step 4 of 6 · Skin lesions", S4T) + "\n" + rows([SKIN]) + '''
<div class="boxes">
''' + box("A.3", "Red flags: skin lesion", A3_LIST) + "\n"
    + box("C", "Surgical dermatology", kv("Refer to:", C_REF) + "\n" + kv("Use for:", C_USE)) + "\n</div>\n"
    + cont("Step 4 continues: lumps."),
 "Second, skin lesions. Check the Box A.3 red flags. For a pigmented lesion, ABCDE is the melanoma checklist: Asymmetry, irregular Border, Color variation, Diameter over 6 mm, Evolving; any one is a red flag. Any one of them, or a lesion you cannot diagnose, goes to surgical dermatology: Dermatology Department, OPD 10 on Mondays. Remind them this is a dermatology clinic, not ours.", cls="step tight")

S["step4c"] = section("step4c", stephead("4", "Step 4 of 6 · Lumps", S4T) + "\n" + rows([LUMP]) + '''
<div class="boxes">
''' + box("A.4", "Red flags: lump", A4_LIST, "narrow") + "\n"
    + box("B", "Soft tissue ultrasound pathway",
          '<p class="kvp"><b>What to do:</b></p>\n' + B_DO + "\n" + kv("At the revisit:", B_REV)) + "\n</div>\n"
    + yn("go to step 5"),
 "Third, lumps. Check the Box A.4 red flags. Any red flag, any doubt about the diagnosis, depth or size, any large or deep lipoma, and every groin lump: request a soft tissue ultrasound, book the revisit in OPD 2 within 4 weeks, and write the note before they leave.", cls="step tight")

S["step5"] = section("step5", stephead("5", "Step 5 of 6", "Is it outside what minor OT does?") + "\n" + rows([
    ("<b>Circumcision, less than 6 months old.</b> Minor OT does circumcision only under 6 months of age, never by direct booking", "<b>Circumcision clinic</b>, OPD 13 (Wed) first"),
    ("<b>Circumcision, 6 months old or more</b>", "<b>Pediatric surgery</b>, New Maternity Hospital"),
    ("Not a lipoma, epidermoid or sebaceous cyst, skin tag, or ingrown toenail (e.g. hernia, hemorrhoids); or recurrent", "<b>Consultant-led surgical unit</b>"),
    ("Gynecomastia: <b>request a breast ultrasound to be done at Jaber Hospital first</b>", "<b>Albabtain Hospital</b>, with a referral"),
    ("Cosmetic-only request, or keloid-prone skin", "<b>Plastic surgery triage OPD</b> (Wed)"),
], small=True) + "\n" + yn("go to step 6"),
 "Minor OT does a closed list: lipoma, epidermoid or sebaceous cyst, skin tag, ingrown toenail. Everything else stops here. Circumcision has one cut-off: 6 months of age. Minor OT only circumcises babies less than 6 months old, and they go to our circumcision clinic in OPD 13 on Wednesday first, never straight to minor OT. Anyone 6 months or older goes to pediatric surgery at the New Maternity Hospital. Gynecomastia needs a breast ultrasound at Jaber before the referral to Albabtain.", cls="step")

S["step6"] = section("step6", stephead("6", "Step 6 of 6", "Is the patient unfit for local anesthesia alone?") + "\n" + rows([
    ("Any one of the conditions below", "<b>Consultant-led surgical unit</b> (main OT)"),
]) + '''
<div class="fit">
<ul class="fitl">
<li>ASA III or higher</li>
<li>Uncontrolled diabetes (HbA1c above 8.5%, or glucose above 15 mmol/L on the day)</li>
<li>Immunosuppression (steroids, chemotherapy, transplant)</li>
<li>Any anticoagulant, or any antiplatelet other than aspirin alone</li>
<li>Any doubt about fitness</li>
</ul>
<ul class="fitl">
<li>Bleeding disorder</li>
<li>Local anesthetic allergy</li>
<li>Needs GA or sedation (anxious, cannot cooperate, more than 2 lesions)</li>
<li>Pacemaker or ICD when diathermy is planned</li>
</ul>
</div>
''' + yn("refer to the minor OT"),
 "The last check is the patient, not the lesion. Minor OT is local anesthesia only. Any one of these conditions means main OT under the consultant-led unit. Anticoagulants are the common one: only aspirin alone is acceptable. If you doubt fitness, that is a YES.", cls="step")

INC = '''<div class="inc">
<p class="kvi"><b>Patient</b> 12 or older; ASA I-II; cooperative; no antithrombotic other than aspirin alone.</p>
<p class="kvi"><b>Lesion</b> Lipoma, epidermoid or sebaceous cyst, skin tag, or ingrown toenail; not infected; no red flags ({a3}, {a4}).</p>
<p class="kvi"><b>Site</b> Scalp, trunk, back, limbs, or feet.</p>
<p class="kvi"><b>Size and depth</b> Under 5 cm longest diameter ({a1}), superficial ({a2}).</p>
<p class="kvi"><b>Bloods</b> CBC and coagulation profile done at least 1 week before the minor OT appointment.</p>
</div>'''.format(a3=ref("A.3"), a4=ref("A.4"), a1=ref("A.1"), a2=ref("A.2"))

ACC_HEAD = '''<div class="acchead"><p class="acck">ALL SIX NO</p><h2 class="t">Refer to the minor OT</h2></div>'''

S["acceptA"] = section("accept", ACC_HEAD + "\n" + INC + '''
<div class="boxes">
''' + box("A.1", "Size", f'<p class="kvp">{A1}</p>') + "\n" + box("A.2", "Superficial", f'<p class="kvp">{A2}</p>') + "\n</div>\n"
    + f'<p class="pointer">Before booking: write the note in the system ({ref("D")}). No note, no booking.</p>',
 "Six NOs: this is the minor OT patient. Every minor OT patient needs a CBC and a coagulation profile done at least a week before the appointment. Check the inclusion list once more, measure the lesion with a tape and record it in centimetres, and confirm it is superficial. Then write the note before booking. No note, no booking.", cls="accept")

S["acceptB"] = section("accept", ACC_HEAD + "\n" + INC + f'''
<p class="pointer">{ref("A.1")} and {ref("A.2")} define size and superficial: next slide.</p>
<p class="pointer">Before booking: write the note in the system ({ref("D")}). No note, no booking.</p>''',
 "Six NOs: this is the minor OT patient. Every minor OT patient needs a CBC and a coagulation profile done at least a week before the appointment. Check the inclusion list once more. Size and superficial are defined in Box A.1 and A.2 on the next slide. Then write the note before booking. No note, no booking.", cls="accept")

S["boxA12"] = section("boxA12", f'''<p class="eyebrow">Reference box · used for referral to the minor OT</p>
<h2 class="t">{ref("A.1")} and {ref("A.2")} Size and superficial</h2>
<div class="boxes">
''' + box("A.1", "Size", f'<p class="kvp">{A1}</p>') + "\n" + box("A.2", "Superficial", f'<p class="kvp">{A2}</p>') + "\n</div>",
 "Measure, do not estimate: the longest diameter with a tape, in centimetres, in the note. Superficial means subcutaneous and mobile. Fixed, tethered or unclear depth is not superficial, which sends the lump back to step 4.", cls="boxslide")

def case(n, text):
    return f'<div class="case"><p class="clab">Case {n}</p><p class="cbody">{text}</p></div>'

def ans(n, text, path, dest):
    return (f'<div class="case"><p class="clab">Case {n}</p><p class="cbody small">{text}</p>'
            f'<p class="path">{path}</p><p class="dest">{dest}</p></div>')

C1 = "34-year-old man. Soft, mobile 3 cm lump on the back for 2 years, unchanged. Fit and well, no regular medicines."
C2 = "50-year-old woman. Red, hot, fluctuant swelling on the forearm for 3 days."
C3 = "4-month-old boy referred for circumcision."
C4 = "62-year-old man. 9 mm pigmented lesion on the shoulder with an irregular border; it has darkened recently."
C5 = "45-year-old woman. Soft 6 cm lump on the thigh."
C6 = "40-year-old man. 2 cm sebaceous cyst on the back. Takes apixaban for atrial fibrillation."

S["cases1"] = section("cases1", '''<p class="eyebrow">Practice</p>
<h2 class="t">Where does each patient go?</h2>
<div class="cases">''' + case(1, C1) + case(2, C2) + case(3, C3) + "</div>",
 "Give the room a minute per case. Ask them to say the step number where the answer changes, not just the destination.", cls="alt")

S["answers1"] = section("answers1", '''<p class="eyebrow">Practice · answers</p>
<h2 class="t">Where does each patient go?</h2>
<div class="cases">'''
    + ans(1, C1, "Steps 1 to 6: all NO", "Refer to the minor OT. Write the note; CBC and coagulation profile at least 1 week before.")
    + ans(2, C2, "Step 1: YES (abscess)", "Casualty, per the abscess I&amp;D protocol")
    + ans(3, C3, "Step 2: circumcision exception. Step 5: less than 6 months old", "Circumcision clinic, OPD 13 (Wed) first")
    + "</div>",
 "Case 1 is the textbook minor OT patient: six NOs. Case 2 stops at step 1. Case 3 tests the exception: under 12, but circumcision is handled in step 5, and at 4 months he is under the 6-month cut-off, so he goes to our circumcision clinic first.", cls="alt")

S["cases2"] = section("cases2", '''<p class="eyebrow">Practice</p>
<h2 class="t">Where does each patient go?</h2>
<div class="cases">''' + case(4, C4) + case(5, C5) + case(6, C6) + "</div>",
 "Three more. Two of these look like minor OT patients at first glance.", cls="alt")

S["answers2"] = section("answers2", f'''<p class="eyebrow">Practice · answers</p>
<h2 class="t">Where does each patient go?</h2>
<div class="cases">'''
    + ans(4, C4, f"Step 4: YES (skin red flag, {ref('A.3')})", "Surgical dermatology, Dermatology Department (OPD 10, Mon)")
    + ans(5, C5, f"Step 4: YES (lump 5 cm or larger in its longest diameter, {ref('A.4')})", "Soft tissue ultrasound, revisit OPD 2 within 4 weeks; write the note")
    + ans(6, C6, "Steps 1 to 5: NO. Step 6: YES (anticoagulant)", "Consultant-led surgical unit (main OT)")
    + "</div>",
 "Case 4: pigmented, irregular, changing, over 6 mm: a skin red flag, so surgical dermatology. Case 5: a lipoma-like lump, but 6 cm is a lump red flag, so ultrasound and revisit, with a note. Case 6 passes every lesion question and fails on the patient: apixaban means main OT.", cls="alt")

S["summary"] = section("summary", '''<p class="eyebrow">Summary</p>
<h2 class="t">Referrals to the minor OT in three rules</h2>
<div class="cards3">
<div class="card"><p class="clab">Ask in order</p><p class="cbody">Six questions, starting at step 1. <b>Go on only on NO.</b> Unsure counts as YES.</p></div>
<div class="card"><p class="clab">Any YES</p><p class="cbody"><b>Stop and refer</b> to the service shown. Do not go on to the next step.</p></div>
<div class="card"><p class="clab">Every patient</p><p class="cbody"><b>Write the note in the system</b>, especially for revisits. No note, no booking.</p></div>
</div>''',
 "Close with the three rules. Questions in order, stop at the first YES, and a note for every patient. The printed protocol is the reference in clinic.", cls="alt")

ORDER_A = ["cover", "scope", "noteA", "howto", "step1", "step2", "step3a", "step3b", "step3c",
           "step4a", "step4b", "step4c", "step5", "step6", "acceptA",
           "cases1", "answers1", "cases2", "answers2", "summary"]
ORDER_B = ["cover", "scope", "noteB", "boxD", "howto", "step1", "step2", "step3a", "step3b", "step3c",
           "step4", "boxA34", "boxB", "boxC", "step5", "step6", "acceptB", "boxA12",
           "cases1", "answers1", "cases2", "answers2", "summary"]

def slide_id(key):
    return {"noteA": "note", "noteB": "note", "acceptA": "accept", "acceptB": "accept"}.get(key, key)

FACES = {
    "instrument-serif": {"family": "Instrument Serif",
        "href": "https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&display=swap"},
    "ibm-plex-sans": {"family": "IBM Plex Sans",
        "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600;700&display=swap"},
    "ibm-plex-mono": {"family": "IBM Plex Mono",
        "href": "https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&display=swap"},
}

def build(name, order, title, sections):
    proj = os.path.join(ROOT, name, "project")
    os.makedirs(os.path.join(proj, "slides"), exist_ok=True)
    ids = [slide_id(k) for k in order]
    deck = {"v": 5, "createdOnFiles": {"v": 1, "at": NOW}, "lists": "css",
            "format": {"v": 1, "shared": ["project/deck.css"]}, "title": title,
            "order": ids, "cover": "cover",
            "sections": {k: {"description": d, "start": s} for k, (d, s) in sections.items()},
            "faces": FACES, "designSystems": []}
    with open(os.path.join(proj, "deck.json"), "w") as f:
        json.dump(deck, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ROOT, "deck.css")) as src, open(os.path.join(proj, "deck.css"), "w") as dst:
        dst.write(src.read())
    for k in order:
        with open(os.path.join(proj, "slides", slide_id(k) + ".html"), "w") as f:
            f.write(S[k])
    return ids

TITLE_A = "Minor OT Triage Protocol Lecture - Version A (boxes on the step slides)"
TITLE_B = "Minor OT Triage Protocol Lecture - Version B (box slides after each step)"
SEC_A = {"s1": ("What the protocol is for: referrals to the minor OT", "cover"),
         "s2": ("The two rules: write the note, and answer six questions in order", "note"),
         "s3": ("The six steps, with each box shown where it is used", "step1"),
         "s4": ("All six NO: referral to the minor OT", "accept"),
         "s5": ("Practice cases and summary", "cases1")}
SEC_B = {"s1": ("What the protocol is for: referrals to the minor OT", "cover"),
         "s2": ("The two rules: write the note, and answer six questions in order", "note"),
         "s3": ("The six steps, each followed by the boxes it uses", "step1"),
         "s4": ("All six NO: referral to the minor OT", "accept"),
         "s5": ("Practice cases and summary", "cases1")}

if __name__ == "__main__":
    a = build("A", ORDER_A, TITLE_A, SEC_A)
    b = build("B", ORDER_B, TITLE_B, SEC_B)
    print("A:", len(a), a)
    print("B:", len(b), b)

# ------------------------------------------------------------------ download slide (Version A)
import segno as _segno

REPO_URL = "https://github.com/EndearingSOAB/Jaber-Surgical-Minor-OT-Triage"
URL_PROTOCOL = REPO_URL + "/releases/latest/download/Minor-OT-Triage-Clinic-Referral-Protocol.pdf"
URL_LECTURE = REPO_URL + "/releases/latest/download/Minor-OT-Triage-Lecture.pdf"

def qr_svg(url, label, mod=9):
    qr = _segno.make(url, error="m", micro=False, version=max(_segno.make(URL_PROTOCOL, error="m", micro=False).version, _segno.make(URL_LECTURE, error="m", micro=False).version))
    rows = list(qr.matrix)
    n = len(rows)
    q = 4  # quiet zone in modules
    size = (n + 2 * q) * mod
    path = []
    for y, row in enumerate(rows):
        x = 0
        while x < n:
            if row[x]:
                start = x
                while x < n and row[x]:
                    x += 1
                path.append(f"M{(start+q)*mod} {(y+q)*mod}h{(x-start)*mod}v{mod}h-{(x-start)*mod}z")
            else:
                x += 1
    return (f'<svg aria-label="{label}" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            f'<rect width="{size}" height="{size}" fill="#FBFAF6"/>'
            f'<path d="{"".join(path)}" fill="#141413"/></svg>')

S["download"] = section("download", f'''<p class="eyebrow">Download</p>
<h2 class="t">Take the protocol and the lecture with you</h2>
<div class="dl">
<div class="dlcard">{qr_svg(URL_PROTOCOL, "QR code: download the protocol PDF")}
<div class="dltext"><p class="clab">Scan to download</p><p class="dlname">The protocol</p><p class="cbody small">Minor OT Triage Clinic Referral Protocol (PDF, 2 pages)</p></div></div>
<div class="dlcard">{qr_svg(URL_LECTURE, "QR code: download the lecture slides PDF")}
<div class="dltext"><p class="clab">Scan to download</p><p class="dlname">These slides</p><p class="cbody small">Minor OT Triage lecture (PDF)</p></div></div>
</div>''',
 "Two QR codes: the left one downloads the protocol, the right one downloads these slides. Both always fetch the latest version, so the codes keep working after updates.", cls="alt")

ORDER_A.append("download")

if __name__ == "__main__":
    build("A", ORDER_A, TITLE_A, SEC_A)
    print("download slide added")
