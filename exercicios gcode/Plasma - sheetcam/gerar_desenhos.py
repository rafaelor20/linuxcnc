import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np

OUTPUT_DIR = r"C:\Users\Rafael\.gemini\antigravity\scratch\exercicios_cnc_plasma"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def draw_title_block(ax, title, ex_num, material="Aco Carbono SAE 1020", thickness="3.0 mm (1/8\")", kerf="1.2 mm"):
    """Desenha a legenda técnica padrão no rodapé da folha"""
    leg_x, leg_y, leg_w, leg_h = 170, 10, 115, 32
    
    rect = patches.Rectangle((leg_x, leg_y), leg_w, leg_h, edgecolor='#1E293B', facecolor='#F8FAFC', lw=1.2, zorder=10)
    ax.add_patch(rect)
    
    # Linhas internas
    ax.plot([leg_x, leg_x + leg_w], [leg_y + 20, leg_y + 20], color='#64748B', lw=0.8, zorder=11)
    ax.plot([leg_x, leg_x + leg_w], [leg_y + 10, leg_y + 10], color='#64748B', lw=0.8, zorder=11)
    ax.plot([leg_x + 55, leg_x + 55], [leg_y, leg_y + 20], color='#64748B', lw=0.8, zorder=11)
    
    # Textos da legenda
    ax.text(leg_x + 3, leg_y + 26, f"EXERCÍCIO {ex_num:02d}", fontsize=9, fontweight='bold', color='#2563EB', zorder=12)
    ax.text(leg_x + 3, leg_y + 21.5, title.upper(), fontsize=9.5, fontweight='heavy', color='#0F172A', zorder=12)
    
    ax.text(leg_x + 3, leg_y + 15, f"Material: {material}", fontsize=7.5, color='#334155', zorder=12)
    ax.text(leg_x + 3, leg_y + 11.5, f"Espessura Recomendada: {thickness}", fontsize=7.5, color='#334155', zorder=12)
    
    ax.text(leg_x + 3, leg_y + 5.5, f"Kerf Estimado: {kerf}", fontsize=7.5, color='#334155', zorder=12)
    ax.text(leg_x + 3, leg_y + 2, "Unidade: Milímetros (mm)", fontsize=7.5, color='#334155', zorder=12)
    
    ax.text(leg_x + 58, leg_y + 15, "Fluxo: Fusion -> SheetCAM -> LinuxCNC", fontsize=7, color='#475569', zorder=12)
    ax.text(leg_x + 58, leg_y + 11.5, "Tolerância Plasma: ±0.3 mm", fontsize=7, color='#475569', zorder=12)
    ax.text(leg_x + 58, leg_y + 5.5, "Projeção: 1º Diedro / Vista Superior", fontsize=7, color='#475569', zorder=12)
    ax.text(leg_x + 58, leg_y + 2, "Autor: Treinamento CNC Plasma", fontsize=7, color='#64748B', zorder=12)

def draw_sheet_border(ax):
    """Desenha a borda padrão de folha técnica A4 paisagem (297 x 210 mm)"""
    border = patches.Rectangle((5, 5), 287, 200, edgecolor='#0F172A', facecolor='none', lw=1.5, zorder=5)
    ax.add_patch(border)
    inner_border = patches.Rectangle((15, 8), 274, 194, edgecolor='#334155', facecolor='none', lw=0.8, zorder=5)
    ax.add_patch(inner_border)

def draw_dim_h(ax, x1, x2, y, text, offset=8):
    """Desenha cota horizontal com linhas de chamada e setas"""
    y_dim = y + offset
    ax.plot([x1, x1], [y, y_dim + (2 if offset > 0 else -2)], color='#64748B', lw=0.7, zorder=4)
    ax.plot([x2, x2], [y, y_dim + (2 if offset > 0 else -2)], color='#64748B', lw=0.7, zorder=4)
    ax.annotate('', xy=(x1, y_dim), xytext=(x2, y_dim),
                arrowprops=dict(arrowstyle='<->', color='#0F172A', lw=0.8), zorder=6)
    ax.text((x1 + x2)/2, y_dim + (1.2 if offset > 0 else -3.5), text,
            ha='center', va='bottom' if offset > 0 else 'top', fontsize=8, fontweight='bold', color='#0F172A',
            bbox=dict(boxstyle='square,pad=0.1', facecolor='white', edgecolor='none', alpha=0.9), zorder=7)

