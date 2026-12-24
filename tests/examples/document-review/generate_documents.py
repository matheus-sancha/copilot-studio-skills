"""Writes the four synthetic engineering documents for the document-review example.

    python3 generate_documents.py

Needs reportlab (pip install reportlab); the committed PDFs were made with reportlab 5.0.1,
and another version may give different bytes. Writes one PDF per document next to this
script. Everything is made up: the project, the parties, the material grades and
the document numbers. The deliberate mismatches are the `spec`, `qs` and `bom`
overrides and the extra entries marked MISMATCH below; README.md lists them as the
answer key, so change both together.
"""

import hashlib
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

HERE = Path(__file__).parent
PROJECT = "Demo Project Alpha"
OPERATOR = "Example Operator"
SUPPLIER = "Example Fabricator"
REQ_DOC, REQ_REV = "DPA-REQ-001", "C"
SPEC_DOC = "DPA-SPEC-002"
BOM_DOC = "DPA-BOM-003"
QS_DOC = "DPA-QS-004"

# One entry per requirement: (component, attribute, value, verification method),
# plus optional overrides: spec=, qs= (value written in that document instead),
# bom_material= (material the BOM writes for this component's parts).
SUBSYSTEMS = [
    ("GEN", "General", [
        ("equipment", "design life", "25 years", "Analysis", {"spec": "20 years"}),  # MISMATCH M11
        ("equipment", "maximum water depth", "1,500 m", "Analysis", {"spec": "1,500 ft"}),  # MISMATCH M12
        ("equipment", "design temperature range", "-18 °C to +121 °C", "Analysis", {}),
        ("equipment", "produced fluid service class", "sour service, class SC-3 of this document's annex A", "Review", {}),
        ("equipment", "seawater temperature range for design", "-2 °C to +30 °C", "Analysis", {}),
        ("equipment", "maximum installed mass", "42 t", "Inspection", {}),
        ("equipment", "maximum envelope", "4.2 m × 4.2 m × 4.6 m", "Inspection", {}),
        ("equipment", "intervention method", "diverless, by remotely operated vehicle", "Review", {}),
        ("equipment", "minimum number of maintenance-free years", "5 years", "Analysis", {}),
        ("equipment", "design code basis", "the operator's design basis DB-07, revision 4", "Review", {}),
        ("equipment", "marking", "permanent tag plate with project tag, serial number and rating", "Inspection", {}),
        ("equipment", "document language", "English", "Review", {}),
        ("equipment", "noise level during valve operation", "no requirement subsea; 85 dB(A) maximum at 1 m during factory tests", "Test", {}),
        ("equipment", "safety integrity of the shutdown function", "the level set in the operator's safety requirement SR-2", "Analysis", {}),
    ]),
    ("TB", "Tree body", [
        ("tree body", "rated working pressure", "10,000 psi", "Test", {"spec": "690 bar (10,000 psi)"}),  # decoy D1
        ("tree body", "design temperature rating", "-18 °C to +121 °C", "Analysis", {"spec": "-18 °C to +93 °C"}),  # MISMATCH M3
        ("tree body", "material", "low-alloy steel LA-4, quenched and tempered", "Inspection", {}),
        ("tree body", "main bore nominal size", "130 mm", "Inspection", {}),
        ("tree body", "annulus bore nominal size", "52 mm", "Inspection", {}),
        ("body bolting", "material", "low-alloy steel LA-7 with zinc-nickel coating", "Inspection", {"bom_material": "carbon steel CS-2"}),  # MISMATCH M13
        ("tree body", "corrosion-resistant overlay in wetted areas", "nickel alloy NA-25 weld overlay, 3 mm minimum finished", "Inspection", {}),
        ("pressure-containing welds", "volumetric examination extent", "100 %", "Inspection", {"qs": "10 % random"}),  # MISMATCH M14
        ("tree body", "hydrostatic shell test hold period", "60 minutes minimum", "Test", {"qs": "15 minutes"}),  # MISMATCH M6
        ("tree body", "hydrostatic shell test pressure", "1.5 × rated working pressure", "Test", {"qs": "15,000 psi"}),  # decoy D3
        ("tree body", "hardness in wetted areas", "within the sour-service limit of annex A", "Test", {}),
        ("tree body", "impact energy at -18 °C", "27 J average minimum", "Test", {}),
        ("tree cap interface", "profile", "the project standard hub profile HP-2", "Inspection", {}),
        ("tree body", "lifting points", "four, each rated for the full installed mass", "Test", {}),
        ("tree body", "external pressure collapse margin", "1.5 at the maximum water depth", "Analysis", {}),
        ("tree body", "flowline connection", "a horizontal clamp connector, 150 mm", "Inspection", {}),
        ("tree body", "guide funnel", "one, 600 mm entry diameter", "Inspection", {}),
    ]),
    ("MV", "Master and wing valves", [
        ("actuated gate valves", "quantity", "five (PMV, PWV, AMV, AWV and XOV)", "Inspection", {}),
        ("gate valves", "type", "slab gate, bidirectional", "Review", {}),
        ("gate valves", "seat leakage at rated pressure", "zero visible leakage over 15 minutes", "Test", {}),
        ("gate valves", "low-pressure seat test", "300 psi", "Test", {}),
        ("valve actuators", "fail-safe position", "fail-safe closed", "Test", {}),
        ("valve actuators", "maximum closing time", "30 seconds", "Test", {}),
        ("valve actuators", "operating hydraulic pressure", "3,000 psi", "Test", {}),
        ("gate valves", "ROV override", "a rotary override for an ROV torque tool on each actuated valve", "Inspection", {}),
        ("gate valves", "position indication", "mechanical indicator visible to an ROV camera", "Inspection", {}),
        ("gate valves", "number of endurance cycles in qualification", "600 cycles", "Test", {}),
        ("valve stem seals", "material", "elastomer EL-9 with PEEK back-up rings", "Inspection", {}),
        ("manual valves", "quantity", "two (MV-1 and MV-2)", "Inspection", {}),
        ("gate valves", "torque to operate the override", "1,350 N·m maximum", "Test", {}),
        ("gate valves", "body-to-bonnet seal", "metal-to-metal", "Inspection", {}),
        ("valve actuators", "spring life", "10,000 cycles", "Analysis", {}),
    ]),
    ("CH", "Production choke", [
        ("production choke", "type", "retrievable, stepping-actuator choke", "Review", {}),
        ("production choke", "trim type", "cage and sleeve, tungsten carbide", "Inspection", {}),
        ("production choke", "maximum flow coefficient", "Cv 120", "Test", {}),
        ("production choke", "number of steps from closed to open", "200 steps", "Test", {}),
        ("production choke", "stroke time, closed to open", "6 minutes maximum", "Test", {}),
        ("production choke", "position feedback", "absolute encoder, 0.5 % resolution", "Test", {}),
        ("production choke", "retrieval tool", "the project choke running tool CRT-1", "Review", {}),
        ("production choke", "body material", "super duplex SD-25", "Inspection", {}),
        ("production choke", "erosion allowance", "3 mm on the cage", "Analysis", {}),
        ("production choke", "seal test pressure", "10,000 psi", "Test", {}),
        ("production choke", "insert lock", "a bayonet lock with an anti-rotation key", "Inspection", {}),
        ("production choke", "override", "a rotary override for an ROV torque tool on the actuator", "Inspection", {}),
    ]),
    ("TH", "Tubing hanger interface", [
        ("tubing hanger interface", "orientation method", "helix and key, ±0.5° final", "Test", {}),
        ("tubing hanger interface", "number of hydraulic penetrations", "six", "Inspection", {}),
        ("tubing hanger interface", "number of electrical penetrations", "one", "Inspection", {}),
        ("tubing hanger interface", "lock-down method", "hydraulic lock ring with mechanical secondary", "Test", {}),
        ("tubing hanger interface", "landing load capacity", "2,500 kN", "Analysis", {}),
        ("tubing hanger interface", "seal type", "metal-to-metal primary, elastomer secondary", "Review", {}),
        ("tubing hanger interface", "gallery test pressure", "10,000 psi", "Test", {}),
        ("tubing hanger interface", "stack-up tolerance", "±1.5 mm", "Inspection", {}),
        ("tubing hanger interface", "mating trial", "one full stack-up trial before shipment", "Test", {}),
        ("tubing hanger interface", "interface drawing", "agreed and frozen before manufacture", "Review", {}),
        ("tubing hanger interface", "coupler type", "poppet-type hydraulic couplers", "Inspection", {}),
        ("tubing hanger interface", "debris protection", "a debris cap on every coupler until mating", "Inspection", {}),
    ]),
    ("CI", "Chemical injection", [
        ("chemical injection system", "number of injection points", "two (IP-C1 and IP-C2)", "Inspection", {}),
        ("chemical injection lines", "nominal size", "1/2 in OD", "Inspection", {}),
        ("chemical injection lines", "material", "nickel alloy NA-25", "Inspection", {}),
        ("chemical injection lines", "design pressure", "10,000 psi", "Test", {"spec": "5,000 psi"}),  # MISMATCH M1
        ("chemical injection lines", "check valves", "one dual check valve per injection point", "Inspection", {}),
        ("chemical injection metering", "metering range", "0.5 L/h to 50 L/h", "Test", {}),
        ("chemical injection system", "fluid cleanliness", "class 6 of this document's annex B", "Test", {}),
        ("chemical injection system", "isolation", "one ROV-operable isolation valve per line", "Inspection", {}),
        ("chemical injection lines", "flushing", "flushed to the cleanliness class before shipment", "Test", {}),
        ("chemical injection hub", "location", "lower front face of the tree body", "Inspection", {}),
        ("chemical injection lines", "bend radius", "three times the tube OD minimum", "Inspection", {}),
        ("chemical injection lines", "support spacing", "600 mm maximum between clamps", "Inspection", {}),
    ]),
    ("IT", "Instrumentation and tubing", [
        ("pressure transmitters", "quantity", "two (PT-A1 and PT-B1)", "Inspection", {}),
        ("instrumentation tubing", "material", "nickel alloy NA-25", "Inspection", {"bom_material": "stainless steel SS-16"}),  # MISMATCH M2
        ("instrumentation tubing", "nominal size", "1/2 in OD × 0.083 in wall", "Inspection", {}),
        ("instrumentation tubing", "minimum bend radius", "three times the tube OD", "Inspection", {}),
        ("instrumentation tubing", "total length supplied", "20 m including 10 % spare", "Inspection", {}),  # decoy D2 in the BOM
        ("downstream choke instrumentation", "transmitter", "one combined pressure and temperature transmitter, tag PTT-2", "Inspection", {}),  # MISMATCH M9 (no BOM line)
        ("temperature transmitters", "quantity", "one (TT-A1)", "Inspection", {}),
        ("instrument needle valves", "quantity", "three (NV-A1, NV-A2 and NV-B1)", "Inspection", {}),
        ("instrument junction boxes", "quantity", "two (JB-1 and JB-2)", "Inspection", {}),
        ("instrumentation tubing", "support spacing", "600 mm maximum between clamps", "Inspection", {}),
        ("instrumentation tubing", "fitting type", "double-ferrule compression fittings", "Inspection", {}),
        ("transmitters", "accuracy", "±0.1 % of span", "Test", {}),
        ("transmitters", "communication", "the project subsea instrument protocol SIP-2", "Test", {}),
        ("transmitters", "pressure range", "0 to 15,000 psi", "Test", {}),
        ("transmitters", "temperature range", "-20 °C to +150 °C", "Test", {}),
        ("instrumentation tubing", "colour coding of groups", "a different band colour for each instrumentation group", "Inspection", {}),
    ]),
    ("HC", "Hydraulic control", [
        ("hydraulic control system", "supply pressure, low-pressure circuit", "3,000 psi", "Test", {}),
        ("hydraulic control system", "supply pressure, high-pressure circuit", "10,000 psi", "Test", {}),
        ("hydraulic control system", "fluid", "water-based control fluid WB-3", "Review", {}),
        ("hydraulic control system", "fluid cleanliness", "class 6 of this document's annex B", "Test", {}),
        ("hydraulic control system", "accumulator capacity", "enough to close every actuated valve twice", "Analysis", {}),
        ("hydraulic control system", "flying lead connection", "multi-quick connector plate MQC-8", "Inspection", {}),
        ("hydraulic control system", "line material", "super duplex SD-25", "Inspection", {}),
        ("hydraulic control system", "line size", "3/8 in OD", "Inspection", {}),
        ("hydraulic control system", "leak rate at supply pressure", "zero visible leakage over 30 minutes", "Test", {}),
        ("hydraulic control system", "filtration", "10 µm absolute at the control module inlet", "Inspection", {}),
        ("hydraulic control system", "venting", "vent to sea through a check valve", "Inspection", {}),
        ("hydraulic control system", "test pressure of lines", "1.5 × supply pressure", "Test", {}),
    ]),
    ("EL", "Electrical connectors", [
        ("electrical connectors", "type", "wet-mate, ROV-operable", "Review", {}),
        ("electrical connectors", "number of mate cycles", "100 minimum", "Test", {}),
        ("electrical connectors", "insulation resistance", "1 GΩ minimum at 1,000 V DC", "Test", {}),
        ("electrical connectors", "rated voltage", "1,000 V", "Test", {}),
        ("electrical connectors", "rated current", "10 A per pin", "Test", {}),
        ("electrical connectors", "number of pins", "four", "Inspection", {}),
        ("electrical jumpers", "length", "6 m", "Inspection", {}),
        ("electrical connectors", "body material", "titanium grade TI-5", "Inspection", {}),
        ("electrical connectors", "pressure compensation", "oil-filled, pressure-balanced", "Review", {}),
        ("electrical connectors", "parking position", "a parking receptacle for each jumper end", "Inspection", {}),
        ("electrical jumpers", "minimum bend radius", "150 mm", "Inspection", {}),
    ]),
    ("CP", "Coating and cathodic protection", [
        ("external coating", "system", "three-coat epoxy system CS-E3", "Review", {}),
        ("external coating", "surface preparation", "abrasive blast to cleanliness grade 3 of annex C", "Inspection", {}),
        ("external coating", "dry film thickness", "350 µm minimum", "Inspection", {"qs": "250 µm minimum"}),  # MISMATCH M7
        ("external coating", "topcoat colour", "yellow, colour code Y-1", "Inspection", {}),
        ("external coating", "adhesion", "5 MPa minimum pull-off", "Test", {}),
        ("cathodic protection", "anode material", "aluminium-zinc-indium alloy AZ-1", "Inspection", {}),
        ("cathodic protection", "design current density", "130 mA/m² initial", "Analysis", {}),
        ("cathodic protection", "electrical continuity", "0.1 Ω maximum to any anode", "Test", {}),
        ("cathodic protection", "anode mass", "360 kg total, eight anodes", "Inspection", {}),
        ("external coating", "holiday detection", "no holidays at 5 V per µm", "Test", {}),
        ("external coating", "areas left uncoated", "sealing faces, threads and anode contact pads", "Inspection", {}),
        ("cathodic protection", "design life", "25 years", "Analysis", {}),
    ]),
    ("LH", "Lifting and handling", [
        ("lifting set", "type", "four-leg wire rope sling set with master link", "Inspection", {}),
        ("lifting set", "proof load", "2 × safe working load", "Test", {}),
        ("lifting set", "safe working load", "50 t", "Test", {}),
        ("running tool", "type", "hydraulic, ROV-released", "Review", {}),
        ("handling frame", "type", "test and transport stand, one off", "Inspection", {}),
        ("lifting points", "non-destructive examination after proof load", "100 % magnetic particle", "Inspection", {}),
        ("lifting set", "certification", "a certificate for each leg and the master link", "Review", {}),
        ("handling", "centre-of-gravity marking", "marked on two faces", "Inspection", {}),
        ("handling frame", "load test", "1.25 × the mass it carries", "Test", {}),
        ("running tool", "release test", "three successful releases at the works", "Test", {}),
    ]),
    ("PK", "Packaging and preservation", [
        ("preservation", "internal", "filled with preservation fluid PF-2", "Inspection", {}),
        ("preservation", "external", "covered and kept dry", "Inspection", {}),
        ("preservation", "bore protectors", "fitted to every open bore", "Inspection", {}),
        ("packaging", "shipping", "on the handling frame, sea-fastened", "Inspection", {}),
        ("preservation", "inspection interval in storage", "every 3 months", "Review", {}),
        ("packaging", "marking", "project tag, gross mass and centre of gravity", "Inspection", {}),
        ("preservation", "maximum storage period before re-test", "24 months", "Review", {}),
        ("packaging", "shock indicator", "one on each transport frame", "Inspection", {}),
    ]),
    ("DOC", "Documentation", [
        ("manufacturing record book", "content", "every certificate, report and record listed in the quality specification", "Review", {}),
        ("as-built drawings", "delivery", "within 4 weeks of shipment", "Review", {}),
        ("operation manual", "content", "installation, operation, maintenance and recovery", "Review", {}),
        ("spare parts list", "content", "two years of operating spares", "Review", {}),
        ("document numbering", "scheme", "the project scheme in annex D", "Review", {}),
        ("documents", "format", "searchable PDF and native files", "Review", {}),
        ("final data book", "delivery", "within 8 weeks of shipment", "Review", {}),
        ("progress reports", "frequency", "monthly", "Review", {}),
        ("design reports", "approval", "approved by the operator before manufacture starts", "Review", {}),
    ]),
]

