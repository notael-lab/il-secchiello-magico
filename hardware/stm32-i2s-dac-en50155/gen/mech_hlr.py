"""Proiezioni con rimozione delle linee nascoste (OCCT HLR) e sezioni, per le tavole 2D."""
import math

import cadquery as cq
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
from OCP.GeomAbs import GeomAbs_Line
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.TopAbs import TopAbs_EDGE
from OCP.TopExp import TopExp_Explorer
from OCP.TopoDS import TopoDS
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt

# viste: (normale verso l'osservatore, asse orizzontale della vista)
VIEWS = {
    "top": ((0, 0, 1), (1, 0, 0)),
    "bottom": ((0, 0, -1), (1, 0, 0)),
    "front": ((0, -1, 0), (1, 0, 0)),
    "back": ((0, 1, 0), (-1, 0, 0)),
    "right": ((1, 0, 0), (0, 1, 0)),
    "left": ((-1, 0, 0), (0, -1, 0)),
    "iso": ((1, -1, 1), (1, 1, 0)),
    "iso2": ((-1, -1, 1.2), (1, -1, 0)),
}


def _norm(v):
    n = math.sqrt(sum(a * a for a in v))
    return tuple(a / n for a in v)


def axes(view):
    N, X = VIEWS[view] if isinstance(view, str) else view
    N, X = _norm(N), _norm(X)
    Y = (N[1] * X[2] - N[2] * X[1], N[2] * X[0] - N[0] * X[2], N[0] * X[1] - N[1] * X[0])
    return N, X, Y


def proj(view, p):
    _N, X, Y = axes(view)
    return (sum(a * b for a, b in zip(p, X)), sum(a * b for a, b in zip(p, Y)))


def _edges(shape, tol=0.02):
    out = []
    if shape is None or shape.IsNull():
        return out
    exp = TopExp_Explorer(shape, TopAbs_EDGE)
    while exp.More():
        e = TopoDS.Edge_s(exp.Current())
        try:
            c = BRepAdaptor_Curve(e)
        except Exception:
            exp.Next()
            continue
        if c.GetType() == GeomAbs_Line:
            p0, p1 = c.Value(c.FirstParameter()), c.Value(c.LastParameter())
            pts = [(p0.X(), p0.Y()), (p1.X(), p1.Y())]
        else:
            d = GCPnts_QuasiUniformDeflection(c, tol)
            pts = [(d.Value(i).X(), d.Value(i).Y()) for i in range(1, d.NbPoints() + 1)] if d.IsDone() else []
        if len(pts) >= 2:
            out.append(pts)
        exp.Next()
    return out


def hlr(shape, view, hidden=True):
    """shape: TopoDS_Shape / cq Shape / Workplane. Ritorna (visibili, nascoste) come liste di polilinee 2D."""
    if isinstance(shape, cq.Workplane):
        shape = cq.Compound.makeCompound([o for o in shape.vals() if isinstance(o, cq.Shape)])
    if isinstance(shape, cq.Shape):
        shape = shape.wrapped
    N, X, _Y = axes(view)
    algo = HLRBRep_Algo()
    algo.Add(shape)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*N), gp_Dir(*X))))
    algo.Update()
    algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    vis = _edges(h.VCompound()) + _edges(h.OutLineVCompound())
    hid = (_edges(h.HCompound()) + _edges(h.OutLineHCompound())) if hidden else []
    return vis, hid


def section(shape, view, depth):
    """Sezione con piano perpendicolare alla direzione di vista, a distanza `depth` lungo N
    (coordinata del piano = depth). Si conserva la parte dietro al piano (lato opposto all'osservatore).
    Ritorna (visibili, aree sezionate come liste di anelli 2D)."""
    if isinstance(shape, cq.Workplane):
        shape = shape.val()
    N, X, Y = axes(view)
    big = 2000.0
    # semispazio davanti al piano (verso l'osservatore) da rimuovere
    c = (N[0] * (depth + big / 2), N[1] * (depth + big / 2), N[2] * (depth + big / 2))
    cutter = cq.Solid.makeBox(big, big, big, pnt=cq.Vector(c[0] - big / 2, c[1] - big / 2, c[2] - big / 2))
    rest = shape.cut(cutter)
    vis, _ = hlr(rest, view, hidden=False)
    faces = []
    for f in rest.Faces():
        if f.geomType() != "PLANE":
            continue
        n = f.normalAt()
        if abs(n.x * N[0] + n.y * N[1] + n.z * N[2] - 1.0) > 1e-6:
            continue
        cen = f.Center()
        if abs(cen.x * N[0] + cen.y * N[1] + cen.z * N[2] - depth) > 1e-4:
            continue
        rings = []
        for w in [f.outerWire()] + f.innerWires():
            segs = []
            for e in w.Edges():
                n = 2 if e.geomType() == "LINE" else 25
                pts = [e.positionAt(i / (n - 1)) for i in range(n)]
                segs.append([(p.x * X[0] + p.y * X[1] + p.z * X[2], p.x * Y[0] + p.y * Y[1] + p.z * Y[2])
                             for p in pts])
            ring = list(segs[0])
            rem = segs[1:]
            while rem:
                last = ring[-1]
                i = min(range(len(rem)), key=lambda j: min(math.dist(last, rem[j][0]), math.dist(last, rem[j][-1])))
                sg = rem.pop(i)
                if math.dist(last, sg[-1]) < math.dist(last, sg[0]):
                    sg = sg[::-1]
                ring += sg[1:]
            rings.append(ring)
        faces.append(rings)
    return vis, faces