def draw_dim_v(ax, x, y1, y2, text, offset=8):
    """Desenha cota vertical com linhas de chamada e setas"""
    x_dim = x + offset
    ax.plot([x, x_dim + (2 if offset > 0 else -2)], [y1, y1], color='#64748B', lw=0.7, zorder=4)
    ax.plot([x, x_dim + (2 if offset > 0 else -2)], [y2, y2], color='#64748B', lw=0.7, zorder=4)
    ax.annotate('', xy=(x_dim, y1), xytext=(x_dim, y2),
                arrowprops=dict(arrowstyle='<->', color='#0F172A', lw=0.8), zorder=6)
    ax.text(x_dim + (1.5 if offset > 0 else -2), (y1 + y2)/2, text,
            ha='center', va='center', rotation=90, fontsize=8, fontweight='bold', color='#0F172A',
            bbox=dict(boxstyle='square,pad=0.1', facecolor='white', edgecolor='none', alpha=0.9), zorder=7)

def draw_centerlines(ax, xc, yc, r, ext=5):
    """Desenha linhas de centro traço-ponto para furos"""
    ax.plot([xc - r - ext, xc + r + ext], [yc, yc], color='#94A3B8', lw=0.7, linestyle='dashdot', zorder=3)
    ax.plot([xc, xc], [yc - r - ext, yc + r + ext], color='#94A3B8', lw=0.7, linestyle='dashdot', zorder=3)

def add_instructions_box(ax, x, y, w, h, title, steps):
    """Cria uma caixa com guia de processo para Fusion, SheetCAM e LinuxCNC"""
    rect = patches.Rectangle((x, y), w, h, edgecolor='#CBD5E1', facecolor='#F8FAFC', lw=1, zorder=5)
    ax.add_patch(rect)
    ax.text(x + 3, y + h - 5, title, fontsize=8.5, fontweight='bold', color='#0F172A', zorder=6)
    
    cur_y = y + h - 11
    for cat, items in steps.items():
        ax.text(x + 3, cur_y, f"• {cat}:", fontsize=7.5, fontweight='bold', color='#2563EB', zorder=6)
        cur_y -= 4
        for it in items:
            ax.text(x + 6, cur_y, f"- {it}", fontsize=7, color='#334155', zorder=6)
            cur_y -= 3.6
        cur_y -= 1.5

