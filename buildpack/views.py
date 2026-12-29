import sys; sys.path.insert(0,'..'); sys.path.insert(0,'.')
from dlib import *
from raster import render_ortho, project_point, camera_basis

def render(names_or_parts, elev=26, azim=-125, width=1400, crop=True, colors=None):
    parts=[]
    for p in names_or_parts:
        if isinstance(p, str): p = PM[p]
        if colors and p['name'] in colors:
            p = dict(p); p['color'] = colors[p['name']]
        parts.append(p)
    img, proj = render_ortho(parts, elev=elev, azim=azim, width=width, margin=0.03)
    if crop:
        mask = (img < 250).any(2)
        ys, xs = np.where(mask)
        pad = 8
        y0, y1 = max(ys.min()-pad, 0), min(ys.max()+pad, img.shape[0])
        x0, x1 = max(xs.min()-pad, 0), min(xs.max()+pad, img.shape[1])
        img = img[y0:y1, x0:x1]
        proj = dict(proj); proj['ox'] -= x0; proj['oy'] -= y0
        proj['width'] = img.shape[1]; proj['height'] = img.shape[0]
    return img, proj

def show_img(ax, img, proj):
    ax.imshow(img, interpolation='lanczos')
    ax.set_xlim(0, img.shape[1]); ax.set_ylim(img.shape[0], 0)
    ax.axis('off')
    def P(pt):
        return project_point(pt, proj)
    return P

def moved(name, d):
    p = dict(PM[name]); m = p['mesh'].copy(); m.apply_translation(d); p['mesh'] = m
    return p
