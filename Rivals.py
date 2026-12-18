import tkinter as tk
import os
import sys
DATA = {
    "Primary": [
        ("Assault Rifle", "Body: 12 (6 at long range) | Head: 15 (6 at long range) | Ammo: 20 / 100\nAutomatic rifle with hitscan bullets."),
        ("Burst Rifle", "Body: 20 (10 at long range) | Head: 25 (10 at long range) | Ammo: 12 / 60\nFires 3-round bursts per trigger pull."),
        ("Wildcat", "Body: 8 (6 at long range) | Head: 12 (6 at long range) | Ammo: 30 / 120\nHigh fire-rate SMG with alternating quick and full reloads."),
        ("Shotgun", "Body: 8x10 pellets (80 max) | Head: 12x10 pellets (120 max) | Ammo: 7 / 35\nSemi-automatic shotgun firing 10 pellets per shell."),
        ("Sniper", "Body: 50 | Head: 150 | Ammo: 4 / 12\nBolt-action scoped rifle with 3x headshot multiplier."),
        ("Bow", "Body: 30 to 60 (charged) | Head: 60 to 120 (charged) | Ammo: 1 / 30\nProjectile bow that grants 1 extra double jump."),
        ("Crossbow", "Body: 37.5 | Head: 75 | Ammo: 1 / 20\nHitscan projectile weapon that bypasses Katana deflection."),
        ("Energy Rifle", "Body: 20 | Head: 60 | Ammo: Infinite (∞)\nFires energy beams that bounce up to 2 times off walls."),
        ("Minigun", "Body: 8 (5 at long range) | Head: 10 (5 at long range) | Ammo: 300 / 0\nRequires a 0.8s windup before firing."),
        ("Flamethrower", "Damage: 85 DPS + 25 afterburn | Head: None | Ammo: 100 (regenerates)\nCone fire attack; secondary fire uses Airblast to push players and smoke."),
        ("Grenade Launcher", "Body: 45 | Head: 90 (direct hit) | Ammo: 6 / 24\nLaunches arching explosive grenades with a 14-stud blast radius."),
        ("RPG", "Body: 50 | Head: 100 (direct hit) | Ammo: 1 / 17\nFires rockets with splash damage and knockback for rocket-jumping."),
        ("Paintball Gun", "Body: 22 | Head: 22 (no multiplier) | Ammo: 16 / 48\nProjectile rifle; secondary fire throws a Paint Grenade that obscures vision for 5s."),
        ("Gunblade", "Gun Body: 45 / Head: 55 | Blade: 35 (+15 crit with ammo) | Ammo: 12 / 0\nSwitches between scoped rifle mode and melee dash mode."),
        ("Permafrost", "Body: 14 (7 at long range) | Head: 17.5 (7 at long range) | Ammo: 24 / 72\n2-round burst SMG that slows targets; secondary throws remaining mag to freeze."),
        ("Distortion", "Body: 7x5 pellets (35 total) | Head: 7x5 | Ammo: 45 / 0\nFires 5 splash pellets; secondary launches a Vortex projectile that pulls players.")
    ],
    "Secondary": [
        ("Handgun", "Body: 12 (6 at long range) | Head: 15 (6 at long range) | Ammo: 13 / 91\nSemi-automatic default pistol with 1.06s reload."),
        ("Revolver", "Body: 30 (15 at long range) | Head: 40 (15 at long range) | Ammo: 6 / 36\n6-shot revolver; secondary fire fans all remaining rounds rapidly."),
        ("Uzi", "Body: 8 (4 at long range) | Head: 10 (4 at long range) | Ammo: 27 / 108\nFully automatic machine pistol."),
        ("Shorty", "Body: 7.5x10 pellets (75 max) | Head: 11.2x10 pellets (112 max) | Ammo: 2 / 18\nDouble-barrel pocket shotgun."),
        ("Spray", "Body: 8 (4 at long range) | Head: 10 (4 at long range) | Ammo: 30 / 90\n5-round burst pistol that bypasses Riot Shield and Katana deflection."),
        ("Daggers", "Body: 20 per dagger (40 burst) | Head: 40 per dagger (80 burst) | Ammo: 2 / 60\nThrows 2 silent blades per burst and grants 1 extra double jump."),
        ("Flare Gun", "Damage: 50 DPS + 25 afterburn | Head: None | Ammo: 1 / 2\nFires a flare that leaves a burning area on impact."),
        ("Slingshot", "Body: 8 | Head: 12 | Ammo: 99 / 0\nFires bouncing projectiles that bypass Katana deflection."),
        ("Energy Pistols", "Body: 2.2 | Head: 2.8 | Ammo: Infinite (∞)\nDual rapid-fire laser pistols."),
        ("Exogun", "Body: 10 (2 at long range) | Head: 20 (4 at long range) | Ammo: 6 / 28\nFires explosive energy bolts that pierce Riot Shield and Katana."),
        ("Warper", "Damage: 0 | Head: 0 | Ammo: Infinite (2 portals)\nFires two linked portals (M1 and M2) to teleport between positions.")
    ],
    "Melee": [
        ("Fists", "Damage: 30 | Backstab/Crit: None | Cooldown: 0.35s\nGrants +5% movement speed and 1 extra double jump."),
        ("Knife", "Damage: 40 | Backstab (M2): 150 | Cooldown: 0.60s\nGrants +10% movement speed; hitting from behind deals 150 critical damage."),
        ("Scythe", "Damage: 35 | Backstab/Crit: None | Cooldown: 0.70s\nSecondary ability performs a directional air dash (4s cooldown)."),
        ("Katana", "Damage: 45 | Reflected Damage: Same as incoming shot | Cooldown: 0.70s\nSecondary ability deflects incoming bullets for 1s (4s cooldown)."),
        ("Riot Shield", "Damage: 25 | Shield HP: 500 | Cooldown: 0.70s\nBlocks frontal gunfire and protects your back when unequipped."),
        ("Chainsaw", "Damage: 60 (180 DPS during M2 rush) | Cooldown: 0.60s\nSecondary ability activates a +85% speed sprint attack."),
        ("Battle Axe", "Damage: 55 | Spin Ability: 30 | Cooldown: 0.70s\nSecondary ability performs a horizontal spinning dash (4s cooldown)."),
        ("Maul", "Damage: 75 | Slam Ability: 50 | Cooldown: 1.00s\nSecondary ability leaps forward and slams down when airborne (6s cooldown)."),
        ("Spear", "Damage: 15 (melee) | Throw: 30 Body / 60 Head | Ammo: 3 spears\n18-stud melee reach; throws spears that stick to walls for jump boosts."),
        ("Trowel", "Damage: 50 | Wall Limit: 25 bricks | Cooldown: 0.60s\nBuilds brick walls (4s cooldown) and launches bricks upward when hit.")
    ],
    "Utility": [
        ("Grenade", "Explosion Damage: 75 (1 direct hit) | Cooldown: 30s | Ammo: 1\nDetonates 2s after throwing; can be cooked in hand."),
        ("Flashbang", "Damage: 0 | Blind Duration: 4s | Cooldown: 10s | Ammo: 1\nBlinds enemies looking toward the detonation."),
        ("Smoke Grenade", "Damage: 0 | Duration: 30s | Cooldown: 30s | Ammo: 1\nCreates a thick smoke cloud and extinguishes Molotov and Flare fires."),
        ("Molotov", "Fire Damage: 25 DPS + 25 afterburn (10 splash) | Duration: 7s | Cooldown: 30s\nSpreads fire across a 16-stud radius."),
        ("Medkit", "Healing: 25 HP (quick tap) / 70 HP (full channel) | Cooldown: 90s | Ammo: 1\nRestores player health."),
        ("Jump Pad", "Damage: 0 | Cooldown: 0.5s | Ammo: 1\nPlaces a bounce pad that launches players into the air."),
        ("War Horn", "Damage: 0 | Speed Boost: Temporary | Cooldown: 30s | Ammo: 1\nIncreases movement speed for you and nearby allies."),
        ("Freeze Ray", "Damage: 0 | Freeze Duration: 3s | Cooldown: 30s | Ammo: 1\nFreezes enemies in place (frozen players can still shoot)."),
        ("Subspace Tripmine", "Explosion Damage: 150 (149 splash) | Lifetime: 60s | Ammo: 2\nInvisible proximity mine that detonates on contact."),
        ("Satchel", "Damage: 25 (50 when stuck to a wall/shield) | Ammo: 3\nSticky remote explosive detonated manually."),
        ("Grappler", "Damage: 0 | Ammo: 3 charges\nFires a grappling hook to pull you toward walls or ledges."),
        ("Holodome", "Damage: 0 | Cooldown: 30s | Ammo: 1\nDeploys a protective energy dome around your position."),
        ("Warpstone", "Damage: 0 | Ammo: 2 charges\nTeleports you a short distance forward."),
    ],
    "Maps": [
        ("Arena", "1v1 / 2v2 | Symmetrical flat grid map with angled cover blocks."),
        ("Backrooms", "1v1 / 2v2 | Maze of yellow hallways with amplified footstep audio."),
        ("Battleground", "2v2 / 3v3 / 4v4 / Ranked | Symmetrical arena with a central vertical bridge and side ramps."),
        ("Brawl", "1v1 / 2v2 | Rectangular dark-gray arena with slanted walls and elevated platforms."),
        ("Bridge", "1v1 / 2v2 | Narrow straight bridge focused on direct lane fights."),
        ("Chess", "1v1 to 5v5 | Giant chessboard with scattered chess pieces for cover."),
        ("Clash", "1v1 / 2v2 | Symmetrical red-and-blue two-sided battle arena."),
        ("Construction", "1v1 to 5v5 | Multi-level building site with ramps, scaffolding, and a crane."),
        ("Crossroads", "1v1 to 3v3 | Classic Roblox map with towers, bridges, and elevated walkways."),
        ("Delta", "1v1 to 3v3 | Symmetrical arena with central cover and side lanes."),
        ("Dimension", "1v1 / 2v2 | Destroyed symmetrical house with a lower floor and central portal."),
        ("Docks", "1v1 to 5v5 | Harbor filled with shipping containers and tight angles."),
        ("Gate", "1v1 / 2v2 | Central gate structure with seven openings and long ramps."),
        ("Graveyard", "1v1 to 5v5 | Cemetery with tombstones, crypts, and low cover."),
        ("Museum", "1v1 to 5v5 | Two-floor museum with staircases, artifacts, and buzzing metal detectors."),
        ("Onyx", "1v1 to 5v5 | Dark volcanic terrain surrounded by lava hazards."),
        ("Playground", "1v1 to 3v3 | Enclosed wooden maze with tire stacks for jump boosts."),
        ("Sandbox", "1v1 / 2v2 | Giant sandbox with ramps, shovels, and a central sandcastle."),
        ("Shooting Range", "1v1 / Practice | Target range layout with open sightlines and cover."),
        ("Splash", "1v1 to 5v5 | Waterpark map with slides, pools, and elevated decks."),
        ("Station", "1v1 to 5v5 | Train station with stationary trains, buildings, and overhead wires."),
        ("Studio", "1v1 / 2v2 | Film set with a two-balcony house, tents, and a green screen."),
        ("Village", "1v1 to 3v3 | Small village layout with houses and central lanes."),
        ("Westown", "1v1 to 5v5 | Wild West town with a central train track and two-story buildings.")
    ],
    "Currencies": [
        ("Keys", "Main permanent currency earned from contracts, daily tasks, and wins to unlock weapons and standard boxes."),
        ("Skin Tickets", "Permanent currency used to open Skin Cases or buy skins directly in the Daily Shop."),
        ("Glory", "Ranked currency earned by playing Ranked matches and seasons. Used in the Ranked Shop."),
        ("Pearls (Summer)", "Limited currency from the Summer Event used for Tropical Chests and summer items."),
        ("Candy (Halloween)", "Limited currency from the Halloween Event used for Haunted Chests and spooky items."),
        ("Crystals / Snowflakes (Winter)", "Limited currency from the Festive Event used for Jolly Chests and holiday items."),
        ("Robux", "Roblox premium currency used for bundles, instant weapon unlocks, and Skin Cases.")
    ],
    "Events": [
        ("Summer Event (Pearls)", "Annual summer event. Complete event tasks to earn Pearls and unlock Tropical Chests and summer cosmetics."),
        ("Halloween / Spooky Event (Candy)", "Annual October event. Earn Candy from contracts to open Haunted Chests and get Halloween cosmetics."),
        ("Christmas / Festive Event (Snowflakes)", "Annual December event. Collect Crystals/Snowflakes from tasks to open Jolly Chests and Festive Wrap Boxes."),
        ("Event Tip", "Event currencies (Pearls, Candy, Snowflakes) expire when the event ends, so spend them before the shop closes.")
    ],
    "Skins": [
        ("How Skin Cases Work", "All 6 Skin Cases cost 10 Skin Tickets (or Robux) and give every skin inside an equal drop chance."),
        ("Skin Case 1 (Permanent)", "Original case with 49 skins, including Pixel Sniper, Aces, Saber, and Scythe of Death."),
        ("Skin Case 2 (Permanent)", "Contains 48 skins, including Karambit, Laptop Medkit, Sheriff Revolver, Handsaws, and Boba Gun."),
        ("Skin Case 3 (Permanent)", "Contains 48 skins with unique animations, including Event Horizon Sniper, Medkitty, Balisong, and Money Gun Uzi."),
        ("Summer Skin Case (Summer Event)", "Limited summer case with 48 beach-themed skins like Crab Claws, Ice Cream Medkit, and Cruise Revolver."),
        ("Spooky Skin Case (Halloween Event)", "Limited Halloween case with skins like Boneclaw Rifle, Pumpkin Claws, and Skull Launcher."),
        ("Festive Skin Case (Winter Event)", "Limited Christmas case with 46 holiday skins like Milk & Cookies Medkit, Hot Coals, and Peppermint Sheriff.")
    ]
}
BG_BLACK = "#000000"
BG_PANEL = "#121217"
BG_CARD = "#18181f"
RIVALS_YELLOW = "#facc15"
RIVALS_PURPLE = "#8b5cf6"
TEXT_WHITE = "#ffffff"
TEXT_GRAY = "#d4d4d8"