# EXERCÍCIO 1: BLOCO DE CALIBRAÇÃO E KERF
def make_ex1():
    fig, ax = plt.subplots(figsize=(11.69, 8.27), dpi=300)
    ax.set_xlim(0, 297)
    ax.set_ylim(0, 210)
    ax.set_aspect('equal')
    ax.axis('off')
    
    draw_sheet_border(ax)
    draw_title_block(ax, "Bloco de Calibração e Kerf", 1, thickness="3.0 mm", kerf="1.2 a 1.5 mm")
    
    ox, oy = 55, 55
    
    p_ext = patches.Rectangle((ox, oy), 100, 100, edgecolor='#0F172A', facecolor='#E2E8F0', lw=2, zorder=2)
    ax.add_patch(p_ext)
    
    qx, qy = ox + 15, oy + 30
    p_quad = patches.Rectangle((qx, qy), 40, 40, edgecolor='#0F172A', facecolor='white', lw=1.8, zorder=3)
    ax.add_patch(p_quad)
    
    cx, cy, cr = ox + 75, oy + 50, 10
    circle = patches.Circle((cx, cy), cr, edgecolor='#0F172A', facecolor='white', lw=1.8, zorder=3)
    ax.add_patch(circle)
    draw_centerlines(ax, cx, cy, cr)
    draw_centerlines(ax, qx + 20, qy + 20, 20)
    
    draw_dim_h(ax, ox, ox + 100, oy + 100, "100.0 mm", offset=10)
    draw_dim_v(ax, ox, oy, oy + 100, "100.0 mm", offset=-10)
    
    draw_dim_h(ax, qx, qx + 40, qy + 40, "40.0 mm", offset=6)
    draw_dim_v(ax, qx, qy, qy + 40, "40.0 mm", offset=-6)
    
    draw_dim_h(ax, ox, cx, oy, "75.0 mm", offset=-10)
    draw_dim_v(ax, ox + 100, oy, cy, "50.0 mm", offset=10)
    
    ax.annotate(r'$\varnothing$ 20.0 mm', xy=(cx + 7, cy + 7), xytext=(cx + 20, cy + 25),
                arrowprops=dict(arrowstyle='->', color='#0F172A', lw=0.9),
                fontsize=8, fontweight='bold', color='#0F172A', zorder=8)
    
    instructions = {
        "Autodesk Fusion": [
            "Criar esboço 100x100mm no plano XY.",
            "Desenhar furo 40x40mm e furo Ø20mm.",
            "Garantir restrições e cotas.",
            "Botão direito no Sketch -> 'Save As DXF'."
        ],
        "SheetCAM": [
            "Importar DXF em Milímetros.",
            "Operação 1: Inside Offset nos furos (Ø20 e 40x40).",
            "Operação 2: Outside Offset no contorno 100x100.",
            "Lead-in em arco de 3.0 mm (no retalho descartado).",
            "Pós-processar para LinuxCNC (ex: QtPlasmaC)."
        ],
        "LinuxCNC": [
            "Carregar .ngc e verificar limites dos eixos.",
            "Rodar Dry Run (Modo teste sem arco ligado).",
            "Após cortar a quente, medir o bloco com paquímetro.",
            "Se bloco externo < 100mm, aumentar Kerf no SheetCAM."
        ]
    }
    add_instructions_box(ax, 175, 45, 110, 155, "GUIA DE PROCESSO: EXERCÍCIO 01", instructions)
    return fig

