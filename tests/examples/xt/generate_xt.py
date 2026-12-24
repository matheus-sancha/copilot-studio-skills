"""Writes xt-instrumentation.stp, the synthetic subsea XT model for the XT example.

    python3 generate_xt.py

The model is made up: a plain block stands in for the tree body, and three
instrumentation groups of 1/2 in tubing, valves and instruments sit on two of its
faces. Every tube's part name says which component it runs from and to. The
answer key in README.md is written from the tables below, so change both together.
"""

import math
from pathlib import Path

OUT = Path(__file__).with_name("xt-instrumentation.stp")

BODY = (1200.0, 900.0, 1800.0)  # x, y, z in mm, centred on the origin, z up
TUBE_HALF = 6.35  # half of 1/2 in OD, in mm
BOX_HALF = 20.0  # half the side of a component's stand-in cube, in mm

# Each group: its frame on the body (origin, local z, local x), its components
# (tag, description, position in the frame) and its tubes (tag, from, to, route).
# The frame's local y points away from the body face, so y = 0 is the standoff plane.
GROUPS = [
    {
        "id": "IG-A",
        "name": "Instrumentation group A, production bore pressure and temperature",
        "frame": ((0.0, 450.0 + 90.0, 0.0), (0, 0, 1), (1, 0, 0)),
        "components": [
            ("BP-A1", "Body port fitting", (-300, 0, 700)),
            ("BP-A2", "Body port fitting", (300, 0, 700)),
            ("NV-A1", "Needle valve", (-300, 0, 400)),
            ("NV-A2", "Needle valve", (300, 0, 400)),
            ("PT-A1", "Pressure transmitter", (-100, 0, 100)),
            ("TT-A1", "Temperature transmitter", (100, 0, 100)),
            ("JB-1", "Instrument junction box", (-100, 0, -600)),
        ],
        "tubes": [
            ("T-A01", "BP-A1", "NV-A1", [(-300, 0, 700), (-300, 0, 400)]),
            ("T-A02", "NV-A1", "PT-A1", [(-300, 0, 400), (-300, 0, 100), (-100, 0, 100)]),
            ("T-A03", "BP-A2", "NV-A2", [(300, 0, 700), (300, 0, 400)]),
            ("T-A04", "NV-A2", "TT-A1", [(300, 0, 400), (300, 0, 100), (100, 0, 100)]),
            ("T-A05", "PT-A1", "JB-1", [(-100, 0, 100), (-100, 0, -600)]),
        ],
    },
    {
        "id": "IG-B",
        "name": "Instrumentation group B, annulus monitoring",
        "frame": ((600.0 + 60.0, 0.0, 0.0), (0, 0, 1), (0, -1, 0)),
        "components": [
            ("BP-B1", "Body port fitting", (0, 0, 600)),
            ("NV-B1", "Needle valve", (0, 0, 300)),
            ("PT-B1", "Pressure transmitter", (200, 0, 0)),
            ("JB-2", "Instrument junction box", (200, 0, -600)),
        ],
        "tubes": [
            ("T-B01", "BP-B1", "NV-B1", [(0, 0, 600), (0, 0, 300)]),
            ("T-B02", "NV-B1", "PT-B1", [(0, 0, 300), (0, 0, 0), (200, 0, 0)]),
            ("T-B03", "PT-B1", "JB-2", [(200, 0, 0), (200, 0, -600)]),
        ],
    },
    {
        "id": "IG-C",
        "name": "Instrumentation group C, chemical injection",
        "frame": ((0.0, 450.0 + 40.0, 0.0), (0, 0, 1), (1, 0, 0)),
        "components": [
            ("CIH-1", "Chemical injection hub", (-450, 0, -700)),
            ("CV-C1", "Check valve", (-200, 0, 500)),
            ("CV-C2", "Check valve", (450, 0, 500)),
            ("IP-C1", "Injection point fitting", (-200, 0, 750)),
            ("IP-C2", "Injection point fitting", (450, 0, 750)),
        ],
        "tubes": [
            ("T-C01", "CIH-1", "CV-C1", [(-450, 0, -700), (-450, 0, 500), (-200, 0, 500)]),
            ("T-C02", "CV-C1", "IP-C1", [(-200, 0, 500), (-200, 0, 750)]),
            ("T-C03", "CIH-1", "CV-C2", [(-450, 0, -700), (-450, 0, -400), (450, 0, -400), (450, 0, 500)]),
            ("T-C04", "CV-C2", "IP-C2", [(450, 0, 500), (450, 0, 750)]),
        ],
    },
]


def route_length(route):
    return sum(math.dist(a, b) for a, b in zip(route, route[1:]))