REQ_NOTES = [
    "The value applies to the equipment as delivered and after any repair.",
    "Where this requirement conflicts with the design basis, this requirement governs; raise a query before acting on the conflict.",
    "The supplier may propose an alternative that meets the intent; the operator decides in writing.",
    "No relaxation is foreseen. A deviation needs a formal deviation request.",
    "The same value applies to spare parts supplied under this order.",
    "This requirement is carried over unchanged from revision B.",
]
ANNEXES = [
    ("Annex A: Service classes", [["Class", "Meaning"], ["SC-1", "Non-corrosive service"], ["SC-2", "Mildly corrosive service"], ["SC-3", "Sour service: hydrogen sulphide present; wetted materials limited in hardness to the values the supplier qualifies"], ["SC-4", "Severe sour service: special qualification needed"]]),
    ("Annex B: Fluid cleanliness classes", [["Class", "Largest particle count allowed per 100 mL above 15 µm"], ["4", "1,000"], ["5", "2,000"], ["6", "4,000"], ["7", "8,000"], ["8", "16,000"]]),
    ("Annex C: Surface cleanliness grades", [["Grade", "Meaning"], ["1", "Light blast: loose mill scale and rust removed"], ["2", "Thorough blast: almost all mill scale, rust and coating removed"], ["3", "Very thorough blast: surface free of visible mill scale, rust and coating; uniform metallic colour"]]),
    ("Annex D: Document numbering", [["Field", "Meaning"], ["DPA", "Project code"], ["REQ, SPEC, BOM, QS", "Document type"], ["001 onwards", "Sequence number"], ["Rev letter", "Revision, A for first issue"]]),
]

