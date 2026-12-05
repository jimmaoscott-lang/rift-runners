"""Planned roster for World 3 Levels 4 to 6 and Worlds 4 to 8 (Power Plan step 1, Claude, Dec 4-5 2026).
Defender numbers are level 3 and specialty stats in the Studio's units. Behavior = which built defender's code
a stand-in uses in the scratch robot test (step 2). Reward = specialty locked until the named level.
"""

def D(name, lvl, beh, dtype, kind, cost, up, l3, a, b, reward=None, air=True, air_only=False, extra=None):
    l1 = {k: (round(v * 0.5, 2) if k in ('dmg', 'dps') else v) for k, v in l3.items()}
    l2 = {k: (round(v * 0.72, 2) if k in ('dmg', 'dps') else v) for k, v in l3.items()}
    d = dict(name=name, first=lvl, behavior=beh, damageType=dtype, kind=kind, cost=cost, up=up,
             levels=[l1, l2, l3], spec={'a': {'name': a[0], 'cost': a[1], 'stats': a[2]},
                                        'b': {'name': b[0], 'cost': b[1], 'stats': b[2]}},
             reward=reward, air=air, air_only=air_only)
    if extra: d.update(extra)
    return d

NEW_DEF = {
 # World 3 (approved plan, WORLD3-PLAN.md)
 'lens': D('Sentinel Lens', 'w3-l4', 'archer', 'arrow', 'tower', 90, [60, 95], dict(dmg=12, range=8.0, rate=1.0),
           ('Beacon Lens', 150, dict(dmg=12, range=10.5, rate=1.0)), ('Hunter Lens', 150, dict(dmg=40, range=10.0, rate=0.8)),
           extra=dict(detects=True, problem='camo')),
 'flak': D('Flak Cannon', 'w3-l5', 'ember', 'physical', 'tower', 120, [85, 125], dict(dmg=34, range=10.0, rate=0.9, splash=2.6),
           ('Storm Flak', 180, dict(dmg=40, range=10.5, rate=0.95, splash=3.4)), ('Seeker Flak', 180, dict(dmg=72, range=11.0, rate=0.8)),
           reward=('a', 'w4-l1'), air_only=True),
 'flame': D('Flamethrower', 'w3-l6', 'ember', 'fire', 'tower', 125, [85, 130], dict(dmg=14, range=4.2, rate=3.0, splash=2.0),
            ('Firestorm', 185, dict(dmg=15, range=4.6, rate=3.0, splash=2.8, burnDps=10)), ('Blue Flame', 185, dict(dmg=22, range=4.4, rate=3.2, splash=1.6)),
            reward=('a', 'w4-l1'), air=False),
 # World 4: The Drowned Coast (two rift openings from Level 1)
 'harpoon': D('Harpoon Gun', 'w4-l1', 'rail', 'arrow', 'tower', 130, [90, 135], dict(dmg=44, range=10.5, rate=0.9),
              ('Chain Harpoon', 195, dict(dmg=50, range=11.0, rate=0.9, pierceCount=3)), ('Anchor Harpoon', 195, dict(dmg=84, range=11.0, rate=0.72, armorPierce=True)),
              reward=('a', 'w5-l1'), extra=dict(airBonus=1.6)),
 'laser': D('Laser Turret', 'w4-l2', 'tesla', 'laser', 'tower', 140, [95, 140], dict(dmg=26, range=9.0, rate=1.5, chain=1, beamRamp=0.4),
            ('Twin Laser', 200, dict(dmg=28, range=9.4, rate=1.5, chain=2, chainRange=4.0, beamRamp=0.4)), ('Focus Laser', 200, dict(dmg=30, range=9.8, rate=1.6, chain=1, beamRamp=0.65)),
            reward=('a', 'w5-l1')),
 'mortar': D('Mortar', 'w4-l3', 'ember', 'physical', 'tower', 135, [95, 140], dict(dmg=58, range=12.5, rate=0.45, splash=3.0),
             ('Cluster Mortar', 200, dict(dmg=62, range=13.0, rate=0.45, splash=3.9)), ('Siege Mortar', 200, dict(dmg=110, range=13.5, rate=0.4, splash=2.3)),
             reward=('a', 'w5-l1'), air=False),
 'fog': D('Poison Fog', 'w4-l4', 'spike', 'acid', 'trail', 110, [75, 115], dict(dps=24, radius=3.0, armorShred=3),
          ('Dense Fog', 175, dict(dps=27, radius=3.8, armorShred=3)), ('Corrosive Fog', 175, dict(dps=38, radius=3.0, armorShred=5)),
          air=False, extra=dict(fieldLimit=2)),
 'net': D('Net Launcher', 'w4-l5', 'frost', 'physical', 'tower', 100, [70, 105], dict(range=8.0, slow=0.5),
          ('Grounding Nets', 165, dict(range=8.5, slow=0.55, groundsAir=2.5, groundEvery=5)), ('Barbed Nets', 165, dict(range=8.5, slow=0.5, dps=10)),
          extra=dict(slowsAir=True, problem='fliers: Grounding Nets pull netted fliers to the ground for 2.5 seconds, so ground towers (Flamethrower, Mortar, Poison Fog, traps) can hit them')),
 # World 5: Ashfall
 'cryo': D('Cryo Cannon', 'w5-l1', 'ember', 'frost', 'tower', 150, [100, 150], dict(dmg=52, range=9.5, rate=0.6, splash=2.4, slow=0.5),
           ('Deep Freeze', 215, dict(dmg=56, range=10.0, rate=0.6, splash=3.0, freezeEvery=5, freezeTime=1.2)), ('Ice Lance', 215, dict(dmg=95, range=10.5, rate=0.55, splash=1.4)),
           reward=('a', 'w6-l1'), air=False),
 'rocket': D('Rocket Launcher', 'w5-l2', 'ember', 'physical', 'tower', 155, [105, 155], dict(dmg=68, range=11.0, rate=0.6, splash=2.2),
             ('Swarm Rockets', 220, dict(dmg=40, range=11.5, rate=0.6, splash=2.2, multi=3)), ('Bunker Buster', 220, dict(dmg=130, range=11.5, rate=0.5, splash=1.6, armorShred=3)),
             reward=('a', 'w6-l1')),
 'prism': D('Prism Tower', 'w5-l3', 'tesla', 'laser', 'tower', 165, [110, 165], dict(dmg=34, range=9.5, rate=1.3, chain=3, chainRange=4.2),
            ('Rainbow Prism', 230, dict(dmg=36, range=10.0, rate=1.35, chain=5, chainRange=4.8)), ('Solar Prism', 230, dict(dmg=48, range=10.5, rate=1.4, chain=2, beamRamp=0.4)),
            reward=('a', 'w6-l1')),
 'shocktrap': D('Shock Trap', 'w5-l4', 'spike', 'electric', 'trail', 120, [80, 125], dict(dps=34, radius=2.8, freezeEvery=4, freezeTime=0.8),
                ('Storm Trap', 185, dict(dps=40, radius=3.4, freezeEvery=4, freezeTime=0.8)), ('Overload Trap', 185, dict(dps=55, radius=2.8, freezeEvery=6, freezeTime=0.6)),
                air=False, extra=dict(fieldLimit=2)),
 'plasma': D('Plasma Cannon', 'w5-l5', 'ember', 'fire', 'tower', 190, [130, 190], dict(dmg=120, range=10.0, rate=0.45, splash=3.0),
             ('Plasma Storm', 260, dict(dmg=125, range=10.5, rate=0.48, splash=3.9)), ('Sun Core', 260, dict(dmg=230, range=11.0, rate=0.4, splash=2.2)),
             reward=('a', 'w6-l1')),
 # World 6: Skyport Zero
 'drone': D('Drone Bay', 'w6-l1', 'archer', 'physical', 'tower', 170, [115, 170], dict(dmg=36, range=14.0, rate=1.2, multi=2),
            ('Drone Swarm', 240, dict(dmg=34, range=15.0, rate=1.25, multi=4)), ('Hunter Drones', 240, dict(dmg=70, range=15.0, rate=1.1, multi=1)),
            reward=('a', 'w7-l1')),
 'sonic': D('Sonic Cannon', 'w6-l2', 'gravity', 'physical', 'trail', 160, [110, 160], dict(dps=30, radius=3.0, slow=0.5, pullEvery=2.4, pullStrength=0.03, hitsAir=True),
            ('Shockwave', 230, dict(dps=34, radius=3.6, slow=0.5, pullEvery=2.0, pullStrength=0.035, hitsAir=True)), ('Resonator', 230, dict(dps=50, radius=3.0, slow=0.45, pullEvery=2.6, pullStrength=0.03, hitsAir=True, armorShred=3)),
            extra=dict(fieldLimit=2)),
 'radar': D('Radar Tower', 'w6-l3', 'archer', 'physical', 'tower', 120, [80, 120], dict(dmg=18, range=11.0, rate=1.0),
            ('Wide Radar', 180, dict(dmg=18, range=14.0, rate=1.0)), ('Target Lock', 180, dict(dmg=60, range=12.0, rate=0.9)),
            extra=dict(detects=True, problem='camo fliers')),
 'missile': D('Missile Silo', 'w6-l4', 'rail', 'physical', 'tower', 200, [135, 200], dict(dmg=170, range=30.0, rate=0.3, splash=2.4),
              ('Cluster Missiles', 270, dict(dmg=170, range=30.0, rate=0.3, splash=3.6)), ('Bunker Missiles', 270, dict(dmg=320, range=30.0, rate=0.27, splash=1.8)),
              reward=('a', 'w7-l1')),
 'orbital': D('Orbital Laser', 'w6-l5', 'tesla', 'laser', 'tower', 230, [155, 230], dict(dmg=60, range=30.0, rate=1.0, chain=1, beamRamp=0.5),
              ('Sweeping Orbit', 300, dict(dmg=60, range=30.0, rate=1.0, chain=3, chainRange=4.5, beamRamp=0.5)), ('Focused Orbit', 300, dict(dmg=80, range=30.0, rate=1.0, chain=1, beamRamp=0.8)),
              reward=('a', 'w7-l1')),
 # World 7: The Sunken Vault
 'chrono': D('Chrono Tower', 'w7-l1', 'frost', 'physical', 'tower', 150, [100, 150], dict(range=9.0, slow=0.55, dps=12),
             ('Time Lock', 215, dict(range=9.5, slow=0.6, dps=12, freezeEvery=5, freezeTime=1.6)), ('Decay Field', 215, dict(range=9.5, slow=0.5, dps=30)),
             extra=dict(slowsAir=True)),
 'arclance': D('Arc Lance', 'w7-l2', 'rail', 'electric', 'tower', 190, [130, 190], dict(dmg=110, range=12.0, rate=0.7),
               ('Arc Spear', 260, dict(dmg=120, range=12.5, rate=0.7, pierceCount=4)), ('Breaker Lance', 260, dict(dmg=180, range=12.5, rate=0.65, armorShred=4)),
               reward=('a', 'w8-l1')),
 'nanite': D('Nanite Hive', 'w7-l3', 'acid', 'acid', 'tower', 180, [120, 180], dict(dmg=40, range=8.0, rate=1.3, splash=2.2, armorShred=5),
             ('Nanite Cloud', 250, dict(dmg=44, range=8.5, rate=1.3, splash=3.0, armorShred=6)), ('Devourer Hive', 250, dict(dmg=70, range=8.5, rate=1.1, armorShred=6)),
             reward=('a', 'w8-l1'), air=False),
 'ion': D('Ion Beam', 'w7-l4', 'tesla', 'laser', 'tower', 210, [140, 210], dict(dmg=62, range=10.0, rate=1.4, chain=1, beamRamp=0.45),
          ('Ion Storm', 280, dict(dmg=62, range=10.5, rate=1.4, chain=3, chainRange=4.5, beamRamp=0.45)), ('Ion Spear', 280, dict(dmg=80, range=11.0, rate=1.5, chain=1, beamRamp=0.75)),
          reward=('a', 'w8-l1'), extra=dict(problem='phase')),
 'phasesniper': D('Phase Sniper', 'w7-l5', 'rail', 'true', 'tower', 220, [150, 220], dict(dmg=150, range=14.0, rate=0.55),
                  ('Ghost Round', 290, dict(dmg=160, range=15.0, rate=0.55, pierceCount=3)), ('Void Round', 290, dict(dmg=280, range=15.0, rate=0.5)),
                  reward=('a', 'w8-l1'), extra=dict(detects=True)),
 # World 8: The Rift Core (photon = true damage)
 'photon': D('Photon Cannon', 'w8-l1', 'ember', 'true', 'tower', 260, [175, 260], dict(dmg=150, range=11.0, rate=0.45, splash=3.0),
             ('Photon Burst', 340, dict(dmg=150, range=11.5, rate=0.48, splash=4.0)), ('Photon Lance', 340, dict(dmg=300, range=12.0, rate=0.42, splash=1.8))),
 'photonspire': D('Photon Spire', 'w8-l2', 'tesla', 'true', 'tower', 270, [180, 270], dict(dmg=70, range=10.0, rate=1.2, chain=4, chainRange=4.5),
                  ('Photon Web', 350, dict(dmg=72, range=10.5, rate=1.25, chain=6, chainRange=5.0)), ('Photon Arc', 350, dict(dmg=110, range=11.0, rate=1.3, chain=2))),
 'starfall': D('Starfall Array', 'w8-l3', 'ember', 'true', 'tower', 290, [195, 290], dict(dmg=90, range=13.0, rate=0.7, splash=3.6),
               ('Meteor Rain', 370, dict(dmg=95, range=14.0, rate=0.72, splash=4.6)), ('Star Spear', 370, dict(dmg=190, range=14.0, rate=0.6, splash=2.4))),
 'nova': D('Nova Bomb', 'w8-l4', 'ember', 'true', 'tower', 300, [200, 300], dict(dmg=420, range=9.0, rate=0.16, splash=5.0),
           ('Supernova', 380, dict(dmg=460, range=9.5, rate=0.17, splash=6.0)), ('Nova Shell', 380, dict(dmg=700, range=9.5, rate=0.15, splash=3.5))),
 'fortress': D('Photon Fortress', 'w8-l5', 'ember', 'true', 'tower', 360, [240, 360], dict(dmg=600, range=30.0, rate=0.12, splash=6.0),
               ('Dawn Fortress', 450, dict(dmg=640, range=30.0, rate=0.13, splash=8.0)), ('Final Light', 450, dict(dmg=1100, range=30.0, rate=0.12, splash=4.0))),
}

