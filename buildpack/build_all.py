import sys; sys.path.insert(0,'.')
from matplotlib.backends.backend_pdf import PdfPages
from pages_common import plt
import p_steel, p_cover, p_overview, p_frame, p_corner, p_ybrk, p_gantry, p_beam, p_back, p_xz, p_tables
pages = [p_cover.page_cover, p_overview.page_overview, p_frame.page_frame, p_corner.page_corner, p_ybrk.page_ybrk,
         p_gantry.page_upright, p_beam.page_outrig, p_back.page_back, p_xz.page_carriage, p_xz.page_z,
         p_tables.page_cut, p_tables.page_shop, p_tables.page_fast, p_tables.page_assembly, p_steel.page_steel, p_steel.page_drive]
p_cover.CONTENTS = ['1  Cover and key specs', '2  Overview of assemblies', '3  Frame tubes', '4  Bolted frame corners',
 '5  Combined Y corner angles', '6  Gantry A uprights', '7  Outriggers and beam', '8  Backing strips and plates',
 '9  X carriage angles and sleeves', '10  Z slide B, strap, laser', '11  Cut list', '12  Shopping list', '13  Fastener schedule', '14  Assembly order','15  Steel thickness calculations','16  Assembly and drive check']
out = sys.argv[1]
with PdfPages(out) as pdf:
    for i, fn in enumerate(pages):
        f = fn(i+1, len(pages)); pdf.savefig(f); plt.close(f)
print('pages', len(pages))
