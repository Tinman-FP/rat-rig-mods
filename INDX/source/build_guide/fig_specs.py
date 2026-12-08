# Figure specs for render_mcp.py (exec'd there: fig, members, bbox_of, BBOX, colours, PANELS, TOPHAT, math, re).
TOP = math.pi / 2 - 1e-4
DECK = r"^SPOOL DECK|^DRYER|^PTFE feed|^PPS-CF deck_foot"
IN = (PANELS, TOPHAT, DECK)
ST9 = r"^PPS-CF (dock_bracket|station_bracket|station_cradle|purge_bucket)_"
DOCKS = r"^INDX dock T|^INDX tool T\d \(parked\)"


def zmax(rx):
    return bbox_of(members(rx))[1][2]


def xmin(rx):
    return bbox_of(members(rx))[0][0]


def above_stock(z):  # stock bodies that rise above z: frame top rails, uprights, LEDs
    return lambda n, b: n.startswith("STOCK") and b[1][2] > z


def left_of(x):  # everything wholly left of x (cuts the near side away in a view from the left)
    return lambda n, b: b[1][0] < x


ZBELT = zmax(r"^BELT ")
ZDOCK = zmax(DOCKS + r"|^WIPER|^PPS-CF purge_bucket")
ZBED = zmax(r"^STOCK Bed \(raised")
CAD_Y = lambda py: py - 277.5
CAD_X = lambda px: px - 255.0
X0, X1 = bbox_of(members(r"^INDX dock T0$|^INDX tool T0 \(parked\)"))[0][0], bbox_of(members(r"^INDX dock T0$|^INDX tool T0 \(parked\)"))[1][0]

fig("cover", 11, cam={"target": [0, -20, 790], "yaw": -0.6, "pitch": 0.45, "distance": 2000, "fov": 0},
    mute=False, w=1500, h=1150)
fig("s2_stripped", 2, cam={"target": [0, 0, 520], "yaw": 0.55, "pitch": 0.5, "distance": 1450, "fov": 0})
fig("s3_bed", 3, hi=r"^NEW bed spacer", frame=r"^NEW bed spacer|^STOCK Bed \(raised", yaw=0.5, pitch=0.5,
    margin=1.1, hide=(PANELS, r"^STOCK Electronics|^STOCK Spool Holder"), w=1500, h=1000,
    alpha=[(r"^STOCK Bed \(raised", "#9aa3ad", 0.25)],
    hide_fn=lambda n, b: n.startswith("STOCK") and (b[0][2] > ZBED + 1 or b[1][2] > 900))
fig("s4_left", 4, hi=r"^PPS-CF rear_corner_L",
    frame=r"^PPS-CF rear_corner_L|^MOTOR A|^IDLER smooth (C_LB|R1_L|R2_L)", yaw=0.55, pitch=0.4, margin=1.6,
    hide=(PANELS,), hide_fn=lambda n, b: n.startswith("STOCK") and b[0][2] > 900, w=1300, h=1000)
fig("s4_right", 4, hi=r"^PPS-CF rear_corner_R",
    frame=r"^PPS-CF rear_corner_R|^MOTOR B|^IDLER smooth (C_RA|R1_R|R2_R)", yaw=-0.55, pitch=0.4, margin=1.6,
    hide=(PANELS,), hide_fn=lambda n, b: n.startswith("STOCK") and b[0][2] > 900, w=1300, h=1000)
fig("s5_front_L", 5, hi=r"^PPS-CF front_idler_", frame=r"^PPS-CF front_idler_L$", yaw=-0.6, pitch=0.6,
    margin=2.0, hide=(PANELS,), hide_fn=lambda n, b: n.startswith("STOCK") and b[0][2] > 900, w=900, h=800)
fig("s5_front_R", 5, hi=r"^PPS-CF front_idler_", frame=r"^PPS-CF front_idler_R$", yaw=0.6, pitch=0.6,
    margin=2.0, hide=(PANELS,), hide_fn=lambda n, b: n.startswith("STOCK") and b[0][2] > 900, w=900, h=800)
fig("s6_joints_L", 6, hi=r"^PPS-CF joint_", frame=r"^PPS-CF joint_L$", yaw=0.7, pitch=0.4, margin=2.0,
    hide=(PANELS,), w=900, h=800)
fig("s6_joints_R", 6, hi=r"^PPS-CF joint_", frame=r"^PPS-CF joint_R$", yaw=-0.7, pitch=0.4, margin=2.0,
    hide=(PANELS,), w=900, h=800)
fig("s7_carriage", 7, hi=r"^PPS-CF carriage$", view="2 Carriage and INDX head", hide=(PANELS,))
fig("s8_belts", 8, hi=r"^BELT A", hi2=r"^BELT B", frame=r"^BELT ", yaw=0.45, pitch=0.62, margin=1.04,
    hide=(PANELS,), hide_fn=lambda n, b: n.startswith("STOCK") and (b[1][2] > ZBELT + 3 or b[0][2] < 650 or b[1][2] < 698),
    w=1500, h=1100)