def C(name, lvl, hp, speed, anchor, shards, **traits):
    return dict(name=name, first=lvl, hp=hp, speed=speed, anchor=anchor, shards=shards, **traits)

NEW_CR = {
 # World 3 remaining (WORLD3-PLAN.md)
 'miststalker': C('Mist Stalker', 'w3-l4', 120, 1.5, 2, 5, camo=True),
 'avalancheram': C('Avalanche Ram', 'w3-l4', 230, 1.9, 3, 7, armor=0.45, slowResist=0.5, gravityResist=0.8),
 'stormhawk': C('Storm Hawk', 'w3-l5', 55, 2.8, 1, 2, flying=True),
 'icegargoyle': C('Ice Gargoyle', 'w3-l5', 260, 1.1, 3, 8, flying=True, armor=0.4),
 'frostwyrm': C('The Frostfang Wyrm', 'w3-l6', 2200, 0.6, 12, 80, isBoss=True, flying=True, armor=0.4, slowResist=0.6, gravityResist=0.95),
 'frostwitch': C('Frost Witch', 'w3-l6', 180, 1.1, 3, 8, shieldsOthers=True, slowResist=0.4),
 # World 4
 'reefcrab': C('Reef Crab', 'w4-l1', 300, 0.95, 3, 7, armor=0.5, fireResist=0.3),
 'gullswarm': C('Gull Swarm', 'w4-l1', 40, 2.6, 1, 1, flying=True),
 'mirrorcrab': C('Mirror Crab', 'w4-l2', 280, 1.0, 3, 7, armor=0.35, laserResist=1.0),
 'deeplurker': C('Deep Lurker', 'w4-l2', 1100, 0.55, 6, 20, armor=0.2, slowResist=0.4, gravityResist=0.8),
 'siren': C('Siren', 'w4-l3', 170, 1.2, 2, 6, healer=0.04, healRadius=3.0),
 'tiderunner': C('Tide Runner', 'w4-l3', 100, 2.6, 1, 3, slowResist=0.5),
 'barnaclebrute': C('Barnacle Brute', 'w4-l4', 360, 0.85, 4, 10, armor=0.5, regen=0.05),
 'jellydrifter': C('Jelly Drifter', 'w4-l4', 140, 1.3, 2, 4, flying=True, electricResist=1.0),
 'leviathan': C('The Leviathan', 'w4-l5', 3200, 0.5, 14, 90, isBoss=True, armor=0.5, fireResist=0.3, slowResist=0.6, gravityResist=0.95),
 'piratewraith': C('Pirate Wraith', 'w4-l5', 190, 1.6, 2, 6, flying=True, camo=True, arrowResist=0.4),
 # World 5
 'magmaslug': C('Magma Slug', 'w5-l1', 380, 0.8, 3, 9, fireResist=1.0, regen=0.05),
 'ashimp': C('Ash Imp', 'w5-l1', 70, 2.7, 1, 2, flying=True, fireResist=1.0),
 'lavadrake': C('Lava Drake', 'w5-l2', 320, 1.3, 3, 9, flying=True, armor=0.45, fireResist=0.6),
 'cinderswarm': C('Cinder Swarm', 'w5-l2', 60, 2.2, 1, 1, fireResist=1.0),
 'obsidianknight': C('Obsidian Knight', 'w5-l3', 420, 0.95, 4, 10, arrowResist=1.0, armor=0.3, shielded=True),
 'smokephantom': C('Smoke Phantom', 'w5-l3', 170, 1.6, 2, 5, camo=True, fireResist=0.5),
 'rockcharger': C('Rock Charger', 'w5-l4', 340, 2.0, 3, 8, armor=0.45, charges=True, slowResist=0.5),
 'emberhound': C('Ember Hound', 'w5-l4', 110, 2.4, 1, 3, fireResist=0.6),
 'ashtitan': C('The Ashfall Titan', 'w5-l5', 4600, 0.45, 16, 110, isBoss=True, armor=0.55, fireResist=0.5, slowResist=0.6, gravityResist=0.95),
 'fireelemental': C('Fire Elemental', 'w5-l5', 260, 1.3, 3, 7, fireResist=1.0, frostWeak=2.0),
 # World 6
 'skyglider': C('Sky Glider', 'w6-l1', 160, 2.2, 2, 4, flying=True),
 'hoverbot': C('Hover Bot', 'w6-l1', 300, 1.3, 3, 7, machine=True, shielded=True),
 'jettrooper': C('Jet Trooper', 'w6-l2', 200, 2.4, 2, 5, flying=True, armor=0.25),
 'riotmech': C('Riot Mech', 'w6-l2', 520, 0.9, 4, 12, armor=0.4, shielded=True, machine=True),
 'cloudray': C('Cloud Ray', 'w6-l3', 240, 1.5, 2, 6, flying=True, camo=True),
 'stormmech': C('Storm Mech', 'w6-l3', 480, 1.0, 4, 11, electricResist=1.0, armor=0.35, machine=True),
 'airship': C('Airship', 'w6-l4', 1300, 0.6, 6, 25, flying=True, armor=0.3, splitsInto=('jettrooper', 3)),
 'gundrone': C('Gun Drone', 'w6-l4', 220, 1.6, 2, 6, flying=True, disables=True),
 'overlord': C('The Skyport Overlord', 'w6-l5', 6200, 0.45, 18, 130, isBoss=True, armor=0.4, shielded=True, slowResist=0.6, gravityResist=0.95),
 'gunship': C('Escort Gunship', 'w6-l5', 600, 1.0, 4, 14, flying=True, armor=0.4),
 # World 7
 'vaultguardian': C('Vault Guardian', 'w7-l1', 620, 0.9, 4, 13, arrowResist=1.0, physResist=0.6, armor=0.3),
 'tombswarm': C('Tomb Swarm', 'w7-l1', 80, 2.2, 1, 1),
 'runegolem': C('Rune Golem', 'w7-l2', 700, 0.8, 5, 15, shielded=True, shieldRegrows=True, armor=0.3),
 'glyphwisp': C('Glyph Wisp', 'w7-l2', 140, 2.6, 1, 3, camo=True),
 'gildedbeetle': C('Gilded Beetle', 'w7-l3', 560, 0.9, 4, 12, armor=0.65),
 'crystalspider': C('Crystal Spider', 'w7-l3', 260, 1.6, 2, 6, laserResist=1.0, splitsInto=('tombswarm', 3)),
 'sandwraith': C('Sand Wraith', 'w7-l4', 300, 1.4, 3, 8, phase=True),
 'shadowtwin': C('Shadow Twin', 'w7-l4', 280, 1.5, 2, 7, camo=True, splitsInto=('glyphwisp', 2)),
 'vaultkeeper': C('The Vault Keeper', 'w7-l5', 8200, 0.42, 20, 150, isBoss=True, armor=0.55, shielded=True, slowResist=0.65, gravityResist=0.95),
 'vaultdrake': C('Vault Drake', 'w7-l5', 420, 1.3, 3, 10, flying=True, phase=True),
 # World 8
 'riftwraith': C('Rift Wraith', 'w8-l1', 420, 1.4, 3, 9, phase=True),
 'voidhulk': C('Void Hulk', 'w8-l1', 1500, 0.6, 6, 26, armor=0.55, slowResist=0.5),
 'nullswarm': C('Null Swarm', 'w8-l2', 120, 2.3, 1, 2, electricResist=1.0),
 'mirrorknight': C('Mirror Knight', 'w8-l2', 700, 0.9, 4, 14, laserResist=1.0, shielded=True, armor=0.4),
 'rifthydra': C('Rift Hydra', 'w8-l3', 900, 0.9, 4, 18, splitsInto=('nullswarm', 3)),
 'shadelord': C('Shade Lord', 'w8-l3', 600, 1.2, 4, 14, camo=True, shielded=True),
 'riftleech': C('Rift Leech', 'w8-l4', 380, 1.4, 2, 9, disables=True),
 'prismdrake': C('Prism Drake', 'w8-l4', 560, 1.3, 3, 12, flying=True, laserResist=1.0, armor=0.3),
 'heartrift': C('The Heart of the Rift', 'w8-l5', 12000, 0.38, 25, 200, isBoss=True, armor=0.5, shielded=True, slowResist=0.7, gravityResist=0.95),
 'riftchampion': C('Rift Champion', 'w8-l5', 900, 1.1, 5, 18, armor=0.45, shielded=True),
}