# EXERCÍCIO 2: FLANGE CIRCULAR COM FURAÇÃO
def make_ex2():
    fig, ax = plt.subplots(figsize=(11.69, 8.27), dpi=300)
    ax.set_xlim(0, 297)
    ax.set_ylim(0, 210)
    ax.set_aspect('equal')
    ax.axis('off')
    
    draw_sheet_border(ax)
    draw_title_block(ax, "Flange Circular com Furação", 2, thickness="4.75 mm (3/16\")", kerf="1.3 mm")
    
    ox, oy = 95, 105
    r_ext = 60
    r_int = 20
    r_pcd = 40
    r_furo = 6
    
    disc = patches.Circle((ox, oy), r_ext, edgecolor='#0F172A', facecolor='#E2E8F0', lw=2, zorder=2)
    ax.add_patch(disc)
    
    center_hole = patches.Circle((ox, oy), r_int, edgecolor='#0F172A', facecolor='white', lw=1.8, zorder=3)
    ax.add_patch(center_hole)
    
    pcd_circ = patches.Circle((ox, oy), r_pcd, edgecolor='#94A3B8', facecolor='none', lw=0.8, linestyle='dashed', zorder=3)
    ax.add_patch(pcd_circ)
    
    draw_centerlines(ax, ox, oy, r_ext, ext=8)
    
    angles = [45, 135, 225, 315]
    for ang in angles:
        rad = np.radians(ang)
        hx = ox + r_pcd * np.cos(rad)
        hy = oy + r_pcd * np.sin(rad)
        h = patches.Circle((hx, hy), r_furo, edgecolor='#0F172A', facecolor='white', lw=1.5, zorder=4)
        ax.add_patch(h)
        draw_centerlines(ax, hx, hy, r_furo, ext=3)
    
    ax.annotate(r'$\varnothing$ 120.0 mm (Externo)', xy=(ox + r_ext * np.cos(np.radians(30)), oy + r_ext * np.sin(np.radians(30))),
                xytext=(ox + 68, oy + 45),
                arrowprops=dict(arrowstyle='->', color='#0F172A', lw=0.9),
                fontsize=8, fontweight='bold', color='#0F172A', zorder=8)
    
    ax.annotate(r'$\varnothing$ 40.0 mm (Centro)', xy=(ox - r_int * np.cos(np.radians(30)), oy - r_int * np.sin(np.radians(30))),
                xytext=(ox - 65, oy - 45),
                arrowprops=dict(arrowstyle='->', color='#0F172A', lw=0.9),
                fontsize=8, fontweight='bold', color='#0F172A', zorder=8)
    
    ax.annotate(r'PCD $\varnothing$ 80.0 mm', xy=(ox, oy + r_pcd),
                xytext=(ox - 25, oy + 55),
                arrowprops=dict(arrowstyle='->', color='#2563EB', lw=0.9),
                fontsize=8, fontweight='bold', color='#2563EB', zorder=8)
    
    h1_x = ox + r_pcd * np.cos(np.radians(45))
    h1_y = oy + r_pcd * np.sin(np.radians(45))
    ax.annotate(r'4x $\varnothing$ 12.0 mm', xy=(h1_x, h1_y),
                xytext=(h1_x + 12, h1_y + 12),
                arrowprops=dict(arrowstyle='->', color='#0F172A', lw=0.9),
                fontsize=8, fontweight='bold', color='#0F172A', zorder=8)

    instructions = {
        "Autodesk Fusion": [
            "Desenhar círculo de 120mm e furo central de 40mm.",
            "Criar círculo de construção Ø80mm.",
            "Inserir 1 furo de 12mm a 45°.",
            "Usar 'Circular Pattern' (4 cópias a 360°).",
            "Exportar esboço como DXF."
        ],
        "SheetCAM": [
            "Regra prática: Ø12mm >= 1.5x espessura (4.75mm).",
            "Configurar 'Path Rules': furos menores cortam a",
            "60% da velocidade nominal para manter conicidade reta.",
            "Lead-in em arco de 2.5 mm + Overburn de 1.0 mm",
            "(elimina o 'divot' de saída no fechamento do furo)."
        ],
        "LinuxCNC": [
            "Verificar anti-dive do THC durante a desaceleração",
            "(evita que a tocha mergulhe na chapa).",
            "Inspecionar a esfericidade dos furos após o corte."
        ]
    }
    add_instructions_box(ax, 175, 45, 110, 155, "GUIA DE PROCESSO: EXERCÍCIO 02", instructions)
    return fig