INTERFACES = [
    "None outside this package.",
    "The installation contractor's running and handling equipment.",
    "The subsea control module supplied by others.",
    "The flowline connection supplied by others.",
    "The downhole completion supplied by others.",
    "The operator's chemical supply system.",
]
DESIGN_NOTES = [
    "The supplier's earlier designs of this type met this clause; the design report may refer to their qualification where the configuration is unchanged.",
    "Allow for the worst combination of internal pressure, external pressure at the water depth, and the bending loads during installation.",
    "Check this item again after any change to the tree body layout, because routing and access depend on it.",
    "Keep ROV access to this item clear: the access envelope is shown on the general arrangement drawing.",
    "Material selection follows the service class; where two grades meet, check galvanic compatibility.",
    "The factory acceptance test covers this item; no separate test is needed unless the plan says so.",
    "Tolerance stack-up for this item is part of the interface report.",
    "Where this clause gives a minimum, design to the minimum plus the manufacturing tolerance.",
]

RATIONALE = [
    "Sets the basis that every downstream design calculation uses.",
    "The field layout and the installation vessel depend on it.",
    "Needed so that the equipment can be maintained without divers.",
    "Avoids a mismatch with the equipment already installed in the field.",
    "Keeps the operator's spare parts common across the field.",
    "Required by the operator's integrity management plan.",
    "Lessons learned from earlier equipment of this type.",
    "Needed to demonstrate integrity before the equipment leaves the works.",
]
ACCEPT = {
    "Analysis": "The design report shows the value is met with the margins of the design basis.",
    "Test": "The test report records the value as met, witnessed as the quality specification says.",
    "Inspection": "The inspection record shows the delivered item meets the value.",
    "Review": "The operator accepts the document that shows how the value is met.",
}
SPEC_SUBCLAUSES = [
    "Design. The supplier shall show in the design report how the value above is met, with every load case of the design basis.",
    "Manufacture. The manufacturing procedure shall name the step at which the value is achieved and how it is checked.",
    "Interfaces. Where this item meets another package, the interface drawing shall show the value at the interface.",
    "Records. The record of the verification shall go into the manufacturing record book.",
    "Changes. Any change to this value needs the operator's written agreement before work goes on.",
    "Sub-suppliers. Where a sub-supplier provides the item, the purchase order shall pass this clause down unchanged.",
]
QS_SECTIONS = [
    ("Quality management", "The supplier shall operate a quality management system that covers design, procurement, manufacture, test and delivery of the equipment. The system shall be described in a quality plan for this order, submitted within 4 weeks of the order date. The quality plan shall name the person responsible for quality on this order, the organisation of the inspection department, and the procedures that apply."),
    ("Inspection points", "Each activity in the inspection and test plans below carries one inspection point. H is a hold point: work stops until the operator has witnessed the activity or waived it in writing. W is a witness point: the operator is invited with 5 working days' notice and work may go on if the operator does not attend. R is a review point: the operator reviews the record afterwards."),
    ("Personnel", "Personnel who carry out non-destructive examination shall hold a level 2 qualification under the supplier's written practice; personnel who interpret results or write procedures shall hold level 3. Welders and welding operators shall be qualified to the welding procedure they use. Records of qualification shall be available to the operator on request."),
    ("Calibration", "Every gauge, recorder and instrument used for acceptance shall be calibrated at intervals that do not exceed 6 months, against references traceable to a national standard laboratory. Pressure gauges shall have a range such that the test pressure falls between 25 % and 75 % of full scale. Calibration certificates shall go into the manufacturing record book."),
    ("Nonconformance", "A nonconformance shall be recorded on the supplier's nonconformance report within 2 working days of being found. A disposition of use-as-is or repair needs the operator's written agreement. The nonconformance log shall be part of the monthly progress report."),
    ("Material traceability", "Every pressure-containing and pressure-controlling part shall be traceable to its material certificate by a heat number and a serial number marked on the part. Material certificates shall show the results of the producer's own tests on the heat supplied. Traceability shall be kept through every machining, welding and heat treatment step."),
    ("Cleanliness", "Fluid systems shall be flushed and sampled before shipment. A sample shall be taken at the far end of each line after flushing, and the cleanliness class recorded. The flushing procedure shall be submitted for review before use."),
    ("Records", "The manufacturing record book shall hold every record named in the inspection and test plans below, in the order of the plans, with an index. It shall be submitted in draft at the factory acceptance test and in final within 4 weeks of shipment."),
]