class Writer:
    def __init__(self):
        self.lines = []
        self.next_id = 1

    def add(self, text):
        ref = self.next_id
        self.next_id += 1
        self.lines.append(f"#{ref}={text};")
        return f"#{ref}"

    def point(self, p):
        return self.add("CARTESIAN_POINT('',(" + ",".join(f"{float(c):.2f}" for c in p) + "))")

    def direction(self, d):
        return self.add("DIRECTION('',(" + ",".join(f"{float(c):.1f}" for c in d) + "))")


def prism_faces(w, a, b, half):
    """Side faces of a square prism of half-width `half` from a to b."""
    axis = [bb - aa for aa, bb in zip(a, b)]
    n = math.sqrt(sum(c * c for c in axis))
    axis = [c / n for c in axis]
    helper = (0, 0, 1) if abs(axis[2]) < 0.9 else (1, 0, 0)
    u = [axis[1] * helper[2] - axis[2] * helper[1], axis[2] * helper[0] - axis[0] * helper[2], axis[0] * helper[1] - axis[1] * helper[0]]
    un = math.sqrt(sum(c * c for c in u))
    u = [c / un for c in u]
    v = [axis[1] * u[2] - axis[2] * u[1], axis[2] * u[0] - axis[0] * u[2], axis[0] * u[1] - axis[1] * u[0]]
    corners = [(su, sv) for su, sv in ((1, 1), (-1, 1), (-1, -1), (1, -1))]

    def off(p, su, sv):
        return [p[i] + half * (su * u[i] + sv * v[i]) for i in range(3)]

    faces = []
    for k in range(4):
        su0, sv0 = corners[k]
        su1, sv1 = corners[(k + 1) % 4]
        pts = [w.point(off(a, su0, sv0)), w.point(off(a, su1, sv1)), w.point(off(b, su1, sv1)), w.point(off(b, su0, sv0))]
        faces.append(face(w, pts))
    return faces


def box_faces(w, centre, half):
    hx, hy, hz = half
    cx, cy, cz = centre
    c = lambda sx, sy, sz: w.point((cx + sx * hx, cy + sy * hy, cz + sz * hz))
    v = {(sx, sy, sz): c(sx, sy, sz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)}
    quads = [
        [(-1, -1, -1), (1, -1, -1), (1, 1, -1), (-1, 1, -1)],
        [(-1, -1, 1), (-1, 1, 1), (1, 1, 1), (1, -1, 1)],
        [(-1, -1, -1), (-1, -1, 1), (1, -1, 1), (1, -1, -1)],
        [(-1, 1, -1), (1, 1, -1), (1, 1, 1), (-1, 1, 1)],
        [(-1, -1, -1), (-1, 1, -1), (-1, 1, 1), (-1, -1, 1)],
        [(1, -1, -1), (1, -1, 1), (1, 1, 1), (1, 1, -1)],
    ]
    return [face(w, [v[k] for k in q]) for q in quads]


def face(w, pts):
    loop = w.add("POLY_LOOP('',(" + ",".join(pts) + "))")
    bound = w.add(f"FACE_OUTER_BOUND('',{loop},.T.)")
    return w.add(f"FACE_SURFACE('',({bound}),{w.plane},.T.)")