# EXERCÍCIO 3: MÃO FRANCESA REFORÇADA
def make_ex3():
    fig, ax = plt.subplots(figsize=(11.69, 8.27), dpi=300)
    ax.set_xlim(0, 297)
    ax.set_ylim(0, 210)
    ax.set_aspect('equal')
    ax.axis('off')
    
    draw_sheet_border(ax)
    draw_title_block(ax, "Mão Francesa Reforçada", 3, thickness="4.75 mm", kerf="1.3 mm")
    
    ox, oy = 40, 50
    w, h = 120, 120
    
    from matplotlib.path import Path
    verts = [
        (ox, oy),
        (ox + w, oy),
        (ox + w, oy + 25),
        (ox + 25, oy + h),
        (ox, oy + h),
        (ox, oy)
    ]
    codes = [Path.MOVETO, Path.LINETO, Path.LINETO, Path.LINETO, Path.LINETO, Path.CLOSEPOLY]
    path = Path(verts, codes)
    patch = patches.PathPatch(path, edgecolor='#0F172A', facecolor='#E2E8F0', lw=2, zorder=2)
    ax.add_patch(patch)
    
    sx, sy, sw, sh = ox + 10, oy + 45, 10, 30
    slot = patches.FancyBboxPatch((sx, sy), sw, sh, boxstyle="round,pad=0,rounding_size=5",
                                 edgecolor='#0F172A', facecolor='white', lw=1.6, zorder=3)
    ax.add_patch(slot)
    draw_centerlines(ax, sx + 5, sy + 5, 5, ext=2)
    draw_centerlines(ax, sx + 5, sy + sh - 5, 5, ext=2)
    
    f1_x, f1_y = ox + 45, oy + 12.5
    f2_x, f2_y = ox + 95, oy + 12.5
    rf = 4.5
    c1 = patches.Circle((f1_x, f1_y), rf, edgecolor='#0F172A', facecolor='white', lw=1.5, zorder=3)
    c2 = patches.Circle((f2_x, f2_y), rf, edgecolor='#0F172A', facecolor='white', lw=1.5, zorder=3)
    ax.add_patch(c1)
    ax.add_patch(c2)
    draw_centerlines(ax, f1_x, f1_y, rf, ext=3)
    draw_centerlines(ax, f2_x, f2_y, rf, ext=3)
    
    vverts = [
        (ox + 35, oy + 35),
        (ox + 85, oy + 35),
        (ox + 35, oy + 85),
        (ox + 35, oy + 35)
    ]
    vcodes = [Path.MOVETO, Path.LINETO, Path.LINETO, Path.CLOSEPOLY]
    vpath = Path(vverts, vcodes)
    vpatch = patches.PathPatch(vpath, edgecolor='#0F172A', facecolor='white', lw=1.6, zorder=3)
    ax.add_patch(vpatch)
    
    draw_dim_h(ax, ox, ox + w, oy, "120.0 mm", offset=-10)
    draw_dim_v(ax, ox, oy, oy + h, "120.0 mm", offset=-10)
    
    draw_dim_v(ax, sx + sw, sy, sy + sh, "30.0 mm", offset=6)
    draw_dim_h(ax, sx, sx + sw, sy, "10.0 mm", offset=-6)
    
    draw_dim_h(ax, ox, f1_x, oy, "45.0 mm", offset=-18)
    draw_dim_h(ax, f1_x, f2_x, oy, "50.0 mm", offset=-18)
    
    ax.annotate("Raios R3.0 mm nos cantos vivos", xy=(ox + w - 2, oy + 10), xytext=(ox + 65, oy - 28),
                arrowprops=dict(arrowstyle='->', color='#2563EB', lw=0.9),
                fontsize=7.5, fontweight='bold', color='#2563EB', zorder=8)
    
    ax.annotate("Alívio de peso interno", xy=(ox + 45, oy + 50), xytext=(ox + 60, oy + 80),
                arrowprops=dict(arrowstyle='->', color='#0F172A', lw=0.9),
                fontsize=7.5, color='#0F172A', zorder=8)

    instructions = {
        "Autodesk Fusion": [
            "Desenhar base e altura com 120 mm.",
            "Inserir arredondamentos (Fillet) R3.0 a R5.0 mm",
            "nas quinas externas para suavizar dinâmica dos eixos.",
            "Criar slot oblongo 10x30mm e alívio triangular.",
            "Exportar como DXF."
        ],
        "SheetCAM": [
            "Furo slot estreito: use Lead-in reduzido (2.0 mm)",
            "para não colidir a entrada na parede oposta.",
            "Ordem de corte: 1º Furos base, 2º Slot, 3º Alívio,",
            "4º Perímetro externo por último."
        ],
        "LinuxCNC": [
            "Notar a suavidade do movimento nos cantos raidados",
            "comparado a quinas secas (sem trancos e vibrações).",
            "Inspecionar o acabamento das quinas na peça cortada."
        ]
    }
    add_instructions_box(ax, 175, 45, 110, 155, "GUIA DE PROCESSO: EXERCÍCIO 03", instructions)
    return fig