TEST_STEPS = [
    "Check that the test procedure is approved and the latest revision is at the test station.",
    "Check that every gauge and recorder has a valid calibration certificate.",
    "Set up the item as the procedure shows, with the test medium and temperature recorded.",
    "Notify the operator for the inspection point given in the plan.",
    "Apply the test condition in steps, holding each step until readings are stable.",
    "Hold at the test condition for the period stated, recording readings at the start, middle and end.",
    "Release the test condition in a controlled way and inspect the item.",
    "Record the result, sign the record, and file it in the manufacturing record book.",
]

INSPECTION_STEPS = [
    "Check that the drawing and the inspection procedure are the latest revision.",
    "Identify the item by its serial number and check it against the material certificate.",
    "Inspect the item against the acceptance criterion, using calibrated tools.",
    "Mark any finding on the item and raise a nonconformance report where the criterion is not met.",
    "Record the result, sign the record, and file it in the manufacturing record book.",
]

styles = getSampleStyleSheet()
BODY = ParagraphStyle("body", parent=styles["BodyText"], fontSize=9.5, leading=12.5, spaceAfter=4)
SMALL = ParagraphStyle("small", parent=BODY, fontSize=8, leading=10, spaceAfter=0)
H1, H2, H3 = styles["Heading1"], styles["Heading2"], ParagraphStyle("h3", parent=styles["Heading3"], fontSize=10.5, spaceBefore=6, spaceAfter=2)