def main():
    w = Writer()
    app = w.add("APPLICATION_CONTEXT('automotive design')")
    pc = w.add(f"PRODUCT_CONTEXT('',{app},'mechanical')")
    pdc = w.add(f"PRODUCT_DEFINITION_CONTEXT('part definition',{app},'design')")
    mm = w.add("(LENGTH_UNIT()NAMED_UNIT(*)SI_UNIT(.MILLI.,.METRE.))")
    kg = w.add("(MASS_UNIT()NAMED_UNIT(*)SI_UNIT(.KILO.,.GRAM.))")
    rad = w.add("(NAMED_UNIT(*)PLANE_ANGLE_UNIT()SI_UNIT($,.RADIAN.))")
    gctx = w.add(f"(GEOMETRIC_REPRESENTATION_CONTEXT(3)GLOBAL_UNIT_ASSIGNED_CONTEXT(({mm},{kg},{rad}))REPRESENTATION_CONTEXT('','3D'))")
    origin = w.point((0, 0, 0))
    z = w.direction((0, 0, 1))
    x = w.direction((1, 0, 0))
    frame = w.add(f"AXIS2_PLACEMENT_3D('',{origin},{z},{x})")
    w.plane = w.add(f"PLANE('',{frame})")

    def product(pid, name, faces=None, extra_items=()):
        p = w.add(f"PRODUCT('{pid}','{name}','',({pc}))")
        pdf = w.add(f"PRODUCT_DEFINITION_FORMATION('A','',{p})")
        pd = w.add(f"PRODUCT_DEFINITION('design','',{pdf},{pdc})")
        pds = w.add(f"PRODUCT_DEFINITION_SHAPE('','',{pd})")
        items = [frame, *extra_items]
        if faces:
            shell = w.add("OPEN_SHELL('',(" + ",".join(faces) + "))")
            model = w.add(f"SHELL_BASED_SURFACE_MODEL('',({shell}))")
            items.append(model)
            rep = w.add(f"MANIFOLD_SURFACE_SHAPE_REPRESENTATION('{name}',(" + ",".join(items) + f"),{gctx})")
        else:
            rep = w.add(f"SHAPE_REPRESENTATION('{name}',(" + ",".join(items) + f"),{gctx})")
        w.add(f"SHAPE_DEFINITION_REPRESENTATION({pds},{rep})")
        return pd, rep

    def place(parent, child, instance, where):
        parent_pd, parent_rep = parent
        child_pd, child_rep = child
        nauo = w.add(f"NEXT_ASSEMBLY_USAGE_OCCURRENCE('{instance}','{instance}','',{parent_pd},{child_pd},$)")
        pds = w.add(f"PRODUCT_DEFINITION_SHAPE('','',{nauo})")
        rr = w.next_id + 1
        w.add(f"CONTEXT_DEPENDENT_SHAPE_REPRESENTATION(#{rr},{pds})")
        idt = rr + 1
        w.add(f"(REPRESENTATION_RELATIONSHIP('','',{child_rep},{parent_rep})REPRESENTATION_RELATIONSHIP_WITH_TRANSFORMATION(#{idt})SHAPE_REPRESENTATION_RELATIONSHIP())")
        w.add(f"ITEM_DEFINED_TRANSFORMATION('','',{frame},{where})")

    def axis(o, zdir, xdir, label):
        return w.add(f"AXIS2_PLACEMENT_3D('{label}',{w.point(o)},{w.direction(zdir)},{w.direction(xdir)})")

    # Placement frames for the top assembly are made first: its representation lists them.
    body_at = axis((0, 0, 0), (0, 0, 1), (1, 0, 0), 'tree body')
    group_at = {g["id"]: axis(*g["frame"], g["id"]) for g in GROUPS}
    top = product("XT-DEMO-01", "Subsea tree with tubing instrumentation (synthetic)", extra_items=[body_at, *group_at.values()])
    body = product("XT-DEMO-01-BODY", "Tree body (stand-in block)", box_faces(w, (0, 0, 0), [c / 2 for c in BODY]))
    place(top, body, "Tree body:1", body_at)

    for g in GROUPS:
        # Each part's geometry sits at its own origin; its placement puts it in the group.
        comp_at = [axis(pos, (0, 0, 1), (1, 0, 0), tag) for tag, _, pos in g["components"]]
        tube_at = [axis(route[0], (0, 0, 1), (1, 0, 0), tag) for tag, _, _, route in g["tubes"]]
        group = product(g["id"], g["name"], extra_items=comp_at + tube_at)
        place(top, group, f"{g['id']}:1", group_at[g["id"]])
        for (tag, desc, _), at in zip(g["components"], comp_at):
            part = product(tag, f"{desc} {tag}", box_faces(w, (0, 0, 0), (BOX_HALF,) * 3))
            place(group, part, f"{tag}:1", at)
        for (tag, src, dst, route), at in zip(g["tubes"], tube_at):
            local = [[c - o for c, o in zip(p, route[0])] for p in route]
            faces = [f for a, b in zip(local, local[1:]) for f in prism_faces(w, a, b, TUBE_HALF)]
            part = product(tag, f"Tube {tag}, 1/2 in OD, from {src} to {dst}", faces)
            place(group, part, f"{tag}:1", at)

    header = [
        "ISO-10303-21;",
        "HEADER;",
        "/* Synthetic test model for the copilot-studio-skills XT example. Made up:",
        "   no real tree, project or company. Generated by generate_xt.py. */",
        "FILE_DESCRIPTION(('Synthetic subsea XT with tubing instrumentation'),'2;1');",
        "FILE_NAME('xt-instrumentation.stp','2026-12-24T00:00:00',('Synthetic'),('None'),'generate_xt.py','Synthetic CAD 1.0','');",
        "FILE_SCHEMA(('AUTOMOTIVE_DESIGN { 1 0 10303 214 3 1 1 1 }'));",
        "ENDSEC;",
        "DATA;",
    ]
    OUT.write_text("\n".join(header + w.lines + ["ENDSEC;", "END-ISO-10303-21;", ""]), encoding="ascii")

    for g in GROUPS:
        for tag, src, dst, route in g["tubes"]:
            print(f"| {tag} | {g['id']} | {src} | {dst} | {route_length(route):.0f} |")


if __name__ == "__main__":
    main()