# EXERCÍCIO 4: PLACA ARTÍSTICA / ESTÊNCIL
def make_ex4():
    fig, ax = plt.subplots(figsize=(11.69, 8.27), dpi=300)
    ax.set_xlim(0, 297)
    ax.set_ylim(0, 210)
    ax.set_aspect('equal')
    ax.axis('off')
    
    draw_sheet_border(ax)
    draw_title_block(ax, "Placa Artística / Estêncil com Pontes", 4, thickness="2.0 mm (Chapa 14)", kerf="1.1 mm")
    
    ox, oy = 35, 65
    w, h = 135, 80
    
    plate = patches.FancyBboxPatch((ox, oy), w, h, boxstyle="round,pad=0,rounding_size=5",
                                   edgecolor='#0F172A', facecolor='#E2E8F0', lw=2, zorder=2)
    ax.add_patch(plate)
    
    rf = 3
    c_pts = [(ox + 8, oy + 8), (ox + w - 8, oy + 8), (ox + 8, oy + h - 8), (ox + w - 8, oy + h - 8)]
    for cx, cy in c_pts:
        c = patches.Circle((cx, cy), rf, edgecolor='#0F172A', facecolor='white', lw=1.5, zorder=3)
        ax.add_patch(c)
        draw_centerlines(ax, cx, cy, rf, ext=2)
        
    text_box = patches.Rectangle((ox + 20, oy + 22), 95, 36, edgecolor='#94A3B8', facecolor='white', lw=1.2, linestyle='dashed', zorder=3)
    ax.add_patch(text_box)
    
    ax.text(ox + 67.5, oy + 40, "CNC", fontsize=38, fontweight='black', color='#0F172A',
            ha='center', va='center', family='sans-serif', zorder=4)
    
    ax.plot([ox + 42, ox + 42], [oy + 30, oy + 50], color='#E2E8F0', lw=5, zorder=5)
    ax.text(ox + 42, oy + 15, "Ponte 3.0mm", fontsize=7.5, fontweight='bold', color='#DC2626', ha='center', zorder=8)
    ax.annotate('', xy=(ox + 42, oy + 32), xytext=(ox + 42, oy + 20),
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=0.9), zorder=8)
    
    draw_dim_h(ax, ox, ox + w, oy + h, "135.0 mm", offset=8)
    draw_dim_v(ax, ox, oy, oy + h, "80.0 mm", offset=-8)
    draw_dim_h(ax, ox, ox + 8, oy, "8.0 mm", offset=-6)
    draw_dim_v(ax, ox, oy, oy + 8, "8.0 mm", offset=-6)
    
    ax.annotate(r'4x $\varnothing$ 6.0 mm (Fixação)', xy=(ox + 8, oy + h - 8), xytext=(ox + 15, oy + h + 15),
                arrowprops=dict(arrowstyle='->', color='#0F172A', lw=0.9),
                fontsize=8, fontweight='bold', color='#0F172A', zorder=8)

    instructions = {
        "Autodesk Fusion": [
            "Criar retângulo 135x80 mm com Fillet R5 nos cantos.",
            "Inserir texto 'CNC' com fonte tipo Stencil ou desenhar",
            "pontes (tabs) de 2.5 a 3.5 mm manualmente nas letras.",
            "Explodir texto ('Explode Text') para converter em vetores.",
            "Inspecionar perfis fechados e salvar como DXF."
        ],
        "SheetCAM": [
            "Verificar linhas brancas (fechadas) vs amarelas (abertas).",
            "Corrigir gaps de vetor na tolerância de importação.",
            "Como há muitas perfurações, ajustar Pierce Delay",
            "para economizar tempo e bico de plasma.",
            "Usar Lead-in curto (1.5 mm a 2.0 mm)."
        ],
        "LinuxCNC": [
            "Observar se o ciclo executa todos os detalhes internos",
            "sem interrupção e sem levantar o miolo das letras.",
            "Verificar se as pontes resistiram ao aquecimento."
        ]
    }
    add_instructions_box(ax, 175, 45, 110, 155, "GUIA DE PROCESSO: EXERCÍCIO 04", instructions)
    return fig

