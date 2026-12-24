import bpy, bmesh, math, random, sys
from mathutils import Vector
W, H, SPP, OUT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = sc.collection

def lin(h):
    h = h.lstrip('#'); v = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(c/12.92 if c <= .04045 else ((c+.055)/1.055)**2.4 for c in v) + (1,)

MATS = {}
def mat(name, color='#ffffff', rough=.5, metal=0, trans=0, emit=0, ior=1.45, coat=0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = lin(color)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Transmission Weight'].default_value = trans
    b.inputs['IOR'].default_value = ior
    b.inputs['Coat Weight'].default_value = coat
    if emit:
        b.inputs['Emission Color'].default_value = lin(color)
        b.inputs['Emission Strength'].default_value = emit
    MATS[name] = m
    return m

def add(me, name, m, loc=(0, 0, 0), rot=0, smooth=False):
    o = bpy.data.objects.new(name, me); col.objects.link(o)
    o.location = loc; o.rotation_euler = (0, 0, rot)
    if m: me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth = True
    return o

def box(x, y, z, w, d, h, m, bev=.012, parent=None):
    """x,y centre, z bottom"""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((v.co.x*w, v.co.y*d, v.co.z*h))
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:], offset=min(bev, .45*min(w, d, h)), segments=2, affect='EDGES', profile=.7)
    me = bpy.data.meshes.new('box'); bm.to_mesh(me); bm.free()
    o = add(me, 'box', m, (x, y, z+h/2), smooth=False)
    if parent: o.parent = parent
    return o

def lathe(profile, m, loc=(0, 0, 0), seg=32, sy=1, parent=None):
    vs, fs = [], []
    for r, z in profile:
        for i in range(seg):
            a = 2*math.pi*i/seg; vs.append((r*math.cos(a), r*math.sin(a)*sy, z))
    n = len(profile)
    for j in range(n-1):
        for i in range(seg):
            k = (i+1) % seg
            fs.append((j*seg+i, j*seg+k, (j+1)*seg+k, (j+1)*seg+i))
    fs.append(tuple(reversed(range(seg)))); fs.append(tuple(range((n-1)*seg, n*seg)))
    me = bpy.data.meshes.new('lathe'); me.from_pydata(vs, [], fs); me.update()
    o = add(me, 'lathe', m, loc, smooth=True)
    if parent: o.parent = parent
    return o

def tube(pts, r, m, parent=None, radii=None):
    c = bpy.data.curves.new('tube', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; c.use_fill_caps = True
    s = c.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1)
    for i, p in enumerate(pts):
        bp = s.bezier_points[i]; bp.co = p; bp.handle_left_type = bp.handle_right_type = 'AUTO'
        bp.radius = radii[i] if radii else 1
    o = bpy.data.objects.new('tube', c); col.objects.link(o); c.materials.append(m)
    if parent: o.parent = parent
    return o

def ball(loc, s, m, parent=None, cut=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=1)
    if cut: bmesh.ops.delete(bm, geom=[v for v in bm.verts if cut(v.co)], context='VERTS')
    for v in bm.verts: v.co = Vector((v.co.x*s[0], v.co.y*s[1], v.co.z*s[2]))
    me = bpy.data.meshes.new('ball'); bm.to_mesh(me); bm.free()
    o = add(me, 'ball', m, loc, smooth=True)
    if parent: o.parent = parent
    return o

# ---------- materials
wood = mat('wood', '#c9ccce', .42, coat=.15)
red = mat('red', '#c4202b', .5)
slate = mat('slate', '#8b969f', .7)
floor = mat('floor', '#8d9296', .13, coat=.5)
nt = floor.node_tree; b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 120
rp = nt.nodes.new('ShaderNodeValToRGB'); rp.color_ramp.elements[0].color = lin('#8f9498'); rp.color_ramp.elements[1].color = lin('#bcc0c2')
nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(vo.outputs['Color'], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs['Base Color'])

