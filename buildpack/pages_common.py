import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

A4L = (11.6929, 8.2677)
NAVY = '#16243d'
TOTAL = 0  # set later

def new_page(title, subtitle='', num=0, total=0):
    fig = plt.figure(figsize=A4L)
    fig.patch.set_facecolor('white')
    # header band
    hd = fig.add_axes([0, 0.935, 1, 0.065]); hd.axis('off')
    hd.add_patch(plt.Rectangle((0, 0), 1, 1, color=NAVY, transform=hd.transAxes))
    hd.text(0.018, 0.62, title, color='white', fontsize=14, fontweight='bold', va='center', transform=hd.transAxes)
    if subtitle:
        hd.text(0.018, 0.22, subtitle, color='#c9d4e8', fontsize=8.5, va='center', transform=hd.transAxes)
    hd.text(0.982, 0.5, 'CNC router v6.0 · gantry A', color='#c9d4e8', fontsize=8.5, va='center', ha='right', transform=hd.transAxes)
    ft = fig.add_axes([0, 0, 1, 0.03]); ft.axis('off')
    ft.plot([0.018, 0.982], [0.9, 0.9], color='#999', lw=0.5, transform=ft.transAxes)
    ft.text(0.018, 0.35, 'Open-bottom sit-on-top CNC router · v6.0 bolted rebuild, gantry option A · all dimensions in mm · generated from build_model.py', fontsize=6.5, color='#555', va='center', transform=ft.transAxes)
    ft.text(0.982, 0.35, f'Page {num} of {total}', fontsize=7, color='#333', va='center', ha='right', transform=ft.transAxes)
    return fig

def panel(fig, rect):
    ax = fig.add_axes(rect)
    return ax

def text_block(fig, rect, lines, fs=8, title=None, fc='#f4f6f9', ec='#c5ccd6'):
    ax = fig.add_axes(rect); ax.axis('off')
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, fc=fc, ec=ec, lw=0.6, transform=ax.transAxes))
    y = 0.96
    if title:
        ax.text(0.025, y, title, fontsize=fs+1.5, fontweight='bold', va='top', transform=ax.transAxes, color=NAVY)
        y -= 0.075
    for ln in lines:
        bold = ln.startswith('**')
        t = ln.strip('*')
        ax.text(0.025, y, t, fontsize=fs, va='top', transform=ax.transAxes, fontweight='bold' if bold else 'normal', wrap=False)
        y -= 0.052 if fs <= 8 else 0.06
    return ax