current_category = "Primary"
bg_image_tk = None
card_widgets = []

def load_background():
    global bg_image_tk
    if getattr(sys, 'frozen', False):
        folder = sys._MEIPASS
    else:
        folder = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(folder, "logo_rivals.png")
    if os.path.exists(path):
        img = tk.PhotoImage(file=path)
        width = img.width()
        if width > 620:
            factor = max(1, round(width / 560))
            img = img.subsample(factor, factor)
        bg_image_tk = img
        return bg_image_tk
    return None

def get_canvas_width():
    w = canvas.winfo_width()
    return w if w > 100 else 620

def get_canvas_height():
    h = canvas.winfo_height()
    return h if h > 100 else 470

def sync_layout(event=None):
    cw = get_canvas_width()
    ch = get_canvas_height()
    if bg_id:
        canvas.coords(bg_id, cw // 2, canvas.canvasy(ch // 2))
    card_w = max(300, cw - 40)
    wrap_w = max(260, card_w - 35)
    for win_id, desc_label in card_widgets:
        canvas.itemconfig(win_id, width=card_w)
        desc_label.config(wraplength=wrap_w)
    recalculate_positions()

def recalculate_positions():
    cw = get_canvas_width()
    ch = get_canvas_height()
    current_y = 65
    for win_id, _ in card_widgets:
        canvas.coords(win_id, 20, current_y)
        canvas.update_idletasks()
        bbox = canvas.bbox(win_id)
        h = (bbox[3] - bbox[1]) if bbox else 86
        current_y += h + 10
    canvas.configure(scrollregion=(0, 0, cw, max(ch, current_y + 25)))

def show_category(cat):
    global current_category
    current_category = cat
    canvas.itemconfig(title_text_id, text=cat.upper())
    for name, btn in menu_buttons.items():
        if name == cat:
            btn.config(bg=RIVALS_YELLOW, fg="#09090b", font=("Sans", 11, "bold"))
        else:
            btn.config(bg=BG_PANEL, fg=TEXT_WHITE, font=("Sans", 11))
    canvas.yview_moveto(0)
    sync_layout()
    filter_cards()

def filter_cards(*args):
    query = search_entry.get().lower().strip()
    for item_id in canvas_items:
        canvas.delete(item_id)
    canvas_items.clear()
    card_widgets.clear()

    cw = get_canvas_width()
    ch = get_canvas_height()
    card_w = max(300, cw - 40)
    wrap_w = max(260, card_w - 35)

    items = DATA.get(current_category, [])
    current_y = 65
    found = 0

    for title, desc in items:
        if query in title.lower() or query in desc.lower():
            found += 1
            card = tk.Frame(
                canvas, bg=BG_CARD, padx=14, pady=10,
                highlightbackground=RIVALS_PURPLE, highlightthickness=1
            )
            tk.Label(card, text=f"▸ {title}", bg=BG_CARD, fg=RIVALS_YELLOW, font=("Sans", 12, "bold"), anchor="w").pack(fill="x")
            desc_lbl = tk.Label(card, text=desc, bg=BG_CARD, fg=TEXT_GRAY, font=("Sans", 10), wraplength=wrap_w, justify="left", anchor="w")
            desc_lbl.pack(fill="x", pady=(4, 0))

            win_id = canvas.create_window(20, current_y, window=card, anchor="nw", width=card_w)
            canvas_items.append(win_id)
            card_widgets.append((win_id, desc_lbl))

            canvas.update_idletasks()
            bbox = canvas.bbox(win_id)
            h = (bbox[3] - bbox[1]) if bbox else 86
            current_y += h + 10

    if found == 0:
        msg_id = canvas.create_text(cw // 2, 140, text="No results found in this section.", fill=TEXT_GRAY, font=("Sans", 11))
        canvas_items.append(msg_id)

    canvas.configure(scrollregion=(0, 0, cw, max(ch, current_y + 25)))

window = tk.Tk()
window.title("ROBLOX RIVALS - Complete Tactical Guide")
window.geometry("900x580")
window.minsize(750, 480)
window.configure(bg=BG_BLACK)

is_fullscreen = False
def toggle_fullscreen(event=None):
    global is_fullscreen
    is_fullscreen = not is_fullscreen
    window.attributes("-fullscreen", is_fullscreen)

def exit_fullscreen(event=None):
    global is_fullscreen
    is_fullscreen = False
    window.attributes("-fullscreen", False)

window.bind("<F11>", toggle_fullscreen)
window.bind("<Escape>", exit_fullscreen)

header = tk.Frame(window, bg="#050507", height=62, highlightbackground=RIVALS_PURPLE, highlightthickness=1)
header.pack(fill="x")
header.pack_propagate(False)

tk.Label(header, text="RIVALS", bg="#050507", fg=RIVALS_YELLOW, font=("Sans", 18, "bold")).pack(side="left", padx=(20, 4))
tk.Label(header, text="// COMPLETE GUIDE", bg="#050507", fg=RIVALS_PURPLE, font=("Sans", 14, "bold")).pack(side="left")

search_frame = tk.Frame(header, bg="#050507")
search_frame.pack(side="right", padx=20)
tk.Label(search_frame, text="🔍", bg="#050507", fg=RIVALS_YELLOW, font=("Sans", 11)).pack(side="left", padx=(0, 6))
search_entry = tk.Entry(search_frame, bg=BG_CARD, fg=TEXT_WHITE, insertbackground=RIVALS_YELLOW, relief="flat", font=("Sans", 10), width=22)
search_entry.pack(side="left", ipady=5)
search_entry.bind("<KeyRelease>", filter_cards)

body = tk.Frame(window, bg=BG_BLACK)
body.pack(fill="both", expand=True)

sidebar = tk.Frame(body, bg=BG_PANEL, width=195)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)

tk.Label(sidebar, text="CATEGORIES", bg=BG_PANEL, fg=RIVALS_PURPLE, font=("Sans", 9, "bold")).pack(anchor="w", padx=16, pady=(14, 6))

menu_buttons = {}
for cat in DATA.keys():
    btn = tk.Button(
        sidebar, text=cat, bg=BG_PANEL, fg=TEXT_WHITE, relief="flat",
        anchor="w", padx=16, pady=8, cursor="hand2",
        activebackground=RIVALS_PURPLE, activeforeground=TEXT_WHITE,
        command=lambda c=cat: show_category(c)
    )
    btn.pack(fill="x", pady=1)
    menu_buttons[cat] = btn

canvas = tk.Canvas(body, bg=BG_BLACK, highlightthickness=0)
scrollbar = tk.Scrollbar(body, orient="vertical", command=canvas.yview)
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

bg_id = None
bg = load_background()
if bg:
    bg_id = canvas.create_image(310, 235, image=bg, anchor="center")

def sync_bg():
    if bg_id:
        cw = get_canvas_width()
        ch = get_canvas_height()
        canvas.coords(bg_id, cw // 2, canvas.canvasy(ch // 2))

def on_scroll(*args):
    canvas.yview(*args)
    sync_bg()

def on_mousewheel(event):
    if event.num == 4 or event.delta > 0:
        canvas.yview_scroll(-2, "units")
    elif event.num == 5 or event.delta < 0:
        canvas.yview_scroll(2, "units")
    sync_bg()

scrollbar.config(command=on_scroll)
canvas.bind("<Configure>", sync_layout)
window.bind_all("<MouseWheel>", on_mousewheel)
window.bind_all("<Button-4>", on_mousewheel)
window.bind_all("<Button-5>", on_mousewheel)

title_text_id = canvas.create_text(22, 32, text="", fill=RIVALS_YELLOW, font=("Sans", 15, "bold"), anchor="w")
canvas_items = []

show_category("Primary")
window.mainloop()