black = mat('top', '#1b1e22', .25, coat=.4)
steel = mat('steel', '#c3c9ce', .28, 1)
brass = mat('brass', '#d9a441', .25, 1)
wall = mat('wall', '#e6e2d6', .8)
band = mat('band', '#2f7f79', .55)
white = mat('white', '#f3f3f0', .5)
glass = mat('glass', '#f4fdff', .02, trans=1, ior=1.3)
dark = mat('dark', '#30363c', .5)
frame = mat('frame', '#54616b', .4, .4)

# ---------- room  x -6..6, y 0 (door) .. 15 (front)
HGT = 3.7
FR = 17.0
box(0, 8, -.1, 12.4, 19, .1, floor, 0)
for s in (-1, 1):
    box(s*6.1, 8, 0, .2, 19, HGT, slate, 0)
    box(s*5.95, 8, 3.22, .12, 19, .48, red, 0)
    box(s*5.98, 8, 0, .05, 19, .12, dark, 0)
box(0, FR+.1, 0, 12.4, .2, HGT, slate, 0); box(0, FR-.05, 3.4, 12, .12, .3, red, 0)
box(0, 8, HGT, 12.4, 19, .1, mat('ceil', '#eef0f0', .9), 0)
for i in range(12): box(0, i*1.5, HGT-.02, 12, .035, .03, white, 0)
for i in range(-4, 5): box(i*1.5, 8, HGT-.02, .035, 19, .03, white, 0)
panel = mat('panel', '#f6faff', .5, emit=5)
def area(loc, sx, sy, e, c, rot=(0, 0, 0)):
    l = bpy.data.lights.new('a', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.energy = e; l.color = lin(c)[:3]
    o = bpy.data.objects.new('a', l); col.objects.link(o); o.location = loc; o.rotation_euler = rot; return o
for y in (2.0, 4.4, 6.3, 9.6, 11.8, 14.6):
    for x in (-3.3, 3.3):
        box(x, y, 3.12, 3.5, .16, .1, white, .01); box(x, y, 3.105, 3.4, .11, .02, panel, 0); area((x, y, 3.09), 3.4, .12, 105, '#fbf8f2'); area((x, y, 3.26), 3.4, .5, 34, '#ffffff', (math.pi, 0, 0))
        for q in (-1.5, 1.5): tube([(x+q, y, 3.2), (x+q, y, HGT)], .006, steel)
def text(t_, loc, size, m, rot, al='CENTER'):
    t = bpy.data.curves.new('t', 'FONT'); t.body = t_; t.size = size; t.align_x = al; t.align_y = 'CENTER'; t.materials.append(m)
    o = bpy.data.objects.new('t', t); col.objects.link(o); o.location = loc; o.rotation_euler = rot
def screen(s, y, title, lines, c):
    box(s*5.93, y, 1.72, .07, 1.75, 1.02, mat('bez', '#0c0e10', .3), .012); box(s*5.888, y, 1.77, .012, 1.65, .92, mat('scr'+c, c, .3, emit=.55), 0)
    wt = mat('wtx', '#ffffff', .5, emit=1.6); rt = (math.pi/2, 0, -s*math.pi/2)
    text(title, (s*5.875, y, 2.52), .15, wt, rt)
    for i, l in enumerate(lines): text(l, (s*5.875, y, 2.28-i*.16), .092, wt, rt)

# ---------- glassware
LIQ = ['#ff4f9a', '#27b4ff', '#4fe07a', '#ffae2b', '#9a5bff', '#ff5a3c']
def liquid(i): return mat('liq%d' % (i % 6), LIQ[i % 6], .08, trans=.35, emit=.28)
def flask(x, y, z, i, s=1.35):
    p = [(.05, 0), (.052, .006), (.018, .085), (.016, .125), (.02, .13)]
    lathe([(r*s, h*s) for r, h in p], glass, (x, y, z)); lathe([(.046*s, .005*s), (.047*s, .009*s), (.030*s, .052*s)], liquid(i), (x, y, z))
def beaker(x, y, z, i, s=1.35, fill=.55):
    lathe([(.04*s, 0), (.042*s, .005*s), (.042*s, .1*s), (.045*s, .104*s)], glass, (x, y, z)); lathe([(.037*s, .005*s), (.037*s, .1*s*fill)], liquid(i), (x, y, z))
def cyl(x, y, z, i, s=1.3):
    lathe([(.045*s, 0), (.045*s, .012*s), (.017*s, .014*s), (.017*s, .24*s), (.021*s, .245*s)], glass, (x, y, z)); lathe([(.014*s, .016*s), (.014*s, .15*s)], liquid(i), (x, y, z))
def buret(x, y, z, i):
    box(x, y, z, .2, .13, .02, dark, .005); tube([(x-.06, y, z), (x-.06, y, z+.78)], .008, steel)
    tube([(x-.06, y, z+.55), (x+.05, y, z+.55)], .009, steel)
    lathe([(.004, .25), (.013, .29), (.013, .8)], glass, (x+.05, y, z)); lathe([(.010, .3), (.010, .68)], liquid(i), (x+.05, y, z)); flask(x+.05, y, z+.02, i, 1.15)
fl1 = mat('flame', '#2f8bff', .5, emit=9); fl2 = mat('flame2', '#bfe6ff', .5, emit=16)
def burner(x, y, z):
    lathe([(.055, 0), (.055, .015), (.015, .03), (.015, .15), (.019, .155)], steel, (x, y, z))
    lathe([(.012, .155), (.021, .19), (.012, .25), (.001, .30)], fl1, (x, y, z)); lathe([(.007, .156), (.010, .175), (.001, .215)], fl2, (x, y, z))
    l = bpy.data.lights.new('f', 'POINT'); l.energy = 3; l.color = (.35, .6, 1); l.shadow_soft_size = .05
    o = bpy.data.objects.new('f', l); col.objects.link(o); o.location = (x, y, z+.33)
    tube([(x, y, z+.02), (x+.12, y+.08, z+.012), (x+.24, y+.02, z+.02)], .008, mat('hose', '#c9502e', .6))

# ---------- lab tables
TL = 4.7; TD = 1.05; TH = .93
def table(side, y, k):
    cx = side*(1.25+TL/2)
    box(cx, y, .1, TL-.08, TD-.14, TH-.16, wood, .01); box(cx, y, 0, TL-.2, TD-.26, .1, dark, 0)
    box(cx, y, TH-.06, TL, TD, .06, black, .014)
    n = 5; w = (TL-.2)/n
    for f in (-1, 1):
        yy = y+f*(TD/2-.065)
        for i in range(n):
            xx = cx-TL/2+.1+w*(i+.5)
            hd = lambda px, z: tube([(px-.07, yy+f*.02, z), (px-.06, yy+f*.045, z), (px+.06, yy+f*.045, z), (px+.07, yy+f*.02, z)], .006, steel)
            if i in (0, 1, 3):
                for h_ in (-1, 1):
                    px = xx+h_*w/4
                    for q in range(4):
                        z = .13+q*.186; box(px, yy, z, w/2-.022, .025, .17, wood, .006); hd(px, z+.075)
                        box(px, yy+f*.014, z+.115, .12, .006, .035, white, 0); box(px+.13, yy+f*.028, z+.085, .032, .02, .034, brass, .004)
            else:
                for h_ in (-1, 1): box(xx+h_*w/4, yy, .13, w/2-.022, .025, .728, wood, .006); tube([(xx+h_*.05, yy+f*.02, .5), (xx+h_*.05, yy+f*.045, .51), (xx+h_*.05, yy+f*.045, .63), (xx+h_*.05, yy+f*.02, .64)], .006, steel)
    # aisle end panel
    ex = side*1.25
    box(ex+side*.03, y, .14, .03, TD-.3, .68, wood, .008)
    # sink at the wall end
    sx = side*5.35
    box(sx, y, TH-.004, .62, .5, .012, steel, .004); box(sx, y, TH+.004, .53, .41, .008, mat('basin', '#4a5157', .4, .8), 0)
    tube([(sx+side*.24, y, TH), (sx+side*.24, y, TH+.32), (sx+side*.12, y, TH+.42), (sx, y, TH+.34), (sx, y, TH+.27)], .014, steel)
    # gas valves in the middle
    gx = cx
    lathe([(.04, 0), (.04, .02), (.022, .03), (.022, .1), (.012, .115)], brass, (gx, y, TH))
    for f in (-1, 1): tube([(gx, y, TH+.075), (gx, y+f*.06, TH+.075), (gx, y+f*.12, TH+.06)], .009, brass); box(gx, y+f*.05, TH+.085, .012, .05, .022, mat('knob', '#f2d21c', .4), .004)
    for t_ in (.9, 3.75):
        px = side*(1.25+t_); box(px, y, TH, .17, .15, .2, steel, .012)
        for f in (-1, 1): box(px, y+f*.077, TH+.05, .1, .008, .11, mat('blk', '#111315', .4), .003)
    r = random.Random(k*7+3)
    X = lambda t: side*(1.25+t)
    f = -1
    buret(X(.55), y+.1, TH, k); beaker(X(1.02), y-.26, TH, k+1); flask(X(1.2), y+.2, TH, k+2)
    burner(X(1.65), y-.12, TH); cyl(X(2.0), y+.24, TH, k+3)
    flask(X(2.85), y-.2, TH, k+4, 1.6); beaker(X(3.1), y+.18, TH, k+5, 1.5); buret(X(3.45), y-.02, TH, k+3)
    # notebook
    nb = box(X(.62), y-.3, TH, .3, .21, .014, mat('nb%d' % (k % 3), ['#2c6fb5', '#c8402f', '#2f8f5b'][k % 3], .6), .003); nb.rotation_euler.z = r.uniform(-.3, .3)
    pg = box(X(2.4), y-.28, TH, .38, .26, .008, mat('page', '#fbf7ea', .7), .002); pg.rotation_euler.z = r.uniform(-.2, .2)
ROWS = [2.9, 5.25, 10.75, 13.1]
k = 0
for y in ROWS:
    for s in (-1, 1): table(s, y, k); k += 1

# ---------- front: teacher bench, periodic table, hood
box(0, 15.35, 0, 2.7, .75, .9, wood, .01); box(0, 15.35, .9, 2.86, .88, .06, black, .014)
flask(-.9, 15.3, .96, 1, 2.2); flask(-.55, 15.4, .96, 3, 1.7); beaker(.85, 15.3, .96, 4, 2.0); cyl(.55, 15.4, .96, 0, 1.6)
SYM = "H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og".split()
def pos(n):
    if n == 1: return 1, 1
    if n == 2: return 18, 1
    for start, per in ((3, 2), (11, 3)):
        if start <= n < start+8: g = n-start+1; return (g if g <= 2 else g+10), per
    for start, per in ((19, 4), (37, 5)):
        if start <= n < start+18: return n-start+1, per
    for start, per, row in ((55, 6, 8.4), (87, 7, 9.4)):
        if start <= n < start+32:
            q = n-start
            if q < 2: return q+1, per
            if q < 17: return q-2+3, row
            return q-17+4, per
def ecol(n, g, p):
    if p > 7: return '#f29ac0' if p < 9 else '#c89bea'
    if n == 1: return '#62c46b'
    if g == 1: return '#f0604d'
    if g == 2: return '#f7a23b'
    if g == 18: return '#8b7bea'
    if g == 17: return '#38b6d8'
    if g <= 12: return '#f5d04c'
    if n in (5, 14, 32, 33, 51, 52): return '#4fc0a0'
    if n in (6, 7, 8, 15, 16, 34): return '#62c46b'
    return '#9db4c4'
ink = mat('ink', '#1d2227', .6)
cw = .295; ox = -9*cw; top = 3.22
box(0, 16.93, 1.36-.02, 18*cw+.24, .05, 1.96, mat('ptback', '#20303a', .5), .02)
ch = .186
for n, s in enumerate(SYM, 1):
    g, p = pos(n); c = ecol(n, g, p)
    x = ox+(g-.5)*cw; z = top-p*ch+.02
    box(x, 16.895, z, cw-.02, .02, ch-.016, mat('e'+c, c, .5, emit=.35), .004)
    t = bpy.data.curves.new('t', 'FONT'); t.body = s; t.size = .125; t.align_x = 'CENTER'; t.align_y = 'CENTER'; t.materials.append(ink)
    o = bpy.data.objects.new('t', t); col.objects.link(o); o.location = (x, 16.882, z+ch/2-.01); o.rotation_euler = (math.pi/2, 0, 0)

def hood2(cx, y, w, d=1.35):
    hb = mat('hoodb', '#8b949b', .4)
    box(cx, y, .08, w, d-.1, .78, wood, .01); box(cx, y, 0, w-.1, d-.2, .1, dark, 0); box(cx, y, .86, w+.06, d+.06, .06, black, .012)
    for s in (-1, 0, 1):
        for t in (-1, 1): box(cx+s*(w/2-.05), y+t*(d/2-.05), .92, .1, .1, 1.42, hb, .01)
    gl = mat('sash', '#e6fbff', .01, trans=1, ior=1.03)
    for s in (-1, 1): box(cx+s*(w/2-.05), y, .95, .012, d-.2, 1.36, gl, 0)
    for t in (-1, 1):
        yy = y+t*(d/2-.03)
        box(cx, yy, 1.42, w-.12, .012, .9, gl, 0); box(cx, yy+t*.012, 1.39, w-.12, .045, .05, steel, .008)
        for h_ in (-1, 1): box(cx+h_*w/4, yy+t*.045, 1.4, .3, .02, .03, dark, .004)
        for i in range(4): box(cx-w/2+w*(i+.5)/4, y+t*(d/2-.04), .12, w/4-.03, .025, .7, wood, .006); tube([(cx-w/2+w*(i+.5)/4+(.18 if i%2==0 else -.18), y+t*(d/2-.02), .5), (cx-w/2+w*(i+.5)/4+(.18 if i%2==0 else -.18), y+t*(d/2+.012), .58), (cx-w/2+w*(i+.5)/4+(.18 if i%2==0 else -.18), y+t*(d/2-.02), .66)], .007, steel)
        box(cx+w/2-.3, y+t*(d/2+.004), 2.5, .24, .02, .1, mat('hled', '#3be08a', .4, emit=1.5), .004)
        text('FUME HOOD', (cx-.2, y+t*(d/2+.012), 2.56), .13, white, (math.pi/2, 0, 0 if t < 0 else math.pi))
    box(cx, y, 2.34, w, d, .44, hb, .012); box(cx, y, 2.78, w-.3, d-.3, HGT-2.78, slate, .01); box(cx, y, 2.78, w+.02, d+.02, .07, red, .006)
    area((cx, y, 2.32), w-.4, .7, 85, '#e4f8ff')
    flask(cx-1.0, y-.1, .92, 2, 2.4); flask(cx+.4, y+.05, .97, 0, 2.6); box(cx+.4, y+.05, .92, .28, .28, .05, dark, .01); beaker(cx+1.0, y-.15, .92, 3, 2.0); beaker(cx-.5, y+.2, .92, 1, 1.8); buret(cx-.15, y-.05, .92, 4)
for s in (-1, 1): hood2(s*3.45, 8.0, 3.6)
# right front: tall glass cabinet
def cabinet(cx, cy, w, along_x, z0=0, h=2.3, face=-1, seed=0):
    r = random.Random(seed); D = .42
    e = bpy.data.objects.new('cab', None); col.objects.link(e)
    box(0, .19, z0, w, .04, h, wood, 0, e)
    for s in (-1, 1): box(s*(w/2-.02), 0, z0, .04, D, h, wood, .006, e)
    ns = max(2, int(h/.42))
    for i in range(ns+1): box(0, 0, z0+i*(h-.04)/ns, w, D, .035, wood, .004, e)
    for i in range(ns):
        z = z0+i*(h-.04)/ns+.035; x = -w/2+.13
        while x < w/2-.1:
            q = r.random()
            if q < .4: hh = r.uniform(.14, .24); c = r.choice(LIQ); lathe([(.045, 0), (.045, hh*.7), (.02, hh*.85), (.02, hh)], mat('bot'+c, c, .15, coat=.5), (x, -.02, z), 20, parent=e); box(x, -.066, z+hh*.18, .06, .004, hh*.32, white, 0, e)
            elif q < .75: hh = r.uniform(.12, .2); lathe([(.05, 0), (.05, hh), (.052, hh+.005)], mat('jar', '#7b4a22', .15, coat=.6), (x, -.02, z), 20, parent=e); lathe([(.04, hh+.005), (.04, hh+.035)], dark, (x, -.02, z), 20, parent=e)
            else: box(x, 0, z, .1, .2, r.uniform(.1, .2), mat('bx%d' % r.randint(0, 2), r.choice(['#d8c49a', '#8fb7c9', '#c97b5d']), .7), .004, e)
            x += r.uniform(.14, .19)
    for s in (-1, 1):
        for t in (-1, 1): box(s*w/4+t*(w/4-.025), -D/2, z0+.03, .04, .025, h-.06, wood, .005, e)
        for zz in (z0+.03, z0+h-.07): box(s*w/4, -D/2, zz, w/2-.02, .025, .045, wood, .005, e)
        box(s*.05, -D/2-.02, z0+h/2-.07, .014, .02, .14, steel, .004, e)
    return e
c = cabinet(0, 0, 2.6, True, 0, 2.6, seed=1); c.location = (4.4, 16.72, 0)
for s in (-1, 1):
    for i, y in enumerate((4.08, 11.9)):
        c = cabinet(0, 0, 1.7, False, 0, 1.0, seed=10+i+s); c.location = (s*5.76, y, 1.75); c.rotation_euler.z = -s*math.pi/2
screen(-1, 1.45, 'Precipitation reactions', ['1. Goggles, gloves, apron', '2. Label every beaker', '3. Test all 15 pairs', '4. Identify your unknown'], '#17457a')
screen(1, 6.05, 'Lab safety', ['Use the hood for fumes', 'Sort your waste', 'Know the eyewash'], '#7a1c24')
screen(-1, 6.05, 'Your stations', ['8 stations, 4 per group', 'Record as you go'], '#17457a')
screen(1, 14.7, 'Today', ['Solubility rules', 'Net ionic equations'], '#17457a')
# clock
lathe([(.2, 0), (.2, .03)], white, (3.6, 16.9, 3.0)).rotation_euler.x = math.pi/2
# drench shower by the door
tube([(1.95, 1.0, HGT), (1.95, 1.0, 2.62)], .022, steel); lathe([(.03, .1), (.06, .08), (.17, .0), (.17, -.02)][::-1], steel, (1.95, 1.0, 2.54))
tube([(2.12, 1.0, 2.62), (2.12, 1.0, 2.05)], .006, steel); tube([(2.04, 1.0, 1.95), (2.12, 1.0, 2.05), (2.2, 1.0, 1.95), (2.04, 1.0, 1.95)], .009, mat('grn', '#1f9d57', .4)); lathe([(.12, 0), (.12, .004)], brass, (1.95, 1.0, .001))
# ---------- characters
def galaxy():
    m = mat('galaxy', '#3a1d78', .55); nt = m.node_tree
    if len(nt.nodes) > 3: return m
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    tc = nt.nodes.new('ShaderNodeTexCoord'); nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 4.2; nz.inputs['Detail'].default_value = 5; nz.inputs['Distortion'].default_value = 1.2
    rp = nt.nodes.new('ShaderNodeValToRGB'); cr = rp.color_ramp
    cr.elements[0].position = .32; cr.elements[0].color = lin('#120a33'); cr.elements[1].position = .74; cr.elements[1].color = lin('#ff7ac6')
    for p, c in ((.44, '#2b1a78'), (.53, '#1f6fd1'), (.63, '#8a3fd6')): e = cr.elements.new(p); e.color = lin(c)
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 26
    lt = nt.nodes.new('ShaderNodeMath'); lt.operation = 'LESS_THAN'; lt.inputs[1].default_value = .13
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs['B'].default_value = (1, 1, 1, 1) if 'B' in mx.inputs else None
    L = nt.links; L.new(tc.outputs['Object'], nz.inputs['Vector']); L.new(tc.outputs['Object'], vo.inputs['Vector']); L.new(nz.outputs[0], rp.inputs[0]); L.new(vo.outputs['Distance'], lt.inputs[0])
    ci = [i for i in mx.inputs if i.type == 'RGBA']; co = [o for o in mx.outputs if o.type == 'RGBA'][0]
    ci[1].default_value = (1, 1, 1, 1); L.new(lt.outputs[0], mx.inputs[0]); L.new(rp.outputs[0], ci[0]); L.new(co, b.inputs['Base Color']); L.new(co, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .12
    return m

def kid(x, y, rot, coat, skin, hair, gog, style=0, reach=True, seed=0, s=1.0, pants='#2d3f5e'):
    e = bpy.data.objects.new('kid', None); col.objects.link(e); e.location = (x, y, 0); e.rotation_euler.z = rot; e.scale = (s, s, s)
    sk = mat('sk'+skin, skin, .5); hr = mat('hr'+hair, hair, .55); pn = mat('pn'+pants, pants, .75); gm = mat('gm'+gog, gog, .35)
    for f in (-1, 1):
        tube([(f*.095, 0, .8), (f*.1, .012, .45), (f*.1, 0, .1)], .08, pn, e, [1.1, .92, .82])
        ball((f*.1, .05, .055), (.07, .135, .06), mat('shoe%d' % (seed % 3), ['#f2f2ee', '#d1452f', '#2a2f36'][seed % 3], .5), e)
        box(f*.1, .05, 0, .13, .26, .028, white, .01, e)
    lathe([(.262, .46), (.268, .48), (.25, .7), (.215, .92), (.2, 1.02), (.222, 1.18), (.232, 1.28), (.2, 1.365), (.11, 1.42), (.075, 1.44)], coat, seg=40, sy=.66, parent=e)
    tube([(-.09, .02, 1.42), (0, -.075, 1.45), (.09, .02, 1.42)], .028, coat, e)
    sm = random.Random(seed)
    for f in (-1, 1):
        if reach: pts = [(f*.205, 0, 1.32), (f*.29, .1, 1.12), (f*(.17+sm.uniform(-.04, .05)), .36, 1.1+sm.uniform(0, .1))]
        else: pts = [(f*.205, 0, 1.32), (f*.31, -.015, 1.06), (f*.30, .08, .82)]
        tube(pts, .068, coat, e, [1.12, .95, .92]); d = (Vector(pts[2])-Vector(pts[1])).normalized()
        ball(Vector(pts[2])+d*.055, (.05, .056, .056), mat('glv'+gog, gog, .4), e)
    tube([(0, 0, 1.38), (0, .005, 1.5)], .055, sk, e)
    hz = 1.635
    ball((0, .01, hz), (.158, .165, .178), sk, e)
    for f in (-1, 1): ball((f*.158, .0, hz-.01), (.022, .035, .045), sk, e); ball((f*.058, .158, hz+.012), (.02, .014, .029), mat('eye', '#1a1c20', .15, coat=1), e)
    ball((0, .176, hz-.032), (.018, .02, .016), sk, e)
    tube([(-.035, .163, hz-.075), (0, .168, hz-.086), (.035, .163, hz-.075)], .006, mat('lip', '#8f3f3a', .5), e)
    ball((0, -.012, hz+.022), (.178, .182, .188), hr, e, cut=lambda v: (v.y > .28 and v.z < .42) or v.z < -.42)
    if style == 1:   # ponytail
        tube([(0, -.17, hz+.08), (0, -.27, hz+.02), (0, -.25, hz-.2), (0, -.22, hz-.34)], .06, hr, e, [.7, 1.15, .95, .25]); lathe([(.035, 0), (.035, .03)], gm, (0, -.185, hz+.05), parent=e)
    if style == 2:   # curls
        for i in range(46):
            a = sm.uniform(0, 2*math.pi); zz = sm.uniform(-.1, .95); r_ = math.sqrt(max(0, 1-zz*zz)); v = Vector((r_*math.cos(a), r_*math.sin(a), zz))
            if v.y > .35 and v.z < .5: continue
            ball((v.x*.17, v.y*.17-.01, hz+.03+v.z*.18), (.055, .055, .055), hr, e)
    if style == 3:   # short spikes / quiff
        for i in range(9): ball((-.1+.025*i, .06+.03*math.sin(i), hz+.175-.012*abs(i-4)), (.045, .09, .05), hr, e)
    # goggles
    pts = [(.182*math.cos(a), .186*math.sin(a)-.005, hz+.022) for a in [math.pi*(-1.12+.0+i*1.24/10) for i in range(11)]]
    tube(pts, .015, gm, e)
    g = box(0, .172, hz-.03, .25, .06, .1, gm, .025, e); box(0, .19, hz-.014, .205, .045, .07, mat('lens', '#c9f4ff', .03, trans=.85, ior=1.1, coat=1), .02, e)
    return e
cw_ = lambda c: mat('coat'+c, c, .65)
kid(-.62, 1.2, .06, galaxy(), '#c98a62', '#2a1a14', '#ffb21e', 1, False, 1, 1.04)
wc = '#f4f4f1'
K = [(-3.0, 2.9, 1, wc, '#8d5a3b', '#17120f', '#23c4b5', 2), (-2.0, 2.9, -1, '#2aa7a0', '#f3cfae', '#5a3420', '#ff4d7e', 1),
     (3.5, 2.9, 1, '#3d74d8', '#f0c7a2', '#7a2f1c', '#ffd23e', 1), (2.35, 2.9, -1, wc, '#c98a62', '#22181a', '#23c4b5', 3),
     (-2.6, 5.25, 1, wc, '#f0c7a2', '#e0b04a', '#ff7a2e', 1), (2.6, 5.25, 1, wc, '#6f4327', '#120e0c', '#7be04a', 2),
     (3.0, 8.0+.22, 1, '#e8c23c', '#f3cfae', '#8b4a22', '#2f7bf0', 3), (-2.7, 8.0-.22, -1, wc, '#8d5a3b', '#17120f', '#ffd23e', 0)]
for i, (x, y, f, c_, sk, hr, gg, st) in enumerate(K):
    kid(x, y-f*.86, 0 if f == 1 else math.pi, cw_(c_), sk, hr, gg, st, True, i+2, .98+.04*((i*7) % 3-1), ['#2d3f5e', '#3b3f46', '#6a5540'][i % 3])

# ---------- light, camera, render
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = lin('#dfe9f2'); bg.inputs[1].default_value = .4
area((0, -2.2, 3.0), 4, 1.5, 48, '#ffeedd', (math.radians(58), 0, 0))
cam = bpy.data.cameras.new('c'); cam.lens = 21.5; cam.sensor_width = 36
co = bpy.data.objects.new('c', cam); col.objects.link(co); co.location = (.75, -2.5, 2.3)
d = Vector((-.12, 8.0, 1.0))-co.location; co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); sc.camera = co
sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = SPP; cy.use_denoising = True; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .03
cy.max_bounces = 10; cy.transmission_bounces = 9; cy.diffuse_bounces = 3; cy.glossy_bounces = 3; cy.caustics_reflective = cy.caustics_refractive = False; cy.sample_clamp_indirect = 4
sc.render.resolution_x, sc.render.resolution_y = W, H; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = 'AgX'
try: sc.view_settings.look = 'AgX - Medium High Contrast'
except Exception as ex: print(ex)
sc.view_settings.exposure = .55
sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)
