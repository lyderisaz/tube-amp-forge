"""Shelf placement and a two-layer grid maze router (A*, through-hole pads)."""
import heapq
import math
import numpy as np
from scipy import ndimage
from .lib import get_fp

G = 0.254            # routing grid, mm (0.01 in)


def place(board, width, margin=6.0, gap=5.0, order=None, spacing=1.5):
    """Shelf-pack parts group by group. Returns (x1,y1,x2,y2) outline."""
    groups = {}
    for p in board.parts:
        groups.setdefault(p.group, []).append(p)
    names = order or list(groups)
    x = y = margin
    rowh = 0.0
    for gname in names:
        if x > margin:
            x = margin; y += rowh + gap; rowh = 0.0
        for p in groups[gname]:
            fp = get_fp(p.fp)
            w, h = 2 * fp["hw"], 2 * fp["hh"]
            if x + w > width - margin and x > margin:
                x = margin; y += rowh + max(2.0, spacing); rowh = 0.0
            p.x = round((x + w / 2) / G) * G
            p.y = round((y + h / 2) / G) * G
            x += w + spacing
            rowh = max(rowh, h)
        # next group starts on a new shelf
    height = y + rowh + margin
    return (0.0, 0.0, width, round(height / G) * G)


def _abs_pads(board):
    for p in board.parts:
        fp = get_fp(p.fp)
        by = {num: net for _, num, net in p.pins}
        for pad in fp["pads"]:
            yield p, pad, by.get(int(pad["n"])), p.x + pad["x"], p.y + pad["y"]