# EXERCÍCIO 5: FURAÇÃO MÚLTIPLA E MARCAÇÃO COM 2 CAMADAS
def make_ex5():
    fig, ax = plt.subplots(figsize=(11.69, 8.27), dpi=300)
    ax.set_xlim(0, 297)
    ax.set_ylim(0, 210)
    ax.set_aspect('equal')
    ax.axis('off')
    
    draw_sheet_border(ax)
    draw_title_block(ax, "Furação e Marcação com 2 Camadas", 5, thickness="3.0 mm", kerf="1.2 mm")
    
    ox, oy = 35, 60
    w, h = 130, 90
    
    plate = patches.Rectangle((ox, oy), w, h, edgecolor='#0F172A', facecolor='#E2E8F0', lw=2, zorder=2)
    ax.add_patch(plate)
    
    rf_lg = 5
    lg_pts = [(ox + 15, oy + 15), (ox + w - 15, oy + 15), (ox + 15, oy + h - 15), (ox + w - 15, oy + h - 15)]
    for cx, cy in lg_pts:
        c = patches.Circle((cx, cy), rf_lg, edgecolor='#0F172A', facecolor='white', lw=1.6, zorder=3)
        ax.add_patch(c)
        draw_centerlines(ax, cx, cy, rf_lg, ext=2)
        
    grid_x = [ox + 45, ox + 65, ox + 85]
    grid_y = [oy + 35, oy + 55]
    
    for gx in grid_x:
        for gy in grid_y:
            ax.plot(gx, gy, 'x', color='#DC2626', markersize=7, markeredgewidth=1.8, zorder=5)
            c_mark = patches.Circle((gx, gy), 1.5, edgecolor='#DC2626', facecolor='none', lw=1.0, linestyle='dotted', zorder=5)
            ax.add_patch(c_mark)
            
    draw_dim_h(ax, ox, ox + w, oy + h, "130.0 mm", offset=8)
    draw_dim_v(ax, ox, oy, oy + h, "90.0 mm", offset=-8)
    
    draw_dim_h(ax, ox + 45, ox + 65, oy + 55, "20.0 mm", offset=8)
    draw_dim_h(ax, ox + 65, ox + 85, oy + 55, "20.0 mm", offset=8)
    draw_dim_v(ax, ox + 85, oy + 35, oy + 55, "20.0 mm", offset=8)
    
    ax.annotate(r'4x $\varnothing$ 10.0 mm [Layer CORTE]', xy=(ox + 15, oy + h - 15), xytext=(ox + 15, oy + h + 15),
                arrowprops=dict(arrowstyle='->', color='#0F172A', lw=0.9),
                fontsize=8, fontweight='bold', color='#0F172A', zorder=8)
    
    ax.annotate(r'6x Marcação de Centro [Layer MARCACAO]' + '\n(Centro para broca Ø3.5mm em furadeira)',
                xy=(ox + 65, oy + 35), xytext=(ox + 35, oy + 12),
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=0.9),
                fontsize=7.5, fontweight='bold', color='#DC2626', zorder=8)

    instructions = {
        "Autodesk Fusion": [
            "Desenhar contorno 130x90 mm e furos de 10 mm.",
            "Criar segundo esboço com os 6 pontos centrais.",
            "Exportar cada esboço em arquivos DXF separados ou",
            "usar camadas DXF: 'Corte_Plasma' e 'Marcacao_Pontos'."
        ],
        "SheetCAM": [
            "Importar mantendo as camadas separadas.",
            "Operação 1 (Marcacao): operação 'Drilling' ou",
            "corte rápido com Pierce Delay = 0.05s (apenas 1 centelha).",
            "Operação 2 (Corte): furos Ø10 mm (Inside Offset).",
            "Operação 3 (Corte): perímetro externo (Outside Offset)."
        ],
        "LinuxCNC": [
            "Observar a execução prévia dos disparos rápidos de centro.",
            "Garante marcação precisa para furação posterior",
            "em furadeira de bancada sem necessidade de punção manual."
        ]
    }
    add_instructions_box(ax, 175, 45, 110, 155, "GUIA DE PROCESSO: EXERCÍCIO 05", instructions)
    return fig