def pick(options, *key):
    """A stable choice from options, so the documents come out the same every run."""
    h = int(hashlib.sha1("|".join(map(str, key)).encode()).hexdigest(), 16)
    return options[h % len(options)]


def cap(text):
    return text[0].upper() + text[1:]


def grid(rows, widths, head=True):
    t = Table([[Paragraph(str(c), SMALL) for c in r] for r in rows], colWidths=[w * mm for w in widths], repeatRows=1 if head else 0)
    style = [("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")]
    if head:
        style.append(("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey))
    t.setStyle(TableStyle(style))
    return t


def front(title, doc_no, rev, purpose, refs):
    story = [
        Paragraph(f"{PROJECT}", H1),
        Paragraph(title, H1),
        Spacer(1, 6 * mm),
        grid([["Document", doc_no], ["Revision", rev], ["Operator", OPERATOR], ["Supplier", SUPPLIER],
              ["Status", "Issued for review (synthetic test material)"]], [40, 120], head=False),
        Spacer(1, 6 * mm),
        Paragraph("This document is synthetic test material. The project, the parties, the material grades, the referenced documents and every value in it are made up.", BODY),
        Paragraph("Revision history", H2),
        grid([["Rev", "Description"], ["A", "First issue for review"]] + ([["B", "Comments from the operator incorporated"], ["C", "Design temperature and coating clauses updated"]] if rev == "C" else []), [20, 140]),
        Paragraph("Purpose", H2),
        Paragraph(purpose, BODY),
        Paragraph("Referenced documents", H2),
        grid([["Document", "Title"]] + refs, [45, 115]),
        Paragraph("Abbreviations", H2),
        grid([["Term", "Meaning"], ["AMV", "Annulus master valve"], ["AWV", "Annulus wing valve"], ["PMV", "Production master valve"], ["PWV", "Production wing valve"],
              ["XOV", "Crossover valve"], ["ROV", "Remotely operated vehicle"], ["OD", "Outside diameter"], ["ITP", "Inspection and test plan"], ["DFT", "Dry film thickness"]], [30, 130]),
        PageBreak(),
    ]
    return story


def requirements():
    story = front("Project requirements", REQ_DOC, REQ_REV,
                  "This document states what the operator requires of the subsea production tree package. Each requirement has an identifier, a statement, its rationale, how it is verified and what counts as acceptance. The technical specification shows how each requirement is met.",
                  [[SPEC_DOC, "Technical specification"], [BOM_DOC, "Part bill of materials"], [QS_DOC, "Quality specification"], ["DB-07", "Operator design basis (fictional)"]])
    for code, name, items in SUBSYSTEMS:
        story.append(Paragraph(f"{code}: {name}", H1))
        story.append(Paragraph(f"The requirements in this section apply to the {name.lower()} of the tree package. They are numbered REQ-{code}-001 onwards and are not renumbered when a requirement is deleted.", BODY))
        for n, (comp, attr, value, method, _) in enumerate(items, 1):
            rid = f"REQ-{code}-{n:03d}"
            story.append(Paragraph(f"{rid} {cap(comp)}: {attr}", H3))
            story.append(Paragraph(f"<b>Statement.</b> The {attr} of the {comp} shall be {value}.", BODY))
            story.append(Paragraph(f"<b>Rationale.</b> {pick(RATIONALE, rid)}", BODY))
            story.append(Paragraph(f"<b>Verification.</b> {method}. <b>Acceptance.</b> {ACCEPT[method]}", BODY))
            story.append(Paragraph(f"<b>Source.</b> Operator functional brief, section {pick([2, 3, 4, 5], rid)}.{n}.", BODY))
            story.append(Paragraph(f"<b>Notes.</b> {pick(REQ_NOTES, rid)}", BODY))
            story.append(Paragraph(f"<b>Interfaces.</b> {pick(INTERFACES, rid)}", BODY))
        story.append(PageBreak())
    story.append(Paragraph("Verification matrix", H1))
    story.append(grid([["Requirement", "Item", "Parameter", "Value", "Method"]] + [[f"REQ-{code}-{n:03d}", cap(comp), cap(attr), value, method] for code, _, items in SUBSYSTEMS for n, (comp, attr, value, method, _) in enumerate(items, 1)], [24, 38, 40, 48, 20]))
    story.append(PageBreak())
    for title, rows in ANNEXES:
        story.append(Paragraph(title, H1))
        story.append(grid(rows, [30, 140]))
        story.append(PageBreak())
    return story


def specification():
    story = front("Technical specification", SPEC_DOC, "A",
                  f"This document specifies how the supplier meets each requirement of {REQ_DOC} Rev B. Each clause names the requirement it implements.",  # MISMATCH M10: requirements are Rev C
                  [[f"{REQ_DOC} Rev B", "Project requirements"], [BOM_DOC, "Part bill of materials"], [QS_DOC, "Quality specification"]])
    for code, name, items in SUBSYSTEMS:
        story.append(Paragraph(f"{code}: {name}", H1))
        clauses = [(n, comp, attr, o.get("spec", value), method) for n, (comp, attr, value, method, o) in enumerate(items, 1)]
        if code == "HC":  # MISMATCH M4: this clause implements a requirement that does not exist
            clauses.append((len(items) + 1, "hydraulic control system", "return line sizing", "1/2 in OD", "Analysis"))
        for n, comp, attr, value, method in clauses:
            sid = f"SPEC-{code}-{n:03d}"
            story.append(Paragraph(f"{sid} {cap(comp)}: {attr}", H3))
            story.append(Paragraph(f"Implements REQ-{code}-{n:03d}. The supplier shall provide the {comp} with a {attr} of {value}.", BODY))
            for k, text in enumerate(SPEC_SUBCLAUSES):
                story.append(Paragraph(f"{sid}.{k + 1} {text}", BODY))
            story.append(Paragraph(f"<b>Design note.</b> {pick(DESIGN_NOTES, sid)}", BODY))
            story.append(grid([["Parameter", "Value", "Verification"], [cap(attr), value, method]], [55, 75, 30]))
            story.append(Spacer(1, 3 * mm))
        story.append(PageBreak())
        story.append(Paragraph(f"Data sheet {code}: {name}", H2))
        story.append(grid([["Clause", "Item", "Parameter", "Value", "Verification"]] + [[f"SPEC-{code}-{n:03d}", cap(comp), cap(attr), value, method] for n, comp, attr, value, method in clauses], [24, 38, 40, 48, 20]))
        story.append(PageBreak())
    return story


# Sub-parts listed under each component, with their material.
PART_KINDS = [
    ("seal kit", "elastomer EL-9"), ("O-ring set", "elastomer EL-9"), ("back-up ring set", "PEEK"), ("fastener set", "low-alloy steel LA-7"),
    ("gasket", "nickel alloy NA-25"), ("test port plug", "nickel alloy NA-25"), ("nameplate", "stainless steel SS-16"), ("protective cap", "PEEK"),
]
MATERIAL_ATTRS = ("material", "body material", "line material", "anode material")
# Materials for components that have no material requirement of their own.
MATERIAL_DEFAULTS = {"external coating": "epoxy coating system CS-E3", "lifting set": "steel wire rope WR-1"}
# Components with no part of their own, or listed by tag or explicitly further down.
BOM_SKIP = {"preservation", "packaging", "handling", "gate valves", "valve actuators", "instrumentation tubing", "pressure transmitters",
            "temperature transmitters", "transmitters", "instrument needle valves", "instrument junction boxes", "downstream choke instrumentation",
            "chemical injection system"}
BOM_MAIN = {
    "actuated gate valves": ("Gate valve, actuated, 130 mm", 5),
    "manual valves": ("Gate valve, manual", 2),
    "valve stem seals": ("Valve stem seal set", 7),
    "body bolting": ("Stud bolt with two nuts, body bolting", 32),
    "cathodic protection": ("Anode, 45 kg", 8),
    "lifting points": ("Lifting point, padeye", 4),
    "chemical injection lines": ("Chemical injection line, 1/2 in OD, formed", 2),
    "electrical jumpers": ("Electrical jumper, 6 m", 2),
    "external coating": ("Coating system CS-E3, three coats", 1),
}
BOM_SINGLE = {"body bolting", "cathodic protection", "external coating", "lifting set", "valve stem seals", "electrical jumpers"}


def bom():
    story = front("Part bill of materials", BOM_DOC, "A",
                  "This document lists every part of the tree package, with its part number, material, quantity and the specification clause it comes from.",
                  [[f"{REQ_DOC} Rev C", "Project requirements"], [SPEC_DOC, "Technical specification"]])
    rows = [["Item", "Part number", "Description", "Material", "Qty", "Unit", "Spec clause"]]
    counter = {"item": 0, "pn": 4000}
    material_of = dict(MATERIAL_DEFAULTS)
    for code, name, items in SUBSYSTEMS:
        for comp, attr, value, method, o in items:
            if attr in MATERIAL_ATTRS:
                material_of[comp] = o.get("bom_material", value)

    def line(desc, material, qty, unit, clause, number=None):
        counter["item"] += 10
        counter["pn"] += 1
        rows.append([counter["item"], number or f"DPA-P-{counter['pn']}", desc, material, qty, unit, clause])

    for code, name, items in SUBSYSTEMS:
        if code in ("GEN", "DOC"):
            continue
        seen = {}
        for n, (comp, attr, value, method, o) in enumerate(items, 1):
            seen.setdefault(comp, f"SPEC-{code}-{n:03d}")
        for comp, clause in seen.items():
            if comp in BOM_SKIP:
                continue
            material = material_of.get(comp) or pick(["low-alloy steel LA-4", "super duplex SD-25", "nickel alloy NA-25"], code, comp)
            desc, qty = BOM_MAIN.get(comp, (f"{cap(comp)}, assembly", 1))
            line(desc, material, qty, "ea", clause)
            if comp in BOM_SINGLE:
                continue
            for k, (kind, kind_material) in enumerate(PART_KINDS):
                line(f"{cap(comp)}, {kind}", kind_material, qty * pick([1, 2, 4], clause, k), "ea", clause)  # per unit of the main line
    line("Valve actuator, fail-safe closed", "low-alloy steel LA-4", 4, "ea", "SPEC-MV-005")  # MISMATCH M5: five actuated valves
    line("Instrumentation tubing, 1/2 in OD, straight lengths", material_of["instrumentation tubing"], 12, "m", "SPEC-IT-005")  # MISMATCH M2
    line("Instrumentation tubing, 1/2 in OD, spare lengths", material_of["instrumentation tubing"], 8, "m", "SPEC-IT-005")  # decoy D2: 12 m + 8 m = 20 m
    # Instruments and valves by tag. No line for PTT-2: MISMATCH M9.
    for tag, desc, clause in [("PT-A1", "Pressure transmitter", "SPEC-IT-001"), ("PT-B1", "Pressure transmitter", "SPEC-IT-001"), ("TT-A1", "Temperature transmitter", "SPEC-IT-007"),
                              ("NV-A1", "Needle valve 1/2 in", "SPEC-IT-008"), ("NV-A2", "Needle valve 1/2 in", "SPEC-IT-008"), ("NV-B1", "Needle valve 1/2 in", "SPEC-IT-008"),
                              ("JB-1", "Instrument junction box", "SPEC-IT-009"), ("JB-2", "Instrument junction box", "SPEC-IT-009"),
                              ("CV-C1", "Dual check valve 1/2 in", "SPEC-CI-005"), ("CV-C2", "Dual check valve 1/2 in", "SPEC-CI-005")]:
        number = "DPA-P-4417" if tag in ("NV-A1", "CV-C1") else None  # MISMATCH M8: one part number, two parts
        line(f"{desc}, tag {tag}", "nickel alloy NA-25", 1, "ea", clause, number)
    story.append(Paragraph("Parts list", H1))
    story.append(grid(rows, [12, 24, 52, 38, 10, 10, 24]))
    story.append(PageBreak())
    story.append(Paragraph("Index by material", H1))
    story.append(Paragraph("The parts list again, sorted by material, so that each material's parts can be checked against the specification together.", BODY))
    story.append(grid([["Material", "Part number", "Description", "Qty", "Unit", "Item"]] + [[r[3], r[1], r[2], r[4], r[5], r[0]] for r in sorted(rows[1:], key=lambda r: (r[3], r[0]))], [40, 26, 66, 10, 10, 18]))
    story.append(PageBreak())
    story.append(Paragraph("Operating spares (two years)", H1))
    story.append(Paragraph("Spares are listed against the part they replace. Quantities are for two years of operation, as the documentation requirements ask.", BODY))
    spares = [["Item", "Part number", "Replaces", "Description", "Qty"]]
    for r in rows[1:]:
        if "seal kit" in str(r[2]) or "gasket" in str(r[2]):
            spares.append([f"S{r[0]}", f"{r[1]}-S", r[1], f"Spare: {r[2]}", 2])
    story.append(grid(spares, [16, 30, 26, 88, 10]))
    return story


def quality():
    story = front("Quality specification", QS_DOC, "A",
                  "This document states the quality requirements for the tree package: the quality system, inspection points, and an inspection and test plan for each part of the package with its acceptance criteria.",
                  [[f"{REQ_DOC} Rev C", "Project requirements"], [SPEC_DOC, "Technical specification"]])
    for title, text in QS_SECTIONS:
        story.append(Paragraph(title, H2))
        for k in range(3):
            story.append(Paragraph(text, BODY) if k == 0 else Paragraph(pick(SPEC_SUBCLAUSES, title, k).split(". ", 1)[1], BODY))
    story.append(PageBreak())
    story.append(Paragraph("Schedule of hold and witness points", H1))
    story.append(Paragraph("Every hold (H) and witness (W) point in the plans below, in plan order, for planning the operator's attendance.", BODY))
    story.append(grid([["Line", "Item", "Activity", "Point"]] + [[f"{code}-{n:02d}.2", cap(comp), f"{method} of {attr}", point]
                       for code, _, items in SUBSYSTEMS for n, (comp, attr, _, method, _) in enumerate(items, 1)
                       for point in [pick(["H", "W", "W", "R"], code, n)] if point != "R"], [20, 50, 84, 16]))
    story.append(PageBreak())
    for code, name, items in SUBSYSTEMS:
        story.append(Paragraph(f"ITP-{code}: {name}", H1))
        story.append(Paragraph(f"This plan covers the {name.lower()}. Each line names the requirement and specification clause it verifies.", BODY))
        rows = [["Line", "Activity", "Method", "Acceptance criterion", "Point", "Record", "Verifies"]]
        for n, (comp, attr, value, method, o) in enumerate(items, 1):
            crit = o.get("qs", value)
            for step, (activity, point) in enumerate([("Procedure review", "R"), (f"{method} of {attr}", pick(["H", "W", "W", "R"], code, n)), ("Record review", "R")]):
                rows.append([f"{code}-{n:02d}.{step + 1}", f"{cap(comp)}: {activity.lower() if step != 1 else activity}",
                             method if step == 1 else "Review", f"{cap(attr)}: {crit}" if step == 1 else "Complete and signed",
                             point, pick(["Test report", "Inspection report", "Certificate", "Design report"], code, n, step), f"REQ-{code}-{n:03d} / SPEC-{code}-{n:03d}"])
        story.append(grid(rows, [16, 36, 20, 44, 10, 22, 26]))
        for n, (comp, attr, value, method, o) in enumerate(items, 1):
            if method not in ("Test", "Inspection"):
                continue
            kind, steps = ("Test procedure TP", TEST_STEPS) if method == "Test" else ("Inspection procedure IP", INSPECTION_STEPS)
            story.append(Paragraph(f"{kind}-{code}-{n:02d}: {comp}, {attr}", H3))
            story.append(Paragraph(f"Acceptance: {o.get('qs', value)}. Verifies REQ-{code}-{n:03d}.", BODY))
            for k, step in enumerate(steps, 1):
                story.append(Paragraph(f"{k}. {step}", BODY))
        story.append(Paragraph(f"Records for ITP-{code}", H3))
        story.append(grid([["Record", "Covers", "Kept by", "Retention"]] + [[f"REC-{code}-{n:02d}", f"{cap(comp)}: {attr}", pick(["Supplier quality", "Supplier engineering", "Test department"], code, n, "rec"), "Life of the equipment"] for n, (comp, attr, *_ ) in enumerate(items, 1)], [26, 80, 36, 32]))
        story.append(Paragraph("Notes to this plan", H3))
        for k in range(4):
            story.append(Paragraph(f"{k + 1}. {pick(SPEC_SUBCLAUSES, code, 'note', k)}", BODY))
        story.append(PageBreak())
    return story


def build(name, story, doc_no):
    path = HERE / name

    def footer(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.drawString(20 * mm, 10 * mm, f"{PROJECT} · {doc_no} · synthetic test material")
        canvas.drawRightString(190 * mm, 10 * mm, f"Page {doc.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(str(path), pagesize=A4, leftMargin=20 * mm, rightMargin=20 * mm, topMargin=18 * mm, bottomMargin=18 * mm,
                            title=f"{doc_no} {PROJECT}", author="synthetic", creator="generate_documents.py", invariant=1)
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return doc.page


def main():
    total = 0
    for name, maker, doc_no in [("01-project-requirements.pdf", requirements, REQ_DOC), ("02-technical-specification.pdf", specification, SPEC_DOC),
                                ("03-part-bom.pdf", bom, BOM_DOC), ("04-quality-specification.pdf", quality, QS_DOC)]:
        pages = build(name, maker(), doc_no)
        total += pages
        print(f"{name}: {pages} pages")
    print(f"total: {total} pages")


if __name__ == "__main__":
    main()