def route(board, outline, classes, via_cost=14, verbose=True, max_nodes=3000000, first=()):
    """classes: net -> (clearance, width). Default (0.25, 0.3). Returns tracks, vias, failed."""
    x0, y0, x1, y1 = outline
    nx, ny = int(round((x1 - x0) / G)) + 1, int(round((y1 - y0) / G)) + 1
    nets = board.nets()
    nid = {n: i + 1 for i, n in enumerate(nets)}
    own = [np.zeros((ny, nx), dtype=np.int32) for _ in range(2)]     # actual copper owner per layer
    edge = max(int(round(1.0 / G)), 1)
    # keep-out near the board edge (treated as foreign copper id -1)
    for l in range(2):
        own[l][:edge, :] = -1; own[l][-edge:, :] = -1; own[l][:, :edge] = -1; own[l][:, -edge:] = -1

    def cell(x, y):
        return int(round((y - y0) / G)), int(round((x - x0) / G))

    def stamp(l, cy, cx, r, n):
        ys = slice(max(cy - r, 0), min(cy + r + 1, ny)); xs = slice(max(cx - r, 0), min(cx + r + 1, nx))
        sub = own[l][ys, xs]
        yy, xx = np.ogrid[ys, xs]
        m = ((yy - cy) ** 2 + (xx - cx) ** 2) <= r * r
        sub[m & (sub == 0)] = n

    pads_by_net = {}
    for p, pad, net, ax, ay in _abs_pads(board):
        r = int(math.ceil(pad["w"] / 2 / G))
        cy, cx = cell(ax, ay)
        n = nid[net] if net else -2        # unconnected pads are foreign to everyone
        for l in range(2):
            stamp(l, cy, cx, r, n)
        if net:
            pads_by_net.setdefault(net, []).append((ax, ay, cy, cx))
    cls = lambda net: classes.get(net, (0.25, 0.3))
    tracks, vias, failed = [], [], []
    # order: short nets first, power later with wide rules
    def span(net):
        pts = pads_by_net.get(net, [])
        if len(pts) < 2:
            return 0
        xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
        return (max(xs) - min(xs)) + (max(ys) - min(ys))
    order = sorted([n for n in nets if len(pads_by_net.get(n, [])) >= 2],
                   key=lambda n: (n not in first, cls(n)[0] > 0.25, span(n)))
    allcls = sorted({cls(n) for n in nets})

    def blocked_for(net):
        n = nid[net]
        clr, w = cls(net)
        out = []
        for l in range(2):
            foreign = (own[l] != 0) & (own[l] != n)
            if not foreign.any():
                out.append(np.zeros((ny, nx), bool)); out.append(np.zeros((ny, nx), bool)); continue
            dist = ndimage.distance_transform_edt(~foreign) * G
            # per-class owner clearance: conservative -> use the larger of the two nets' clearances
            req = clr + w / 2 + (0.32 if clr > 0.25 else 0.18)
            # HV foreign nets demand their own larger clearance
            maxclr = max(c for c, _ in allcls)
            if maxclr > clr:
                hv = np.isin(own[l], [nid[m] for m in nets if cls(m)[0] > clr and m != net])
                if hv.any():
                    d2 = ndimage.distance_transform_edt(~hv) * G
                    out_l = (dist < req) | (d2 < maxclr + w / 2 + 0.32)
                else:
                    out_l = dist < req
            else:
                out_l = dist < req
            via_blk = (dist < req + (0.45 - w / 2) + 0.1) if True else None
            out.append(out_l); out.append(via_blk)
        return out    # [blk0, via0, blk1, via1]

    nodes_total = 0
    for net in order:
        n = nid[net]; clr, w = cls(net)
        blk = blocked_for(net)
        pads = pads_by_net[net]
        tree = set()
        # seed tree with the first pad (both layers)
        _, _, cy, cx = pads[0]
        tree.add((0, cy, cx)); tree.add((1, cy, cx))
        rest = sorted(pads[1:], key=lambda q: abs(q[2] - cy) + abs(q[3] - cx))
        ok = True
        for (ax, ay, sy, sx) in rest:
            # A* from pad to the tree
            ty = [t[1] for t in tree]; tx = [t[2] for t in tree]
            miny, maxy, minx, maxx = min(ty), max(ty), min(tx), max(tx)

            def h(y, x):
                dy = max(miny - y, 0, y - maxy); dx = max(minx - x, 0, x - maxx)
                return dy + dx
            start = [(0, sy, sx), (1, sy, sx)]
            pq = []
            best = {}
            for s in start:
                best[s] = 0
                heapq.heappush(pq, (h(s[1], s[2]), 0, s, None))
            parent = {}
            goal = None
            expanded = 0
            while pq:
                f, g, s, par = heapq.heappop(pq)
                if best.get(s, 1e18) < g:
                    continue
                if s in tree:
                    goal = s; parent[s] = par; break
                expanded += 1
                if expanded > max_nodes:
                    break
                l, y, x = s
                moves = [(l, y, x - 1, 1.0 if l == 0 else 1.5), (l, y, x + 1, 1.0 if l == 0 else 1.5),
                         (l, y - 1, x, 1.5 if l == 0 else 1.0), (l, y + 1, x, 1.5 if l == 0 else 1.0)]
                for (l2, y2, x2, c) in moves:
                    if not (0 <= y2 < ny and 0 <= x2 < nx):
                        continue
                    if blk[2 * l2][y2, x2] and (l2, y2, x2) not in tree:
                        continue
                    ng = g + c
                    t = (l2, y2, x2)
                    if ng < best.get(t, 1e18):
                        best[t] = ng; parent[t] = s
                        heapq.heappush(pq, (ng + h(y2, x2), ng, t, s))
                # via
                if not blk[2 * l + 1][y, x] and not blk[2 * (1 - l) + 1][y, x]:
                    t = (1 - l, y, x)
                    ng = g + via_cost
                    if ng < best.get(t, 1e18):
                        best[t] = ng; parent[t] = s
                        heapq.heappush(pq, (ng + h(y, x), ng, t, s))
            nodes_total += expanded
            if goal is None:
                ok = False
                failed.append((net, (ax, ay)))
                continue
            # backtrack
            path = []
            s = goal
            while s is not None:
                path.append(s); s = parent.get(s)
            path.reverse()
            rr = max(int(math.ceil((w / 2) / G)), 0)
            for i, s in enumerate(path):
                tree.add(s)
                stamp(s[0], s[1], s[2], rr, n)
                if i and path[i - 1][0] != s[0]:
                    vias.append((x0 + s[2] * G, y0 + s[1] * G, net))
                    for l in range(2):
                        stamp(l, s[1], s[2], int(math.ceil(0.45 / G)), n)
            # stamp pads' cells of this net so the tree extends on both layers
            for i in range(1, len(path)):
                a, b = path[i - 1], path[i]
                if a[0] == b[0]:
                    tracks.append((x0 + a[2] * G, y0 + a[1] * G, x0 + b[2] * G, y0 + b[1] * G, w,
                                   "F.Cu" if a[0] == 0 else "B.Cu", net))
            tree.add((0, sy, sx)); tree.add((1, sy, sx))
        if verbose:
            print(f"  routed {net}: {len(pads)} pads {'OK' if ok else 'FAIL'}")
    # stubs from true pad centres to their grid cells, plus merge collinear segments
    for p, pad, net, ax, ay in _abs_pads(board):
        if not net:
            continue
        cy, cx = cell(ax, ay)
        gx, gy = x0 + cx * G, y0 + cy * G
        if abs(gx - ax) > 1e-3 or abs(gy - ay) > 1e-3:
            for layer in ("F.Cu", "B.Cu"):
                pass
            tracks.append((ax, ay, gx, gy, cls(net)[1], "F.Cu", net))
            tracks.append((ax, ay, gx, gy, cls(net)[1], "B.Cu", net))
    tracks = _merge(tracks)
    return tracks, vias, failed


def _merge(tracks):
    """Merge consecutive collinear unit segments of the same net/layer/width."""
    out = []
    for t in tracks:
        if out:
            a = out[-1]
            if (a[4], a[5], a[6]) == (t[4], t[5], t[6]) and abs(a[2] - t[0]) < 1e-6 and abs(a[3] - t[1]) < 1e-6:
                dx1, dy1 = a[2] - a[0], a[3] - a[1]
                dx2, dy2 = t[2] - t[0], t[3] - t[1]
                if abs(dx1 * dy2 - dy1 * dx2) < 1e-6 and (dx1 * dx2 + dy1 * dy2) > 0:
                    out[-1] = (a[0], a[1], t[2], t[3], a[4], a[5], a[6]); continue
        out.append(t)
    return out