# EXERCÍCIO 6: LINHA COMUM
def make_ex6():
    fig, ax = plt.subplots(figsize=(11.69, 8.27), dpi=300)
    ax.set_xlim(0, 297)
    ax.set_ylim(0, 210)
    ax.set_aspect('equal')
    ax.axis('off')
    
    draw_sheet_border(ax)
    draw_title_block(ax, "Corte com Linha Comum", 6, thickness="4.75 mm", kerf="1.3 mm")
    
    ox, oy = 35, 55
    w1, w2 = 60, 60
    h = 100
    
    p1 = patches.Rectangle((ox, oy), w1, h, edgecolor='#0F172A', facecolor='#E2E8F0', lw=1.8, zorder=2)
    ax.add_patch(p1)
    
    p2 = patches.Rectangle((ox + w1, oy), w2, h, edgecolor='#0F172A', facecolor='#CBD5E1', lw=1.8, zorder=2)
    ax.add_patch(p2)
    
    ax.plot([ox + w1, ox + w1], [oy, oy + h], color='#DC2626', lw=2.5, linestyle='solid', zorder=6)
    
    rf = 7
    c1 = patches.Circle((ox + 30, oy + 50), rf, edgecolor='#0F172A', facecolor='white', lw=1.6, zorder=3)
    c2 = patches.Circle((ox + w1 + 30, oy + 50), rf, edgecolor='#0F172A', facecolor='white', lw=1.6, zorder=3)
    ax.add_patch(c1)
    ax.add_patch(c2)
    draw_centerlines(ax, ox + 30, oy + 50, rf)
    draw_centerlines(ax, ox + w1 + 30, oy + 50, rf)
    
    draw_dim_h(ax, ox, ox + w1, oy + h, "60.0 mm", offset=8)
    draw_dim_h(ax, ox + w1, ox + w1 + w2, oy + h, "60.0 mm", offset=8)
    draw_dim_v(ax, ox, oy, oy + h, "100.0 mm", offset=-8)
    
    ax.annotate("Linha Comum Compartilhada (100mm)\n1º Corte da chapa: separa as peças",
                xy=(ox + w1, oy + 70), xytext=(ox + w1 + 15, oy + 75),
                arrowprops=dict(arrowstyle='->', color='#DC2626', lw=1.2),
                fontsize=8, fontweight='bold', color='#DC2626', zorder=8)
    
    ax.text(ox + 30, oy + 20, "PEÇA A", fontsize=10, fontweight='bold', color='#475569', ha='center', zorder=4)
    ax.text(ox + w1 + 30, oy + 20, "PEÇA B", fontsize=10, fontweight='bold', color='#475569', ha='center', zorder=4)

    instructions = {
        "Autodesk Fusion": [
            "Desenhar as duas peças unidas por uma única aresta.",
            "Não duplicar linhas no mesmo lugar (evita erro no corte).",
            "Linha central deve ser exportada em camada dedicada.",
            "Exportar como DXF limpo."
        ],
        "SheetCAM": [
            "Operação 1: Furos internos Ø14 mm (Inside Offset).",
            "Operação 2: Linha divisória comum (Sem offset / No Offset).",
            "Iniciar corte fora da chapa (Edge Start) se possível.",
            "Operação 3: Contorno externo das duas peças.",
            "Economia de 50% de perfurações na divisa e zero retalho."
        ],
        "LinuxCNC": [
            "Verificar se a tocha NÃO passa duas vezes pelo corte",
            "aberto (evita perda de arco e parada por 'Arc Lost')."
        ]
    }
    add_instructions_box(ax, 175, 45, 110, 155, "GUIA DE PROCESSO: EXERCÍCIO 06", instructions)
    return fig

def main():
    generators = [
        ("exercicio_01_bloco_calibracao.pdf", make_ex1),
        ("exercicio_02_flange_furacao.pdf", make_ex2),
        ("exercicio_03_mao_francesa.pdf", make_ex3),
        ("exercicio_04_placa_stencil.pdf", make_ex4),
        ("exercicio_05_chapa_marcacao_furos.pdf", make_ex5),
        ("exercicio_06_linha_comum.pdf", make_ex6)
    ]
    
    for filename, gen_fn in generators:
        filepath = os.path.join(OUTPUT_DIR, filename)
        fig = gen_fn()
        fig.savefig(filepath, format='pdf', bbox_inches='tight')
        plt.close(fig)
        print(f"[OK] Gerado: {filepath}")
        
    booklet_path = os.path.join(OUTPUT_DIR, "caderno_completo_exercicios_cnc_plasma.pdf")
    with PdfPages(booklet_path) as pdf:
        for filename, gen_fn in generators:
            fig = gen_fn()
            pdf.savefig(fig, bbox_inches='tight')
            plt.close(fig)
    print(f"[OK] Caderno consolidado gerado: {booklet_path}")

if __name__ == "__main__":
    main()
