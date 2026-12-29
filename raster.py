"""Simple orthographic z-buffer rasterizer (numpy) for clean preview renders."""
import numpy as np

def camera_basis(elev, azim):
    e, a = np.radians(elev), np.radians(azim)
    # view direction from camera to scene
    f = -np.array([np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)])
    up = np.array([0, 0, 1.0])
    r = np.cross(f, up); r /= np.linalg.norm(r)
    u = np.cross(r, f); u /= np.linalg.norm(u)
    return r, u, f

def render_ortho(parts, elev=25, azim=-55, width=2400, margin=0.06, bg=(255, 255, 255), light=(0.35, -0.55, 0.75),
                 basis=None, edges=True, bounds=None):
    r, u, f = basis if basis is not None else camera_basis(elev, azim)
    L = np.array(light, float); L /= np.linalg.norm(L)
    tris_all, cols_all = [], []
    for p in parts:
        m = p["mesh"]
        T = m.triangles
        n = m.face_normals
        base = np.array(p["color"][:3], float) / 255.0
        alpha = (p["color"][3] / 255.0) if len(p["color"]) > 3 else 1.0
        # two-sided lighting
        it = 0.42 + 0.58 * np.abs(n @ L) * 0.6 + 0.4 * np.clip(-(n @ f), 0, 1)
        it = np.clip(it, 0, 1)
        col = np.clip(base[None, :] * it[:, None], 0, 1)
        P = np.stack([T @ r, T @ u, T @ f], axis=-1)
        tris_all.append(P)
        cols_all.append(np.c_[col, np.full(len(col), alpha)])
    P = np.concatenate(tris_all); C = np.concatenate(cols_all)
    if bounds is None:
        mn = P[:, :, :2].reshape(-1, 2).min(0); mx = P[:, :, :2].reshape(-1, 2).max(0)
    else:
        mn, mx = bounds
    span = mx - mn
    scale = width * (1 - 2 * margin) / span[0]
    height = int(np.ceil(span[1] * scale + 2 * margin * width))
    img = np.zeros((height, width, 3), float); img[:] = np.array(bg) / 255.0
    zbuf = np.full((height, width), np.inf)
    ox = margin * width - mn[0] * scale
    oy = height - margin * width + mn[1] * scale
    sx = P[:, :, 0] * scale + ox
    sy = oy - P[:, :, 1] * scale
    sz = P[:, :, 2]
    order = np.argsort(-C[:, 3])  # opaque first
    for i in order:
        x0, x1, x2 = sx[i]; y0, y1, y2 = sy[i]
        minx = max(int(np.floor(min(x0, x1, x2))), 0); maxx = min(int(np.ceil(max(x0, x1, x2))), width - 1)
        miny = max(int(np.floor(min(y0, y1, y2))), 0); maxy = min(int(np.ceil(max(y0, y1, y2))), height - 1)
        if minx > maxx or miny > maxy:
            continue
        det = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if abs(det) < 1e-9:
            continue
        xs = np.arange(minx, maxx + 1) + 0.5; ys = np.arange(miny, maxy + 1) + 0.5
        gx, gy = np.meshgrid(xs, ys)
        w0 = ((y1 - y2) * (gx - x2) + (x2 - x1) * (gy - y2)) / det
        w1 = ((y2 - y0) * (gx - x2) + (x0 - x2) * (gy - y2)) / det
        w2 = 1 - w0 - w1
        inside = (w0 >= -1e-6) & (w1 >= -1e-6) & (w2 >= -1e-6)
        if not inside.any():
            continue
        z = w0 * sz[i, 0] + w1 * sz[i, 1] + w2 * sz[i, 2]
        zb = zbuf[miny:maxy + 1, minx:maxx + 1]
        upd = inside & (z < zb - 1e-6)
        if not upd.any():
            continue
        px = img[miny:maxy + 1, minx:maxx + 1]
        a = C[i, 3]
        px[upd] = px[upd] * (1 - a) + C[i, :3] * a
        if a >= 0.999:
            zb[upd] = z[upd]
    if edges:
        # darken depth discontinuities for crisp edges
        z = zbuf.copy()
        z[~np.isfinite(z)] = np.nan
        edge = np.zeros_like(z, dtype=bool)
        for dx, dy in ((1, 0), (0, 1)):
            a = np.roll(z, (dy, dx), axis=(0, 1))
            d = np.abs(a - z)
            fin = np.isfinite(z) & np.isfinite(a)
            edge |= fin & (d > 6.0)
            edge |= np.isfinite(z) != np.isfinite(a)
        img[edge] *= 0.55
    proj = dict(r=r, u=u, f=f, scale=scale, ox=ox, oy=oy, width=width, height=height)
    return (np.clip(img, 0, 1) * 255).astype(np.uint8), proj

def project_point(pt, proj):
    pt = np.asarray(pt, float)
    x = pt @ proj["r"] * proj["scale"] + proj["ox"]
    y = proj["oy"] - pt @ proj["u"] * proj["scale"]
    return x, y
