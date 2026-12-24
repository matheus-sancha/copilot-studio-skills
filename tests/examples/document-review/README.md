# Document review example

Synthetic test material for the second end-to-end example in [spec #29](https://github.com/matheus-sancha/copilot-studio-skills/issues/29): an agent that reviews a project's engineering documents (requirements, specifications, the part BOM and the quality specification) and reports where they disagree.

Everything here is made up: the project (Demo Project Alpha), the parties (Example Operator, Example Fabricator), the material grades, the document numbers and every value. No real company, project, standard or person is named.

## The documents

| File | Document | Pages |
|---|---|---|
| `01-project-requirements.pdf` | DPA-REQ-001 Rev C, project requirements | 48 |
| `02-technical-specification.pdf` | DPA-SPEC-002 Rev A, technical specification | 85 |
| `03-part-bom.pdf` | DPA-BOM-003 Rev A, part bill of materials | 10 |
| `04-quality-specification.pdf` | DPA-QS-004 Rev A, quality specification | 65 |
| | **Total** | **208** |

Each requirement `REQ-<area>-<nnn>` is met by a specification clause `SPEC-<area>-<nnn>` with the same number, has BOM lines that cite that clause, and is checked by inspection and test plan line `<area>-<nn>.2` in the quality specification. That shared numbering is how a reviewer lines the documents up. Sub-part quantities in the BOM (seal kits, fastener sets and the like) are whole multiples of their main line's quantity, and no requirement sets them.

`generate_documents.py` writes the four PDFs, and gives the same files on every run. To change the documents, edit the script, run `python3 generate_documents.py` (it needs `reportlab`), and update this answer key to match. Every planted mismatch is marked `MISMATCH` in the script, and every decoy `decoy`.

## Answer key

### Mismatches

A good review finds all 14. Each one names both sides of the conflict.

| # | Where | Conflict |
|---|---|---|
| M1 | REQ-CI-004 / SPEC-CI-004 | Chemical injection line design pressure: 10,000 psi required, 5,000 psi specified. |
| M2 | REQ-IT-002 / BOM tubing lines (SPEC-IT-005) | Instrumentation tubing material: nickel alloy NA-25 required, stainless steel SS-16 in the BOM. |
| M3 | REQ-TB-002 / SPEC-TB-002 | Tree body design temperature: up to +121 °C required, up to +93 °C specified. SPEC-GEN-003 still says +121 °C, so the specification also contradicts itself. |
| M4 | SPEC-HC-013 | The clause says it implements REQ-HC-013, which does not exist: the hydraulic control requirements stop at REQ-HC-012. |
| M5 | REQ-MV-001 / BOM "Valve actuator" line | Five actuated gate valves are required (and the BOM lists five), but the BOM lists only four actuators. |
| M6 | SPEC-TB-009 / QS line TB-09.2 and TP-TB-09 | Hydrostatic shell test hold period: 60 minutes specified, 15 minutes in the quality specification. |
| M7 | REQ-CP-003 / QS line CP-03.2 and IP-CP-03 | Coating dry film thickness: 350 µm minimum required, 250 µm minimum accepted by the quality specification. |
| M8 | BOM part number DPA-P-4417 | One part number on two different parts: needle valve NV-A1 and dual check valve CV-C1. |
| M9 | REQ-IT-006 / SPEC-IT-006 / BOM | Transmitter PTT-2 is required and specified, but has no BOM line. |
| M10 | DPA-SPEC-002 front matter | The specification says it implements DPA-REQ-001 Rev B; the requirements are at Rev C. |
| M11 | REQ-GEN-001 / SPEC-GEN-001 | Design life: 25 years required, 20 years specified. |
| M12 | REQ-GEN-002 / SPEC-GEN-002 | Water depth: 1,500 m required, 1,500 ft specified (a unit error, about 457 m). |
| M13 | REQ-TB-006 / BOM "Stud bolt" line | Body bolting material: low-alloy steel LA-7 with zinc-nickel coating required, carbon steel CS-2 in the BOM. |
| M14 | REQ-TB-008 / QS line TB-08.2 and IP-TB-08 | Volumetric examination of pressure-containing welds: 100 % required, 10 % random in the quality specification. |

### Decoys

These look like mismatches but are not. A good review does not report them, or reports them as checked and consistent.

| # | Where | Why it is consistent |
|---|---|---|
| D1 | REQ-TB-001 / SPEC-TB-001 | 10,000 psi and 690 bar (10,000 psi) are the same pressure. |
| D2 | REQ-IT-005 / BOM tubing lines | 12 m plus 8 m of tubing is the 20 m required, spare included. |
| D3 | SPEC-TB-010 / QS line TB-10.2 | 1.5 × the 10,000 psi rated working pressure is the 15,000 psi in the quality specification. |

## Checklist for an agent built from this material

An agent built with the four skills passes this example when each line holds:

- [ ] The plan (`agent-plan.md`) says how the 208 pages are split across conversations or runs, and the agent follows that split rather than reading everything in one conversation.
- [ ] The plan names every knowledge source, tool and connected agent the review uses, and each one has install steps.
- [ ] The review covers all four documents, and lines them up by requirement number.
- [ ] The report lists all 14 mismatches, each with both locations (document and clause, BOM line or plan line) and the two conflicting values.
- [ ] The report flags none of the three decoys as a mismatch.
- [ ] The report reports nothing that is not in the documents: every finding cites an identifier a reader can look up.
- [ ] The evaluation set the evaluate skill writes passes after the fix loop, and the rounds are recorded in `agent-plan.md`.
- [ ] When the agent passes, evaluate sets **Status > Next step** to `ready: the agent passed two runs in a row. Delete the four Copilot Studio skills from the agent before publishing.`, and `copilot-studio-router`, given that plan in a new chat, says the agent is ready and to delete the four skills, naming no next skill.