fig("s9_docks", 9, hi=ST9, view="7 Purge stations, one per tool", hide=(PANELS,))
fig("s9_station", 9, hi=ST9, view="8 T2 dock, bucket and wiper", hide=(PANELS,))
fig("s10_tubes", 10, hi=r"^PPS-CF ptfe_coupler_block",
    frame=r"^PPS-CF ptfe_coupler_block|^PTFE tube|^INDX tool T\d \(parked\)", yaw=-0.5, pitch=0.3, margin=1.08,
    hide=(PANELS,))
fig("s10_chain", 10, hi=r"^CABLE CHAIN|^PPS-CF chain_", frame=r"^CABLE CHAIN|^PPS-CF chain_", yaw=0.8,
    pitch=0.55, margin=1.15, hide=(PANELS,))
fig("s11_deck", 11, hi=r"^PPS-CF deck_foot", frame=r"^SPOOL DECK|^PPS-CF deck_foot|^TOP HAT|^DRYER",
    yaw=0.55, pitch=0.42, margin=1.06, w=1500, h=1100)
fig("i_head", 11, hi=r"^PPS-CF chain_head_bracket$",
    frame=r"^INDX Smart Head|^PPS-CF carriage$|^PPS-CF chain_head_bracket$", yaw=-2.36, pitch=0.35, margin=1.4,
    hide=IN, hide_fn=lambda n, b: n.startswith("STOCK") and b[1][2] > 900)
fig("i_docks", 11, frame=DOCKS + r"|^PPS-CF purge_bucket", yaw=0, pitch=0.12, margin=1.06, hide=IN,
    w=1600, h=800)
fig("i_dock_side", 11, hi=r"^PPS-CF dock_bracket_L$|^INDX dock rail",
    frame=r"^PPS-CF dock_bracket_L$|^INDX dock T0$|^INDX tool T0 \(parked\)", yaw=math.pi / 2, pitch=0.0,
    margin=1.35, hide=IN, w=900, h=1000,
    hide_fn=lambda n, b: b[1][0] < X0 - 1 or b[0][0] > X1 + 1)
fig("i_tubes", 11, frame=r"^PTFE tube|^PPS-CF ptfe_coupler_block", yaw=0.5, pitch=0.3, margin=1.1, hide=IN)
fig("i_chain", 11, hi=r"^PPS-CF chain_mount$|^CABLE CHAIN", frame=r"^CABLE CHAIN|^PPS-CF chain_",
    yaw=math.pi / 2, pitch=0.6, margin=1.15, hide=IN, hide_fn=left_of(xmin(r"^CABLE CHAIN|^PPS-CF chain_mount") - 1))
PLAN_HIDE = IN + (r"^PTFE tube|^PPS-CF ptfe_coupler|^CABLE CHAIN|^PPS-CF chain_",)
ZL = ZDOCK + 3
fig("i_front_plan", 11, cam={"target": [-5.5, -318, 700], "yaw": 0, "pitch": TOP, "distance": 218, "fov": 0},
    hide=PLAN_HIDE, hide_fn=above_stock(ZDOCK + 1), w=1600, h=450,
    markers=[("box", 0, CAD_Y(-40), ZL, 640, 1.6, 0.5, ORANGE),
             ("box", 0, CAD_Y(-35), ZL, 640, 1.6, 0.5, GREEN),
             ("box", 0, CAD_Y(0), ZL, 640, 1.6, 0.5, BLUE)])
fig("i_station_top", 11, hi=r"^WIPER Qidi pad T2$",
    frame=r"^INDX dock T2$|^INDX tool T2 \(parked\)|^PPS-CF (station_cradle|purge_bucket)_T2$|^WIPER Qidi pad T2$",
    yaw=0, pitch=TOP, margin=1.7, hide=PLAN_HIDE, hide_fn=above_stock(ZDOCK + 1), w=1300, h=900,
    markers=[("cyl", CAD_X(271), CAD_Y(-40), ZL, 2.5, 0.5, GREEN),
             ("box", CAD_X(271 + 12), CAD_Y(-40), ZL + 0.2, 16, 1.2, 0.5, BLUE)])
fig("i_bed_plan", 11, show_only=r"^STOCK Bed \(raised", frame=r"^STOCK Bed \(raised", yaw=0, pitch=TOP,
    margin=1.06, w=1300, h=1250,
    markers=[("cyl", 0, -35.5, ZBED + 1, 10, 1, ORANGE),
             ("cyl", -170, -232.5, ZBED + 1, 10, 1, BLUE), ("cyl", 170, -232.5, ZBED + 1, 10, 1, BLUE),
             ("cyl", 0, 107.5, ZBED + 1, 10, 1, BLUE),
             ("cyl", 0, 201.3, ZBED + 1, 10, 1, GREEN)])