# Per planned level: name, problem it teaches, the answer, the one new mechanic, signature rush, map note.
LEVELS = [
 ('w3-l4', 'Mistveil Gorge', 'Camo: creatures you cannot target', 'Sentinel Lens ring lets every tower see them', 'camo', 'Mist Stalkers', 'one opening'),
 ('w3-l5', 'The Silver Crown', 'Flier flocks and armored fliers', 'Flak Cannon for flocks; Rail or Seeker Flak for gargoyles', 'air-only tower', 'Storm Hawk flock', 'one opening, longest road'),
 ('w3-l6', 'Frostfang Lair (boss)', 'A flying boss with a shield-giving witch', 'Flamethrower clears witches on the ground; Rail and Flak on the Wyrm', 'shield aura', 'Wyrm plus witches', 'one opening'),
 ('w4-l1', 'Saltglass Shore', 'Two rift openings; gull flocks', 'Harpoon Gun (extra damage to fliers; Anchor Harpoon pierces armor) or Overcharge Beam (pierces armor, hits fliers); towers between both roads', 'two openings', 'Gull flock', 'two openings'),
 ('w4-l2', 'The Mirror Shoals', 'Laser-proof crabs; one huge Lurker', 'Laser Turret melts the Lurker; Mortar later, Rail or Ember on Mirror Crabs', 'laser resist', 'Lurker pair', 'two openings'),
 ('w4-l3', 'Siren Reef', 'Healers that undo your damage; fast runners', 'Mortar from long range on Sirens; Frost or Net on runners', 'healer aura', 'Siren choir with runners', 'two openings'),
 ('w4-l4', 'Barnacle Wreck', 'Armored healers that regrow; shock-proof jellies', 'Poison Fog or Acid Sprayer stop regen and strip armor; Overcharge Beam or Anchor Harpoon pierce it; Archer or Harpoon for jellies', 'none (regen + armor combo)', 'Brute wall', 'two openings'),
 ('w4-l5', 'The Leviathan Deep (boss)', 'A huge armored boss; camo flying wraiths', 'Grounding Nets pull wraiths down for ground towers; Net slows the boss; Lens for wraiths', 'boss spawns from the second opening', 'Leviathan', 'two openings'),
 ('w5-l1', 'Cinder Gate', 'Fireproof slugs and imps (Ember useless)', 'Cryo Cannon; Rail and Archer', 'none (fireproof)', 'Slug line', 'one or two openings'),
 ('w5-l2', 'Lava Steps', 'Armored drakes in the air', 'Rocket Launcher hits fliers with blast', 'none', 'Drake flight', 'two openings'),
 ('w5-l3', 'Obsidian Hall', 'Shielded knights immune to arrows; camo phantoms', 'Prism chains break shields; Lens for phantoms', 'shields (block 80% until broken)', 'Knight column', 'two openings'),
 ('w5-l4', 'Charger Ridge', 'Chargers that sprint past towers', 'Shock Trap stuns on the trail', 'charge (sprints when hit)', 'Charger stampede', 'two openings'),
 ('w5-l5', 'Titan Forge (boss)', 'Huge fire-resistant boss; elementals weak to frost', 'Plasma Cannon; Cryo for elementals', 'boss', 'Titan', 'three openings'),
 ('w6-l1', 'Skyport Docks', 'Fast gliders and shielded bots everywhere', 'Drone Bay reaches the whole map', 'machines', 'Glider squadron', 'two openings'),
 ('w6-l2', 'Hangar Nine', 'Riot mechs that shrug off small hits', 'Sonic Cannon pushes them back into your kill zone', 'push back', 'Mech line', 'two openings'),
 ('w6-l3', 'Cloud Deck', 'Camo fliers; shock-proof mechs', 'Radar Tower reveals a huge ring', 'none (camo + flying)', 'Ray flock', 'three openings'),
 ('w6-l4', 'Storm Gantry', 'Airships that drop troopers; drones that jam towers', 'Missile Silo strikes anywhere', 'tower jamming', 'Airship fleet', 'three openings'),
 ('w6-l5', 'Overlord Spire (boss)', 'Shielded flying fortress boss', 'Orbital Laser from the sky', 'boss', 'Overlord', 'three openings'),
 ('w7-l1', 'Vault Gate', 'Guardians that ignore arrows and blades', 'Chrono slows swarms; Laser or Rail for guardians', 'none', 'Tomb swarm', 'two openings'),
 ('w7-l2', 'Rune Hall', 'Shields that grow back; camo wisps', 'Arc Lance keeps shields down', 'regrowing shield', 'Rune Golem march', 'two openings'),
 ('w7-l3', 'Gilded Crypt', 'Max-armor beetles; laser-proof spiders that split', 'Nanite Hive eats armor', 'none', 'Beetle wall', 'three openings'),
 ('w7-l4', 'Shifting Sands', 'Phase wraiths only lasers can hurt', 'Ion Beam', 'phase', 'Wraith tide', 'three openings'),
 ('w7-l5', 'Keeper Throne (boss)', 'Vault Keeper and phasing drakes', 'Phase Sniper sees camo and hits phase', 'boss', 'Vault Keeper', 'three openings'),
 ('w8-l1', 'Rift Edge', 'Phase wraiths and void hulks', 'Photon Cannon hits everything', 'none (photon)', 'Hulk pair', 'three openings'),
 ('w8-l2', 'Null Field', 'Shock-proof swarms and mirror knights', 'Photon Spire', 'none', 'Null swarm', 'three openings'),
 ('w8-l3', 'Hydra Pools', 'Hydras that split; camo shade lords', 'Starfall Array plus Lens or Radar', 'none', 'Hydra rush', 'three openings'),
 ('w8-l4', 'Leech Hollow', 'Leeches that weaken towers; mirror drakes', 'Nova Bomb on leech packs', 'tower weakening', 'Leech swarm', 'three openings'),
 ('w8-l5', 'Heart of the Rift (final boss)', 'Everything at once', 'Everything the student has learned', 'final boss', 'The Heart', 'four openings'),
]

# Mix for planned levels: share of wave health by creature. New creatures carry the level's problem.
def mix(level_id, built_last):
    news = [k for k, c in NEW_CR.items() if c['first'] == level_id]
    boss = [k for k in news if NEW_CR[k].get('isBoss')]
    reg = [k for k in news if not NEW_CR[k].get('isBoss')]
    m = {}
    if boss:
        m[boss[0]] = 0.25
    for k in reg:
        m[k] = 0.22
    rest = 1 - sum(m.values())
    olds = [k for k in built_last if k not in m][-4:]
    for k in olds:
        m[k] = m.get(k, 0) + rest / len(olds)
    return m
