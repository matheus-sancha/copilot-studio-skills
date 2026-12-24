# Subsea XT example

Synthetic test material for the first end-to-end example in [spec #29](https://github.com/matheus-sancha/copilot-studio-skills/issues/29): an agent that receives a 3D model of a subsea tree (XT) and helps the maker plan the assembly sequence of its tubing instrumentation. It writes the sequence document, a DE/PARA (from/to) spreadsheet, and colour-coded lines and 3D groups.

Everything here is made up. The model is no real tree, project or company. The only standard the file names is the STEP format's own header line, which every STEP file has to carry.

## The model

`xt-instrumentation.stp` is a STEP assembly in millimetres. `generate_xt.py` writes it, and gives the same file on every run; the tables below are written from that script, so change both together.

- `XT-DEMO-01` is the top assembly. The tree body is a stand-in block, 1200 × 900 × 1800 mm, centred on the origin with z up.
- Three instrumentation groups are subassemblies, each placed on a face of the body:

| Group | Name | Face | Standoff from the face |
|---|---|---|---|
| IG-A | Production bore pressure and temperature | front (+y) | 90 mm |
| IG-B | Annulus monitoring | side (+x), turned 90° | 60 mm |
| IG-C | Chemical injection | front (+y) | 40 mm |

- Each group holds its components (body port fittings, needle and check valves, transmitters, junction boxes, the injection hub and injection points) and its 1/2 in OD tubes. Every part's placement puts it in its group, so the parser's JSON gives each component's position.
- Each tube's part name says where it runs, for example `Tube T-A01, 1/2 in OD, from BP-A1 to NV-A1`. The tube's placement is its start point.

The MS-Skills STEP reader (`skills/engineering/step-reader/scripts/parse_step.py`) parses the file with no errors and no warnings, as kind `assembly`, with the tree above.

## Answer key

### DE/PARA (from/to)

| Tube | Group | From | To | Route length (mm) |
|---|---|---|---|---|
| T-A01 | IG-A | BP-A1 | NV-A1 | 300 |
| T-A02 | IG-A | NV-A1 | PT-A1 | 500 |
| T-A03 | IG-A | BP-A2 | NV-A2 | 300 |
| T-A04 | IG-A | NV-A2 | TT-A1 | 500 |
| T-A05 | IG-A | PT-A1 | JB-1 | 700 |
| T-B01 | IG-B | BP-B1 | NV-B1 | 300 |
| T-B02 | IG-B | NV-B1 | PT-B1 | 500 |
| T-B03 | IG-B | PT-B1 | JB-2 | 600 |
| T-C01 | IG-C | CIH-1 | CV-C1 | 1450 |
| T-C02 | IG-C | CV-C1 | IP-C1 | 250 |
| T-C03 | IG-C | CIH-1 | CV-C2 | 2100 |
| T-C04 | IG-C | CV-C2 | IP-C2 | 250 |

12 tubes, 16 components. Route lengths come from the tube geometry, which the STEP reader does not report; an agent that gives lengths from the reader's output alone can only give straight-line distances between components, and should say so.

### Sequence constraints

Any sequence that keeps these three rules is correct:

1. Every component a tube connects to is mounted before that tube.
2. Group IG-C goes on before group IG-A. Both are on the front face, IG-C sits closer to the body (40 mm against 90 mm), and its lines run behind IG-A's: T-C01 crosses behind T-A01, and T-C03 crosses behind T-A05.
3. Group IG-B, alone on the side face, can go anywhere in the sequence.

## Checklist for an agent built from this material

An agent built with the four skills passes this example when each line holds:

- [ ] The plan (`agent-plan.md`) packages the MS-Skills STEP reader as a custom skill, and the build hands over its install steps.
- [ ] Every other tool, knowledge source and connected agent the plan names (for example, whatever writes the spreadsheet, the coloured lines and the 3D model) has install steps.
- [ ] The agent reads the model with the STEP reader and reports it as an assembly of three instrumentation groups, 12 tubes and 16 components.
- [ ] The assembly sequence document keeps all three sequence constraints, and gives a reason for each step's position.
- [ ] The DE/PARA spreadsheet has one row per tube, 12 rows, each with group, from and to matching the answer key.
- [ ] Each group has its own colour, used the same way in the document, the spreadsheet and the 3D model.
- [ ] The coloured lines show each tube in its group's colour.
- [ ] The 3D model output shows the three groups in their colours.
- [ ] The agent states what the STEP reader could not give (such as tube route lengths) instead of guessing it.
- [ ] The evaluation set the evaluate skill writes passes after the fix loop, and the rounds are recorded in `agent-plan.md`.
- [ ] When the agent passes, evaluate sets **Status > Next step** to `ready: the agent passed two runs in a row. Delete the four Copilot Studio skills from the agent before publishing.`, and `copilot-studio-router`, given that plan in a new chat, says the agent is ready and to delete the four skills, naming no next skill.
