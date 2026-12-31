# Cutscene scripts

Written December 13, 2026 (Claude, Sonnet). Source: `tools/cutscenes/scripts_source.py`; run `tools/cutscenes/build.py` to rebuild this page and `studio-code/S-558/cutsceneScripts.ts` (World 5 added Dec 27, Worlds 6 to 8 added Dec 29). Mr. Scott reads and approves the words here; the Studio keeps the pictures.

## How these scenes work

- The Rift Warden speaks every line (the Leda recording). Each beat has one voice line and two captions that follow the voice. The Spanish line under a caption comes from the same beat.
- Every level has an opening (two beats), a victory (two beats) and a defeat (one beat). **The eight boss levels (the last level of each world) have no victory scene.** A short video plays after a boss win.
- Each victory points to the next level's place and the one creature or tower to watch for. The opening of the next level opens with its own new tower and creatures. World openings (the first level of Worlds 2 to 8) welcome the student to the world, because the boss victory before them is now the animated scene.
- Defeat lines give one real fix for what likely beat the student. **A defeat never says the locks are saved:** the game clears a level's locks at the start of every attempt.
- Letters a voice reads badly are spelled with spaces in the voice line (s h, c k, w r). The captions use plain letters.
- Level 1's spotlight tutorial has its own voice. Its opening here plays before it.

## What was checked and changed

I checked every scene against the game as it is now (the creatures, towers, locks and rules in the Studio code at 7dd3418). Findings:

1. **Nine levels had no voice at all** (W3-L2 to W4-L5): one caption each and an empty voice line, so the player showed the voice message. All written new. W3-L1 to W4-L1 and the missing W1 and W2 clips are recorded in the audio prompts.
2. **Frost Totems cannot hit fliers**, but the W1-L3 opening and defeat, and the W2-L3 defeat, told students to use them against bats and Shriekers. Fixed.
3. **The Bramble Stalker resists frost**, but the W1-L2 defeat said to pair Frost Totems with the Ember Cannon. Fixed.
4. **Three defeat lines said the locks are saved** (W1-L1, W2-L4, W2-L5). The game clears them on every attempt. Fixed; W1-L1's clip was already recorded and is replaced.
5. **Old map details I could not confirm** (the center hairpin, center pads, the central island, the rune circle, the center viaduct bend) are gone. The traced maps changed since those lines were written.
6. W1-L4's second victory line did not mention the Tesla Spire it unlocks. Added. W2-L4's opening called Forge Weavers cloaked. Removed. W3-L1's victory praised a custom tower layout instead of the silent e reads. Fixed.
7. **The repeat.** Not a script problem. The scene player restarted its voice line whenever the app redrew (for example when the voice picker opens). S-227 fixes it.

Beats marked **kept** are copied from the Studio unchanged. Beats marked **new** are written here. A recorded mark means the clip already exists in the Studio's `tts-cache` folder.

## W1-L1 Thornwood Edge

**Level facts.** Wisps and Thornbacks. Archer, Frost, Spike, Golem. Locks short a and short i. Level 1 is the spotlight tutorial. Reward: Ember Cannon.

**Check.** Opening and victory are accurate. Defeat said every forged word still counts on the locks, but each new attempt clears that level's locks (clearPatternLocks at battle start). Rewritten.

**Opening**

- `l01-open-v2-1` (kept, recorded)
  - Voice: Runner, we have a breach at Thornwood Edge. Rift Wisps and Thornbacks are pouring down the trail toward our Anchor. Read words in the Rune Forge to power our crystals.
  - Captions: Breach at Thornwood Edge. Rift Wisps and Thornbacks are pushing down the trail. | Read words in the Rune Forge to charge our crystals.
  - Spanish: Brecha en el Borde Espinoso. Los Espectros y Espinosos avanzan por el sendero. | Lee palabras en la Forja de Runas para cargar nuestros cristales.
- `l01-open-v2-2` (kept, recorded)
  - Voice: You have four defenses ready to deploy. Place Archer Towers and Frost Totems on any open ground beside the trail. Drop Spike Pits and Stone Golems anywhere along the dirt path to hold the line.
  - Captions: Four defenses ready: place Archer Towers and Frost Totems on any open ground beside the trail. | Drop Spike Pits and Stone Golems anywhere along the dirt path to hold the line.
  - Spanish: Cuatro defensas listas: coloca Torres de Arqueros y Tótems de Escarcha en cualquier terreno abierto junto al camino. | Pon Fosos de Púas y Gólems de Piedra en cualquier parte del camino para detener la oleada.
- `l01-open-v2-3` (kept, recorded)
  - Voice: Fill both Rift Locks on the left with clean short a and short i reads to unlock the final wave. When your top bar powers charge, fire Rally, Meteor, or Freeze. Ready, Runner? Let us hold the edge.
  - Captions: Fill both Rift Locks on the left with clean short a and short i reads. | Fire Rally, Meteor, and Freeze on the top bar when charged. Ready, Runner?
  - Spanish: Llena los dos Candados de la Grieta a la izquierda con lecturas claras de "a" e "i" cortas. | Activa Impulso, Meteoro y Congelar en la barra superior cuando estén cargados. ¿Listo?

**Victory**

- `l01-vic-v2-1` (kept, recorded)
  - Voice: First rift sealed. Solid work, Runner. Holding this border unlocked heavy firepower for your armory: the Ember Cannon is now yours, and the road to Bramble Crossing is open.
  - Captions: First rift sealed! Solid work, Runner. | Unlocked: Ember Cannon added to your armory. Bramble Crossing is open.
  - Spanish: ¡Primera grieta sellada! Gran trabajo, Corredor. | Desbloqueado: Cañón de Brasas añadido a tu arsenal. El Cruce Espinoso está abierto.
- `l01-vic-v2-2` (kept, recorded)
  - Voice: Those were only scouts at the treeline. Something much larger is waking up deeper in the woods. Catch your breath. We push into Bramble Crossing next.
  - Captions: Those were only scouts. Something bigger is waking deeper in the woods. | Level Clear. Bramble Crossing awaits.
  - Spanish: Esos eran solo exploradores. Algo más grande despierta en lo profundo del bosque. | Nivel completado. El Cruce Espinoso te espera.

**Defeat**

- `l01-def-v3-1` (new, recorded)
  - Voice: The Anchor took too many hits, and the rift pushed through. Shake it off, Runner. Each word you read made you stronger. Let us reset the line and try again.
  - Captions: The Anchor took too many hits, and the rift pushed through. Shake it off, Runner. | Each word you read made you stronger. Let us reset the line and try again.
  - Spanish: El Ancla recibió demasiados golpes y la grieta logró pasar. Ánimo, Corredor. | Cada palabra que leíste te hizo más fuerte. Reorganicemos la defensa e intentémoslo de nuevo.

## W1-L2 Bramble Crossing

**Level facts.** Bramble Stalkers (fast, frost barely slows them). New: Ember Cannon. Locks short o and short u.

**Check.** Opening and victory accurate. Defeat told the student to pair Frost Totems with an Ember Cannon, but frost barely slows Stalkers. Rewritten.

**Opening**

- `l02-open-v1-1` (kept, recorded)
  - Voice: Welcome to Bramble Crossing, Runner. A fresh rift tore open above the ravine, and tough Bramble Stalkers are charging straight for our timber bridge.
  - Captions: Bramble Crossing is under attack. Tough Bramble Stalkers are charging the bridge. | Hold the gorge before they cross into our Anchor camp.
  - Spanish: El Cruce Espinoso está bajo ataque. Los Acechadores cargan hacia el puente. | Defiende el desfiladero antes de que crucen hacia nuestro campamento.
- `l02-open-v1-2` (kept, recorded)
  - Voice: Your new Ember Cannon is live on the build bar. Place it near the bridge choke to blast packed waves with splash fire. Fill the short o and short u Rift Locks to unlock the final push.
  - Captions: Ember Cannon unlocked: place it by the bridge to blast packed waves with splash fire. | Fill the short o and short u Rift Locks to unlock the Final Wave.
  - Spanish: Cañón de Brasas desbloqueado: colócalo junto al puente para frenar grupos con fuego. | Llena los candados de "o" y "u" cortas para desbloquear la Oleada Final.

**Victory**

- `l02-vic-v1-1` (kept, recorded)
  - Voice: Bramble Crossing is secure! Your Ember Cannons and clean short o and short u reads shattered the breach before the Stalkers could take the bridge.
  - Captions: Bramble Crossing is secure! The bridge and Anchor held strong. | Clean short o and short u reads sealed the gorge rift.
  - Spanish: ¡El Cruce Espinoso está a salvo! El puente y el Ancla resistieron firmes. | Tus lecturas limpias de "o" y "u" cortas sellaron la grieta del cañón.
- `l02-vic-v1-2` (kept, recorded)
  - Voice: Look past the treeline. Ancient stone ruins are glowing through the mist, and the Thornking knows we are coming. Rest up, Runner. Hollow Bridge is next.
  - Captions: Ancient ruins glow beyond the mist. The Thornking knows we are coming. | Level 2 Clear. Road to Hollow Bridge unlocked.
  - Spanish: Ruinas antiguas brillan tras la niebla. El Rey Espina sabe que avanzamos. | Nivel 2 completado. Camino al Puente Hueco desbloqueado.

**Defeat**

- `l02-def-v3-1` (new, recorded)
  - Voice: The Stalkers broke across the bridge and cracked our Anchor. Keep your head up, Runner. Frost barely slows them. Build Ember Cannons and Archer Towers near a bend, and try again.
  - Captions: The Stalkers broke across the bridge and cracked our Anchor. Keep your head up, Runner. | Frost barely slows them. Build Ember Cannons and Archer Towers near a bend, and try again.
  - Spanish: Los Acechadores cruzaron el puente y dañaron el Ancla. Ánimo, Corredor. | El hielo casi no los frena. Construye Cañones de Brasas y Torres de Arqueros junto a una curva e inténtalo de nuevo.

## W1-L3 Hollow Bridge

**Level facts.** Rift Bats fly over Spike Pits and Golems. Archers shoot them down. Frost Totems cannot hit fliers (hitsAir is off). Locks short e and short i.

**Check.** Opening line 2 and the defeat said Frost Totems drop bats out of the sky. In the game a Frost Totem cannot hit a flier. Both rewritten.

**Opening**

- `l03-open-v1-1` (kept, recorded)
  - Voice: We reached Hollow Bridge, Runner. Fast Rift Bats are pouring straight out of the gorge, and they fly clean over floor spikes and Stone Golems.
  - Captions: (the voice line is shown in full)
  - Spanish: Murciélagos de la Grieta salen volando del desfiladero. | Vuelan directo por encima de los Fosos de Púas y los Gólems de Piedra.
- `l03-open-v2-2` (new, recorded)
  - Voice: Archer Towers shoot the bats down, so line the bridge with them. Frost Totems cannot hit fliers, so keep them for the ground. Watch short e and short i closely in the Forge to seal this crossing.
  - Captions: Archer Towers shoot the bats down, so line the bridge with them. Frost Totems cannot hit fliers, so keep them for the ground. | Watch short e and short i closely in the Forge to seal this crossing.
  - Spanish: Las Torres de Arqueros derriban a los murciélagos. Los Tótems de Escarcha no alcanzan a los voladores. | Fíjate bien en la "e" y la "i" cortas en la Forja para sellar este cruce.

**Victory**

- `l03-vic-v1-1` (kept, recorded)
  - Voice: Hollow Bridge is clear! Your sharp short e and short i reads kept the skies locked down across the whole gorge.
  - Captions: (the voice line is shown in full)
  - Spanish: ¡El Puente Hueco está despejado! Los cielos sobre el cañón están seguros. | Tus lecturas precisas de "e" e "i" cortas mantuvieron la línea.
- `l03-vic-v1-2` (kept, recorded)
  - Voice: Just past the stone arch lie the Sunless Ruins. Every short vowel lock is firing at once down there, and strange crystal creatures are splitting apart in the courtyard.
  - Captions: (the voice line is shown in full)
  - Spanish: Adelante están las Ruinas Sin Sol, donde se combinan las cinco vocales cortas. | Prepárate para los Divisores de Cristal en el patio.

**Defeat**

- `l03-def-v2-1` (new, recorded)
  - Voice: The Rift Bats slipped past our line and hit the Anchor. Shake it off, Runner. Frost Totems cannot hit fliers. Build two or three Archer Towers near the bridge, and try again.
  - Captions: The Rift Bats slipped past our line and hit the Anchor. Shake it off, Runner. | Frost Totems cannot hit fliers. Build two or three Archer Towers near the bridge, and try again.
  - Spanish: Los murciélagos de la Grieta pasaron nuestra línea y golpearon el Ancla. Ánimo, Corredor. | Los Tótems de Escarcha no alcanzan a los voladores. Construye dos o tres Torres de Arqueros junto al puente e inténtalo de nuevo.

## W1-L4 Sunless Ruins

**Level facts.** Rift Splitters burst into two Wisps. All five short vowels. Reward: Tesla Spire (used in W1-L5).

**Check.** Opening and first victory line accurate. Second victory line did not say the Tesla Spire is now unlocked. Defeat named a rune circle on the map that I could not confirm. Both rewritten.

**Opening**

- `l04-open-v1-1` (kept, recorded)
  - Voice: We are deep inside the Sunless Ruins now. Heavy Rift Splitters are marching out of the temple gate, and each one bursts into two fast Rift Wisps when it shatters.
  - Captions: (the voice line is shown in full)
  - Spanish: Los Divisores de Grieta marchan desde el portal del templo. | Cada Divisor se parte en dos Espectros al ser derrotado.
- `l04-open-v1-2` (kept, recorded)
  - Voice: Keep Ember Cannons and Spike Pits behind your front line to wipe out the split wisps fast. All five short vowels are live in the Forge now. Fill every lock to break through to the Thornking.
  - Captions: (the voice line is shown in full)
  - Spanish: Los Cañones de Brasas y Fosos de Púas eliminan rápido a los espectros divididos. | Las cinco vocales cortas están activas en la Forja de Runas.

**Victory**

- `l04-vic-v1-1` (kept, recorded)
  - Voice: All five short vowels locked down, and the Sunless Ruins are ours! Every single Splitter wave shattered before reaching the Anchor.
  - Captions: (the voice line is shown in full)
  - Spanish: ¡Las cinco vocales cortas dominadas! Las Ruinas Sin Sol están libres. | Solo queda una barrera más en el Bosque Espinoso.
- `l04-vic-v2-2` (new, recorded)
  - Voice: Beyond the ruins lies the Thornking's Heart. Ironbark Brutes guard the root causeway, and the Thornking himself is waking. You earned the Tesla Spire for this fight. Ready your best towers, Runner. This is the last stand of World One.
  - Captions: Beyond the ruins lies the Thornking's Heart. Ironbark Brutes guard the root causeway, and the Thornking himself is waking. | You earned the Tesla Spire for this fight. Ready your best towers, Runner. This is the last stand of World One.
  - Spanish: Más allá de las ruinas está el Corazón del Rey Espina. Los Brutos de Corteza vigilan el puente de raíces y el Rey Espina despierta. | Ganaste la Aguja Tesla para esta batalla. Prepara tus mejores torres, Corredor. Es la última batalla del Mundo 1.

**Defeat**

- `l04-def-v2-1` (new, recorded)
  - Voice: Those split wisps slipped past the courtyard and hit the Anchor. Keep your chin up, Runner. Put Ember Cannons where the road bends and back them with Spike Pits. Try again.
  - Captions: Those split wisps slipped past the courtyard and hit the Anchor. Keep your chin up, Runner. | Put Ember Cannons where the road bends and back them with Spike Pits. Try again.
  - Spanish: Los espectros divididos pasaron el patio y golpearon el Ancla. Ánimo, Corredor. | Pon Cañones de Brasas donde el camino se curva y apóyalos con Fosos de Púas. Inténtalo de nuevo.

## W1-L5 Thornking's Heart (boss)

**Level facts.** Ironbark Brutes, Splitters, the Thornking. New: Tesla Spire. All five short vowels. No Rift Seal in World 1.

**Check.** Opening and defeat accurate; kept. The victory scene is removed: the boss win will trigger a short animated scene. The old victory text is kept at the bottom of this file for that scene.

**Opening**

- `l05-open-v1-1` (kept, recorded)
  - Voice: This is the heart of the Thornwood, Runner. Massive Ironbark Brutes are marching down the root bridge, and the Thornking himself is stepping through the crown portal.
  - Captions: (the voice line is shown in full)
  - Spanish: Bienvenido al Corazón del Rey Espina, la batalla final del Mundo 1. | Los Brutos de Corteza y el Rey Espina marchan hacia la ciudadela.
- `l05-open-v1-2` (kept, recorded)
  - Voice: We built our first arc-tech weapon for this fight: the Tesla Spire. Chain lightning across the swarms or push it to Overcharge Beam to melt the Thornking. Lock all five short vowels and seal World One for good.
  - Captions: (the voice line is shown in full)
  - Spanish: Nueva arma desbloqueada: la Aguja Tesla lanza rayos en cadena por tierra y aire. | Sella las cinco vocales cortas y derrota al Rey Espina para cerrar el Mundo 1.

**Victory.** None. A boss win plays its video.

**Defeat**

- `l05-def-v1-1` (kept, recorded)
  - Voice: The Thornking pushed through the citadel gate. Do not back down, Runner. Slow the Brutes on the root causeway with Frost Totems and hammer them with Sharpshooter and Inferno upgrades.
  - Captions: (the voice line is shown in full)
  - Spanish: El Rey Espina atravesó la puerta de la ciudadela. | Frena a los Brutos en el puente de raíces con Tótems de Escarcha y golpéalos con las mejoras Torre Francotiradora y Mortero Infernal.

## W2-L1 Ashgate Outpost

**Level facts.** Cinder Imps (frost slows them only a little). Locks sh and ch. Reward: next road opens (Rail Turret arrives in L2).

**Check.** Opening, victory accurate; kept. Defeat said frost line and the center hairpin; rewritten without a map place.

**Opening**

- `w2-l01-open-v1-1` (kept, recorded)
  - Voice: Welcome to the Sunken Foundry, Runner. A new breach just split the obsidian cliffs above Ashgate Outpost, and fast Cinder Imps are sprinting down the stone road in tight packs.
  - Captions: Breach at Ashgate Outpost, the border of World 2: The Sunken Foundry. | Fast Cinder Imps are sprinting down the ash road in tight packs.
  - Spanish: Brecha en el Puesto Puerta Ceniza, frontera del Mundo 2: La Fundición Hundida. | Rápidos Diablillos de Ceniza corren en grupos cerrados por el camino volcánico.
- `w2-l01-open-v1-2` (kept, recorded)
  - Voice: Cinder Imps shrug off half of frost slows, so bring your full World One roster: chain lightning with Tesla Spires and blast clusters with Ember Cannons. Lock sh and ch digraphs in the Forge to seal the gate.
  - Captions: Cinder Imps resist half of slows. Use Tesla Spires and Ember Cannons against packs. | Fill the sh and ch Rift Locks in the Forge to unlock the Final Wave.
  - Spanish: Los Diablillos resisten la mitad del frío. Usa Agujas Tesla y Cañones de Brasas contra grupos. | Llena los candados de "sh" y "ch" en la Forja para abrir la Oleada Final.

**Victory**

- `w2-l01-vic-v1-1` (kept, recorded)
  - Voice: Ashgate Outpost is ours, Runner! Your clean sh and ch reads locked the fissure down before the Cinder Imps could torch the Anchor.
  - Captions: Ashgate Outpost is secure! The Cinder Imp breach is sealed. | Clean sh and ch digraph reads held the foundry border.
  - Spanish: ¡El Puesto Puerta Ceniza está seguro! La brecha de Diablillos quedó sellada. | Tus lecturas limpias de "sh" y "ch" defendieron la frontera de la fundición.
- `w2-l01-vic-v1-2` (kept, recorded)
  - Voice: Look past the iron arch. The smelters deeper in the gorge are roaring, and armored Shieldbearers are marching across Smelter Causeway. Our engineers are finishing the Rail Turret for what comes next.
  - Captions: Deeper inside the Sunken Foundry, armored Shieldbearers guard Smelter Causeway. | Next stage ahead: Smelter Causeway (Rail Turret unlock).
  - Spanish: En lo profundo de la Fundición Hundida, Portadores de Escudo protegen la Calzada. | Siguiente etapa: Calzada del Crisol (desbloqueo de Torreta Riel).

**Defeat**

- `w2-l01-def-v2-1` (new, recorded)
  - Voice: The Cinder Imps rushed past our line and cracked the Anchor. Shake it off, Runner. Frost only slows them a little. Use Archer Towers and Tesla Spires, and add Spike Pits along the bends.
  - Captions: The Cinder Imps rushed past our line and cracked the Anchor. Shake it off, Runner. | Frost only slows them a little. Use Archer Towers and Tesla Spires, and add Spike Pits along the bends.
  - Spanish: Los Diablillos de Ceniza pasaron la línea y dañaron el Ancla. Ánimo, Corredor. | El hielo solo los frena un poco. Usa Torres de Arqueros y Agujas Tesla, y añade Fosos de Púas en las curvas.

## W2-L2 Smelter Causeway

**Level facts.** Shieldbearers (shield blocks about half of most damage). New: Rail Turret and the Loadout. Locks th, wh, ck.

**Check.** Opening and victory accurate; kept. Defeat said the center viaduct bend; rewritten without a map place.

**Opening**

- `w2-l02-open-v1-1` (kept, recorded)
  - Voice: Welcome to Smelter Causeway, Runner. Heavily armored Shieldbearers are marching across the iron viaduct, and their forged shields block almost half of normal damage.
  - Captions: Armored Shieldbearers are marching across Smelter Causeway. | Their forged iron shields block nearly half of standard tower hits.
  - Spanish: Portadores de Escudo blindados marchan por el viaducto de la Calzada del Crisol. | Sus escudos de hierro reducen casi la mitad del daño normal.
- `w2-l02-open-v1-2` (kept, recorded)
  - Voice: Our foundry engineers finished the Rail Turret just in time. Its electromagnetic rounds punch straight through heavy armor. Use the Loadout button below to pick your six active defenders, and lock t h, w h, and c k in the Forge.
  - Captions: New tower unlocked: Rail Turret pierces heavy enemy armor on ground and air. | Use the Loadout picker below to customize 6 active towers, and seal th, wh, and -ck.
  - Spanish: Nueva torre lista: la Torreta Riel atraviesa armaduras pesadas por tierra y aire. | Usa el botón Loadout para elegir tus 6 defensores y sella los dígrafos "th", "wh" y "-ck".

**Victory**

- `w2-l02-vic-v1-1` (kept, recorded)
  - Voice: Smelter Causeway is clear! Your Rail Turrets punched straight through the Shieldbearer column, and your clean t h, w h, and c k reads locked the viaduct breach down tight.
  - Captions: Smelter Causeway is clear! The armored Shieldbearer column is broken. | Your sharp th, wh, and -ck reads sealed the viaduct Rift.
  - Spanish: ¡Calzada del Crisol despejada! Las Torretas Riel destrozaron la columna blindada. | Tus lecturas limpias de "th", "wh" y "-ck" sellaron la grieta del viaducto.
- `w2-l02-vic-v1-2` (kept, recorded)
  - Voice: Look past the smokestacks ahead. The high iron bridges of Ironrift Crossing are swarming with armored flying Shriekers. Keep those Rail Turrets and Tesla Spires tuned up for the skies.
  - Captions: Ahead rise the high foundry bridges of Ironrift Crossing. | Next stage ahead: Ironrift Crossing (armored Rift Shriekers + L and R blends).
  - Spanish: Adelante se alzan los puentes altos de la fundición, en el Cruce de Hierro. | Próxima etapa: Cruce de Hierro con Chilladores voladores blindados.

**Defeat**

- `w2-l02-def-v2-1` (new, recorded)
  - Voice: The Shieldbearers shrugged off our light fire and pushed through to the Anchor. Shake it off, Runner. Place a Rail Turret by a bend to punch through their shields, then upgrade it to Piercing Rail or Shatter Coil.
  - Captions: The Shieldbearers shrugged off our light fire and pushed through to the Anchor. Shake it off, Runner. | Place a Rail Turret by a bend to punch through their shields, then upgrade it to Piercing Rail or Shatter Coil.
  - Spanish: Los Portadores de Escudo resistieron el fuego ligero y llegaron al Ancla. Ánimo, Corredor. | Coloca una Torreta Riel junto a una curva para perforar sus escudos y mejórala a Riel Perforador o Bobina Rompeescudos.

## W2-L3 Ironrift Crossing

**Level facts.** Armored Rift Shriekers fly. Rail Turrets, Tesla Spires and Archers hit fliers; Frost Totems, Spikes and Golems do not. Locks bl, cl, fr, gr.

**Check.** Opening line 1 and victory accurate; kept. Opening line 2 named a central island, defeat named center pads and a Frost Totem to slow the flock; the game has no pads now and frost cannot hit fliers. Both rewritten.

**Opening**

- `w2-l03-open-v1-1` (kept, recorded)
  - Voice: Eyes up, Runner! Armored Rift Shriekers are diving straight across Ironrift Crossing. They fly right over Spike Pits and Stone Golems, and their steel plates shrug off light arrows.
  - Captions: Armored Rift Shriekers dive straight across Ironrift Crossing. | They fly over ground traps and deflect light arrows with steel plates.
  - Spanish: Chilladores de Grieta blindados descienden desde el cielo sobre el Cruce de Hierro. | Vuelan sobre los Fosos de Púas y Gólems, y sus placas de acero bloquean flechas ligeras.
- `w2-l03-open-v2-2` (new, recorded)
  - Voice: Rail Turrets and Tesla Spires can hit fliers, so build them close to the road. Archer Towers help too. Read clean b l, c l, f r, and g r blends in the Rune Forge to unlock the Final Wave.
  - Captions: Rail Turrets and Tesla Spires can hit fliers, so build them close to the road. Archer Towers help too. | Read clean bl, cl, fr, and gr blends in the Rune Forge to unlock the Final Wave.
  - Spanish: Las Torretas Riel y las Agujas Tesla alcanzan a los voladores. Constrúyelas cerca del camino. | Lee bien "bl", "cl", "fr" y "gr" en la Forja para abrir la Oleada Final.

**Victory**

- `w2-l03-vic-v1-1` (kept, recorded)
  - Voice: Ironrift Crossing is clear! The armored Shrieker flock broke apart over the gorge, and your steady blend reads kept our air grid locked tight.
  - Captions: Ironrift Crossing is clear! The armored Shriekers broke above the gorge. | Your clean bl, cl, fr, and gr reads kept the anti-air grid locked.
  - Spanish: ¡Cruce de Hierro asegurado! Los Chilladores blindados cayeron sobre el desfiladero. | Tus lecturas limpias de "bl", "cl", "fr" y "gr" mantuvieron firme la defensa aérea.
- `w2-l03-vic-v1-2` (kept, recorded)
  - Voice: Ahead stands Crucible Bastion, the last fortified gate before the Furnace Core. Catch your breath, Runner. The foundry is throwing everything it has left at us.
  - Captions: Ahead burns Crucible Bastion, the final barrier before the Furnace Core. | Level 3 cleared. Crucible Bastion lies ahead.
  - Spanish: Más allá del puente arde el Bastión del Crisol, última barrera antes del núcleo. | Nivel 3 completado. Próxima etapa: Bastión del Crisol.

**Defeat**

- `w2-l03-def-v2-1` (new, recorded)
  - Voice: The armored Shriekers slipped past the skybridge and struck the Anchor. Shake it off, Runner. Frost Totems cannot hit fliers. Put Rail Turrets and Tesla Spires near the road, and add an Archer Tower or two.
  - Captions: The armored Shriekers slipped past the skybridge and struck the Anchor. Shake it off, Runner. | Frost Totems cannot hit fliers. Put Rail Turrets and Tesla Spires near the road, and add an Archer Tower or two.
  - Spanish: Los Chilladores blindados cruzaron el puente aéreo y golpearon el Ancla. Ánimo, Corredor. | Los Tótems de Escarcha no alcanzan a los voladores. Pon Torretas Riel y Agujas Tesla cerca del camino y añade una o dos Torres de Arqueros.

## W2-L4 Crucible Bastion

**Level facts.** Forge Weavers heal and shield nearby creatures; Rail Turrets are best against them. New: Gravity Snare (pulls ground and air). Locks sp, st, nd, mp.

**Check.** Opening line 2 and victory accurate; kept. Opening line 1 said cloaked Weavers (they are not); defeat said lock progress stays banked, which is no longer true. Both rewritten.

**Opening**

- `w2-l04-open-v2-1` (new, recorded)
  - Voice: Crucible Bastion guards the gate to the Furnace Core. Forge Weavers heal the iron column and wrap their allies in shields. Take the Weavers out first. Rail Turrets are the best tool for the job.
  - Captions: Crucible Bastion guards the gate to the Furnace Core. Forge Weavers heal the iron column and wrap their allies in shields. | Take the Weavers out first. Rail Turrets are the best tool for the job.
  - Spanish: El Bastión del Crisol protege la entrada al Núcleo del Horno. Los Tejedores de Forja curan la columna de hierro y protegen a sus aliados con escudos. | Elimina primero a los Tejedores. Las Torretas Riel son lo mejor para eso.
- `w2-l04-open-v1-2` (kept, recorded)
  - Voice: Our engineers unlocked the Gravity Snare. Drop it on the trail to drag both flyers and armored foes into range, and read every sp, st, nd, and mp blend cleanly to crack their line.
  - Captions: New trap unlocked: Gravity Snare pulls ground and flying foes backward on the trail. | Fill the sp, st, nd, and mp Rift Locks to open the Final Wave.
  - Spanish: Nueva trampa desbloqueada: la Trampa de Gravedad jala hacia atrás a enemigos terrestres y voladores. | Llena los candados "sp", "st", "nd" y "mp" en la Forja para abrir la Oleada Final.

**Victory**

- `w2-l04-vic-v1-1` (kept, recorded)
  - Voice: Every Forge Weaver fell, and the Gravity Snares pinned the bastion garrison in its tracks. Your starting and ending blends stayed crisp under pressure.
  - Captions: Crucible Bastion secured! Every Forge Weaver fell. | Your clean sp, st, nd, and mp blend reads broke the bastion line.
  - Spanish: ¡Bastión del Crisol asegurado! Todos los Tejedores de Forja cayeron. | Tus lecturas limpias de "sp", "st", "nd" y "mp" quebraron la línea del bastión.
- `w2-l04-vic-v1-2` (kept, recorded)
  - Voice: The heavy gates stand open to the Furnace Core. Deep inside waits the Iron Warden. Bring your strongest loadout and get ready to seal the Sunken Foundry for good.
  - Captions: The heavy gates stand open to the Furnace Core. | World 2 Boss Finale unlocked: The Iron Warden awaits.
  - Spanish: Las grandes puertas se abren hacia el Núcleo del Horno. | Final del Mundo 2 desbloqueado: el Guardián de Hierro te espera adentro.

**Defeat**

- `w2-l04-def-v2-1` (new, recorded)
  - Voice: The Forge Weavers kept the armored column standing too long. Shake it off, Runner. Take out the Weavers first with Rail Turrets, and place a Gravity Snare at a bend to hold the column in range.
  - Captions: The Forge Weavers kept the armored column standing too long. Shake it off, Runner. | Take out the Weavers first with Rail Turrets, and place a Gravity Snare at a bend to hold the column in range.
  - Spanish: Los Tejedores de Forja mantuvieron en pie la columna blindada demasiado tiempo. Ánimo, Corredor. | Elimina primero a los Tejedores con Torretas Riel y coloca una Trampa de Gravedad en una curva para retener la columna.

## W2-L5 The Furnace Core (boss)

**Level facts.** The Iron Warden (fire and frost barely hurt it; Rail Turrets pierce its armor), Forge Weavers, Shriekers, Shieldbearers. Calls Cinder Imps. Locks sh, th, bl, st, mp.

**Check.** Opening accurate; kept. Defeat said lock progress is already saved, which is no longer true; rewritten with the real counters. The victory scene is removed for the animated scene.

**Opening**

- `w2-l05-open-v1-1` (kept, recorded)
  - Voice: We have reached the heart of the Sunken Foundry. Out of the magma rift rises the Iron Warden, armored in furnace steel and backed by Forge Weavers.
  - Captions: Boss Finale: The Iron Warden rises from the Furnace Core. | Armored in furnace steel and backed by Forge Weavers.
  - Spanish: Batalla Final: el Guardián de Hierro emerge desde el Núcleo del Horno. | Blindado con acero volcánico y respaldado por Tejedores de Forja.
- `w2-l05-open-v1-2` (kept, recorded)
  - Voice: Combine Gravity Snares, Rail Turrets, and Tesla Spires around the furnace ring. Seal all five digraph and blend locks, shatter the Iron Warden, and close this foundry rift forever.
  - Captions: Combine Gravity Snares, Rail Turrets, and Tesla Spires around the molten ring. | Seal all five World 2 locks and defeat the Iron Warden.
  - Spanish: Combina Trampas de Gravedad, Torretas Riel y Agujas Tesla alrededor del anillo de lava. | Llena los cinco candados del Mundo 2 y derrota al Guardián de Hierro.

**Victory.** None. A boss win plays its video.

**Defeat**

- `w2-l05-def-v2-1` (new, recorded)
  - Voice: The Iron Warden takes serious firepower to bring down. Shake it off, Runner. Rail Turrets pierce his armor, and fire and frost barely hurt him. Keep fast towers ready for the Cinder Imps he calls.
  - Captions: The Iron Warden takes serious firepower to bring down. Shake it off, Runner. | Rail Turrets pierce his armor, and fire and frost barely hurt him. Keep fast towers ready for the Cinder Imps he calls.
  - Spanish: El Guardián de Hierro requiere mucha potencia de fuego. Ánimo, Corredor. | Las Torretas Riel perforan su armadura, y el fuego y el hielo casi no le hacen daño. Ten torres rápidas listas para los Diablillos de Ceniza que llama.

## W3-L1 Dawnbreak Terrace

**Level facts.** Gale Wraiths dash in bursts; cold stops the dash. Towers go anywhere on open ground. Locks a_e, i_e.

**Check.** Opening kept (captions were empty, so the voice line shows in full). Victory said custom tower layout, which is not what the level teaches; defeat named the hairpin. Rewritten.

**Opening**

- `w3-l01-open-v1-1` (kept, recorded)
  - Voice: Welcome to the Silver Spires, Runner. High above the clouds, Dawnbreak Terrace is under attack by Gale Wraiths that ride bursts of wind straight down the mountain road.
  - Captions: (the voice line is shown in full)
  - Spanish: Bienvenido al Mundo 3: Las Agujas de Plata. | Espectros de Vendaval avanzan con ráfagas súbitas de viento por el sendero de montaña.
- `w3-l01-open-v1-2` (kept, recorded)
  - Voice: Watch for silent e in the Rune Forge. It makes the vowel say its long name. Lock in long a and long i to seal Dawnbreak Terrace.
  - Captions: (the voice line is shown in full)
  - Spanish: Busca la e muda en la Forja de Runas. | Domina las vocales largas con e muda ("a_e" e "i_e") para sellar la Terraza del Alba.

**Victory**

- `w3-l01-vic-v2-1` (new, recorded)
  - Voice: Dawnbreak Terrace is clear! A cold Gale Wraith cannot dash, and your towers broke every wind burst. Your silent e reads locked in long a and long i. Well done, Runner.
  - Captions: Dawnbreak Terrace is clear! A cold Gale Wraith cannot dash, and your towers broke every wind burst. | Your silent e reads locked in long a and long i. Well done, Runner.
  - Spanish: ¡Terraza del Alba asegurada! Un Espectro de Vendaval frío no puede lanzarse, y tus torres frenaron cada ráfaga. | Tus lecturas con e muda sellaron la "a" y la "i" largas. Bien hecho, Corredor.
- `w3-l01-vic-v2-2` (new, recorded)
  - Voice: The mountain road climbs on to Stonewatch Pass. Rest your voice, Runner. Even higher peaks are waiting.
  - Captions: The mountain road climbs on to Stonewatch Pass. Rest your voice, Runner. | Even higher peaks are waiting.
  - Spanish: El camino de la montaña sigue hacia el Paso de la Atalaya de Piedra. Descansa la voz, Corredor. | Cumbres aún más altas nos esperan.

**Defeat**

- `w3-l01-def-v2-1` (new, recorded)
  - Voice: Those Gale Wraiths dashed right past our outer bend. Shake it off, Runner. Cold stops their dash. Put a Frost Totem and a Gravity Snare on a bend to shut down their wind bursts.
  - Captions: Those Gale Wraiths dashed right past our outer bend. Shake it off, Runner. | Cold stops their dash. Put a Frost Totem and a Gravity Snare on a bend to shut down their wind bursts.
  - Spanish: Los Espectros de Vendaval cruzaron la curva exterior con su impulso de viento. Ánimo, Corredor. | El frío detiene su impulso. Pon un Tótem de Escarcha y una Trampa de Gravedad en una curva para frenar sus ráfagas.

## W3-L2 Stonewatch Pass

**Level facts.** Crag Trolls heal very fast (fire and acid stop it). Granite Shellbacks (stone shell). New: Acid Sprayer (melts armor, ground only). Locks o_e with a_e, i_e review. Road climbs in switchbacks.

**Check.** No scene had a voice line (one caption each, empty voice, so the voice message showed). All new.

**Opening**

- `w3-l02-open-v2-1` (new, recorded)
  - Voice: Stonewatch Pass, Runner. The road climbs the mountain in tight switchbacks, and Crag Trolls are marching down it. Trolls heal themselves in seconds. Fire and acid stop the healing.
  - Captions: Stonewatch Pass, Runner. The road climbs the mountain in tight switchbacks, and Crag Trolls are marching down it. | Trolls heal themselves in seconds. Fire and acid stop the healing.
  - Spanish: El Paso de la Atalaya de Piedra, Corredor. El camino sube la montaña en curvas cerradas y los Crag Trolls bajan por él. | Los Trolls se curan en segundos. El fuego y el ácido detienen la curación.
- `w3-l02-open-v2-2` (new, recorded)
  - Voice: Your new Acid Sprayer melts armor, so every tower hits the Granite Shellbacks at full power. Build inside the hairpin turns to reach the road twice. Read silent e with long o, and keep long a and long i sharp.
  - Captions: Your new Acid Sprayer melts armor, so every tower hits the Granite Shellbacks at full power. Build inside the hairpin turns to reach the road twice. | Read silent e with long o, and keep long a and long i sharp.
  - Spanish: Tu nuevo Rociador de Ácido derrite la armadura, así que todas las torres golpean a los Granite Shellbacks con toda su fuerza. Construye dentro de las curvas cerradas para alcanzar el camino dos veces. | Lee la e muda con la "o" larga y sigue practicando la "a" y la "i" largas.

**Victory**

- `w3-l02-vic-v2-1` (new, recorded)
  - Voice: Stonewatch Pass is clear! The trolls could not out-heal your fire and acid. Your long o reads with silent e locked the pass down.
  - Captions: Stonewatch Pass is clear! The trolls could not out-heal your fire and acid. | Your long o reads with silent e locked the pass down.
  - Spanish: ¡Paso de la Atalaya de Piedra asegurado! Los Trolls no lograron curarse más rápido que tu fuego y tu ácido. | Tus lecturas de la "o" larga con e muda sellaron el paso.
- `w3-l02-vic-v2-2` (new, recorded)
  - Voice: Skyreach Bridge is next. Three stone spires are joined by rope bridges high above the clouds. Spire Wyverns fly those bridges, and Rime Hounds race across them in packs. Rest up, Runner.
  - Captions: Skyreach Bridge is next. Three stone spires are joined by rope bridges high above the clouds. | Spire Wyverns fly those bridges, and Rime Hounds race across them in packs. Rest up, Runner.
  - Spanish: Sigue el Puente del Alcance del Cielo. Tres torres de piedra unidas por puentes de cuerda sobre las nubes. | Los Spire Wyverns vuelan por esos puentes y los Rime Hounds los cruzan en manadas. Descansa, Corredor.

**Defeat**

- `w3-l02-def-v2-1` (new, recorded)
  - Voice: The trolls healed through our fire and reached the Anchor. Shake it off, Runner. Fire and acid stop their healing. Build an Acid Sprayer and an Ember Cannon where the road bends, and try again.
  - Captions: The trolls healed through our fire and reached the Anchor. Shake it off, Runner. | Fire and acid stop their healing. Build an Acid Sprayer and an Ember Cannon where the road bends, and try again.
  - Spanish: Los Trolls se curaron a pesar de nuestro fuego y llegaron al Ancla. Ánimo, Corredor. | El fuego y el ácido detienen su curación. Construye un Rociador de Ácido y un Cañón de Brasas donde el camino se curva e inténtalo de nuevo.

## W3-L3 Skyreach Bridge

**Level facts.** Rime Hounds (fast packs; ice cannot slow them). Spire Wyverns fly (scales block some damage). New: Rift Crystal Launcher (crystals weigh creatures down, ground only). Locks u_e, e_e with a_e, i_e, o_e review.

**Check.** No scene had a voice line. All new.

**Opening**

- `w3-l03-open-v2-1` (new, recorded)
  - Voice: Skyreach Bridge, Runner. Rope bridges swing between three stone spires above the clouds. Rime Hounds race across in fast packs, and ice cannot slow them. Spire Wyverns fly right over the top.
  - Captions: Skyreach Bridge, Runner. Rope bridges swing between three stone spires above the clouds. | Rime Hounds race across in fast packs, and ice cannot slow them. Spire Wyverns fly right over the top.
  - Spanish: El Puente del Alcance del Cielo, Corredor. Puentes de cuerda se mecen entre tres torres de piedra sobre las nubes. | Los Rime Hounds cruzan en manadas rápidas y el hielo no los frena. Los Spire Wyverns vuelan por encima.
- `w3-l03-open-v2-2` (new, recorded)
  - Voice: Your new Rift Crystal Launcher grows crystals on the hounds and weighs them down. Use Tesla Spires on the packs and Archers on the Wyverns. Read silent e with long u and long e, and keep your other long vowels sharp.
  - Captions: Your new Rift Crystal Launcher grows crystals on the hounds and weighs them down. Use Tesla Spires on the packs and Archers on the Wyverns. | Read silent e with long u and long e, and keep your other long vowels sharp.
  - Spanish: Tu nuevo Lanzador de Cristales de la Grieta hace crecer cristales sobre los perros y los frena. Usa Agujas Tesla contra las manadas y Arqueros contra los Wyverns. | Lee la e muda con la "u" larga y la "e" larga, y sigue practicando tus otras vocales largas.

**Victory**

- `w3-l03-vic-v2-1` (new, recorded)
  - Voice: Skyreach Bridge is clear! The hounds could not outrun your crystals, and the Wyverns fell from the sky. Long u and long e are yours, Runner.
  - Captions: Skyreach Bridge is clear! The hounds could not outrun your crystals, and the Wyverns fell from the sky. | Long u and long e are yours, Runner.
  - Spanish: ¡Puente del Alcance del Cielo asegurado! Los perros no escaparon de tus cristales y los Wyverns cayeron del cielo. | La "u" larga y la "e" larga son tuyas, Corredor.
- `w3-l03-vic-v2-2` (new, recorded)
  - Voice: Fog is rolling in below us. Mistveil Gorge is next, a narrow road beside a roaring waterfall. Mist Stalkers hide in that fog, and no tower can aim at them without a Lens. Rest up.
  - Captions: Fog is rolling in below us. Mistveil Gorge is next, a narrow road beside a roaring waterfall. | Mist Stalkers hide in that fog, and no tower can aim at them without a Lens. Rest up.
  - Spanish: La niebla sube desde abajo. Sigue el Desfiladero del Velo de Niebla, un camino estrecho junto a una cascada rugiente. | Los Mist Stalkers se esconden en esa niebla y ninguna torre puede apuntarles sin una Lente. Descansa.

**Defeat**

- `w3-l03-def-v2-1` (new, recorded)
  - Voice: The hounds raced across the bridge and hit the Anchor. Shake it off, Runner. Ice cannot slow them. Use Rift Crystal Launchers and Tesla Spires on the ground, and Archers for the Wyverns.
  - Captions: The hounds raced across the bridge and hit the Anchor. Shake it off, Runner. | Ice cannot slow them. Use Rift Crystal Launchers and Tesla Spires on the ground, and Archers for the Wyverns.
  - Spanish: Los perros cruzaron el puente corriendo y golpearon el Ancla. Ánimo, Corredor. | El hielo no los frena. Usa Lanzadores de Cristales y Agujas Tesla en tierra, y Arqueros contra los Wyverns.

## W3-L4 Mistveil Gorge

**Level facts.** Mist Stalkers hide unless inside a Sentinel Lens ring. Avalanche Rams (thick stone hide, frost and gravity barely slow; acid melts it). New: Sentinel Lens. Locks ng, nk, tch, double letters ff ll ss.

**Check.** No scene had a voice line. All new.

**Opening**

- `w3-l04-open-v2-1` (new, recorded)
  - Voice: Mistveil Gorge, Runner. The road winds along the bottom of the gorge, past a roaring waterfall. Mist Stalkers hide in the fog, and Avalanche Rams charge down with thick stone hides.
  - Captions: Mistveil Gorge, Runner. The road winds along the bottom of the gorge, past a roaring waterfall. | Mist Stalkers hide in the fog, and Avalanche Rams charge down with thick stone hides.
  - Spanish: El Desfiladero del Velo de Niebla, Corredor. El camino serpentea por el fondo, junto a una cascada rugiente. | Los Mist Stalkers se esconden en la niebla y los Avalanche Rams bajan con pieles de piedra gruesas.
- `w3-l04-open-v2-2` (new, recorded)
  - Voice: Your new Sentinel Lens shows hidden creatures inside its ring, so every tower can shoot them there. Acid melts a Ram's hide. Read the endings n g, n k, t c h, and the double letters, to seal the gorge.
  - Captions: Your new Sentinel Lens shows hidden creatures inside its ring, so every tower can shoot them there. Acid melts a Ram's hide. | Read the endings ng, nk, tch, and the double letters ff, ll and ss to seal the gorge.
  - Spanish: Tu nueva Lente Centinela muestra a las criaturas ocultas dentro de su círculo y todas las torres pueden dispararles. El ácido derrite la piel de un Ram. | Lee las terminaciones "ng", "nk", "tch" y las letras dobles para sellar el desfiladero.

**Victory**

- `w3-l04-vic-v2-1` (new, recorded)
  - Voice: Mistveil Gorge is clear! You found the hidden Stalkers, and the Rams ran out of road. Every ending is sealed. Nice work, Runner.
  - Captions: Mistveil Gorge is clear! You found the hidden Stalkers, and the Rams ran out of road. | Every ending is sealed. Nice work, Runner.
  - Spanish: ¡Desfiladero asegurado! Encontraste a los Stalkers ocultos y los Rams se quedaron sin camino. | Todas las terminaciones están selladas. Buen trabajo, Corredor.
- `w3-l04-vic-v2-2` (new, recorded)
  - Voice: The Silver Crown is next, a fortress of silver towers at the top of the world. Storm Hawks fly in big flocks up there, so bring something that can shoot them out of the sky. Rest up.
  - Captions: The Silver Crown is next, a fortress of silver towers at the top of the world. | Storm Hawks fly in big flocks up there, so bring something that can shoot them out of the sky. Rest up.
  - Spanish: Sigue la Corona de Plata, una fortaleza de torres plateadas en lo alto del mundo. | Allí vuelan grandes bandadas de Storm Hawks, así que trae algo que pueda derribarlas del cielo. Descansa.

**Defeat**

- `w3-l04-def-v2-1` (new, recorded)
  - Voice: Something slipped through the mist and hit the Anchor. Shake it off, Runner. Put a Sentinel Lens beside the road so every tower can hit the Stalkers, and melt the Rams' hides with an Acid Sprayer.
  - Captions: Something slipped through the mist and hit the Anchor. Shake it off, Runner. | Put a Sentinel Lens beside the road so every tower can hit the Stalkers, and melt the Rams' hides with an Acid Sprayer.
  - Spanish: Algo cruzó la niebla y golpeó el Ancla. Ánimo, Corredor. | Pon una Lente Centinela junto al camino para que todas las torres alcancen a los Stalkers, y derrite la piel de los Rams con un Rociador de Ácido.

## W3-L5 The Silver Crown

**Level facts.** Storm Hawks (big flocks, fliers), Ice Gargoyles (slow stone fliers, thick armor). New: Flak Cannon (air only). Locks soft c, soft g, three-letter blends, long vowels with no silent e.

**Check.** No scene had a voice line. All new.

**Opening**

- `w3-l05-open-v2-1` (new, recorded)
  - Voice: The Silver Crown, Runner. A road climbs a fortress of silver towers at the top of the world. Storm Hawks come in big flocks, and Ice Gargoyles are slow stone fliers with thick armor.
  - Captions: The Silver Crown, Runner. A road climbs a fortress of silver towers at the top of the world. | Storm Hawks come in big flocks, and Ice Gargoyles are slow stone fliers with thick armor.
  - Spanish: La Corona de Plata, Corredor. Un camino sube por una fortaleza de torres plateadas en lo alto del mundo. | Los Storm Hawks vienen en grandes bandadas y las Ice Gargoyles son voladoras lentas de piedra con armadura gruesa.
- `w3-l05-open-v2-2` (new, recorded)
  - Voice: Your new Flak Cannon blasts fliers out of the sky and hits a whole flock at once. It cannot hit the ground, so keep your other towers close. Read soft c and soft g, three-letter blends, and long vowels with no silent e.
  - Captions: Your new Flak Cannon blasts fliers out of the sky and hits a whole flock at once. It cannot hit the ground, so keep your other towers close. | Read soft c and soft g, three-letter blends, and long vowels with no silent e.
  - Spanish: Tu nuevo Cañón Antiaéreo derriba voladores y golpea a toda una bandada a la vez. No alcanza el suelo, así que mantén cerca tus otras torres. | Lee la "c" y la "g" suaves, las combinaciones de tres letras y las vocales largas sin e muda.

**Victory**

- `w3-l05-vic-v2-1` (new, recorded)
  - Voice: The Silver Crown is clear! Burst after burst of flak brought the Hawks down, and the Gargoyles crumbled. Soft c, soft g, and the long vowels are yours.
  - Captions: The Silver Crown is clear! Burst after burst of flak brought the Hawks down, and the Gargoyles crumbled. | Soft c, soft g, and the long vowels are yours.
  - Spanish: ¡Corona de Plata asegurada! Ráfaga tras ráfaga derribó a los Hawks y las Gargoyles se desmoronaron. | La "c" y la "g" suaves y las vocales largas son tuyas.
- `w3-l05-vic-v2-2` (new, recorded)
  - Voice: Storm clouds are gathering over Stormspire Keep, the last fortress of the Silver Spires. Something big is waiting in that storm. Rest up, Runner. We climb at first light.
  - Captions: Storm clouds are gathering over Stormspire Keep, the last fortress of the Silver Spires. | Something big is waiting in that storm. Rest up, Runner. We climb at first light.
  - Spanish: Nubes de tormenta se juntan sobre la Fortaleza Aguja de Tormenta, la última de las Agujas de Plata. | Algo grande espera en esa tormenta. Descansa, Corredor. Subiremos al amanecer.

**Defeat**

- `w3-l05-def-v2-1` (new, recorded)
  - Voice: The flocks got past our line and hit the Anchor. Shake it off, Runner. Flak Cannons hit fliers only, so build one or two, and keep Archers and Rail Turrets near the road.
  - Captions: The flocks got past our line and hit the Anchor. Shake it off, Runner. | Flak Cannons hit fliers only, so build one or two, and keep Archers and Rail Turrets near the road.
  - Spanish: Las bandadas pasaron nuestra línea y golpearon el Ancla. Ánimo, Corredor. | Los Cañones Antiaéreos solo alcanzan a los voladores, así que construye uno o dos y mantén Arqueros y Torretas Riel junto al camino.

## W3-L6 Stormspire Keep (boss)

**Level facts.** Frostfang Wyrm (frost serpent the size of a bridge; breath freezes one tower; calls Frost Witches; swoops low when it breathes; falls to the ground when wounded). Frost Witches shield with ice; fire melts it. New: Flamethrower (ground only). Locks a_e i_e o_e u_e. First Rift Seal.

**Check.** No scene had a voice line. Opening and defeat new. The victory scene is left empty for the animated scene.

**Opening**

- `w3-l06-open-v2-1` (new, recorded)
  - Voice: Stormspire Keep, Runner. A storm tore a breach in the wall, and the Frostfang Wyrm is coming through. It is a frost serpent the size of a bridge. Its breath freezes one tower for a moment, and it calls Frost Witches to shield its allies with ice.
  - Captions: Stormspire Keep, Runner. A storm tore a breach in the wall, and the Frostfang Wyrm is coming through. It is a frost serpent the size of a bridge. | Its breath freezes one tower for a moment, and it calls Frost Witches to shield its allies with ice.
  - Spanish: Fortaleza Aguja de Tormenta, Corredor. Una tormenta abrió una brecha en el muro y el Frostfang Wyrm viene por ella. Es una serpiente de hielo del tamaño de un puente. | Su aliento congela una torre por un momento, y el Wyrm llama a las Frost Witches para proteger a sus aliados con hielo.
- `w3-l06-open-v2-2` (new, recorded)
  - Voice: Your new Flamethrower melts a Witch's ice shield at once. Put one near the road and stop the Witches first. Fill every silent e lock, then read the Rift Seal to bring the Final Wave. Hurt the Wyrm enough, and it falls to the ground, where every tower can hit it.
  - Captions: Your new Flamethrower melts a Witch's ice shield at once. Put one near the road and stop the Witches first. | Fill every silent e lock, then read the Rift Seal to bring the Final Wave. Hurt the Wyrm enough, and it falls to the ground, where every tower can hit it.
  - Spanish: Tu nuevo Lanzallamas derrite al instante el escudo de hielo de una Witch. Pon uno cerca del camino y detén primero a las Witches. | Llena todos los candados de e muda y lee el Sello de la Grieta para traer la Oleada Final. Hiere al Wyrm lo suficiente y caerá al suelo, donde todas las torres pueden golpearlo.

**Victory.** None. A boss win plays its video.

**Defeat**

- `w3-l06-def-v2-1` (new, recorded)
  - Voice: The Wyrm broke through the gate and the Anchor fell. Shake it off, Runner. Fire melts the Witches' ice shields, so build a Flamethrower near the road and stop the Witches first.
  - Captions: The Wyrm broke through the gate and the Anchor fell. Shake it off, Runner. | Fire melts the Witches' ice shields, so build a Flamethrower near the road and stop the Witches first.
  - Spanish: El Wyrm rompió la puerta y el Ancla cayó. Ánimo, Corredor. | El fuego derrite los escudos de hielo de las Witches, así que construye un Lanzallamas cerca del camino y detén primero a las Witches.

## W4-L1 Saltglass Shore

**Level facts.** World 4, The Drowned Coast. Two rifts, roads that join. Old lighthouse. Reef Crabs (stone shell; acid melts it). Gull Swarms (fast flocks). New: Harpoon Gun (long range, spears fliers first). Locks ee, ea, ai, ay.

**Check.** No scene had a voice line. The opening also has to introduce World 4, because the boss victory before it is now the animated scene.

**Opening**

- `w4-l01-open-v2-1` (new, recorded)
  - Voice: Welcome to the Drowned Coast, Runner. Two rifts tore open over the salt flats at Saltglass Shore, and creatures are coming from both sides. Reef Crabs wear shells like stone, and Gull Swarms fly in fast flocks. We must hold the old lighthouse.
  - Captions: Welcome to the Drowned Coast, Runner. Two rifts tore open over the salt flats at Saltglass Shore, and creatures are coming from both sides. | Reef Crabs wear shells like stone, and Gull Swarms fly in fast flocks. We must hold the old lighthouse.
  - Spanish: Bienvenido a la Costa Hundida, Corredor. Dos grietas se abrieron sobre las salinas de la Orilla de Cristal de Sal y vienen criaturas por ambos lados. | Los Reef Crabs tienen caparazones de piedra y los Gull Swarms vuelan en bandadas veloces. Debemos defender el viejo faro.
- `w4-l01-open-v2-2` (new, recorded)
  - Voice: Your new Harpoon Gun has long range and spears fliers first. Use Flak on the flocks and acid on the crabs. Read the vowel teams E-E, E-A, A-I, and A-Y to seal the shore.
  - Captions: Your new Harpoon Gun has long range and spears fliers first. Use Flak on the flocks and acid on the crabs. | Read the vowel teams ee, ea, ai, and ay to seal the shore.
  - Spanish: Tu nuevo Cañón Arpón tiene largo alcance y atraviesa primero a los voladores. Usa el Cañón Antiaéreo contra las bandadas y ácido contra los cangrejos. | Lee los equipos de vocales "ee", "ea", "ai" y "ay" para sellar la orilla.

**Victory**

- `w4-l01-vic-v2-1` (new, recorded)
  - Voice: Saltglass Shore is clear! The crabs could not take the lighthouse, and the gulls fell to your Harpoons. Your long e and long a vowel teams are sealed.
  - Captions: Saltglass Shore is clear! The crabs could not take the lighthouse, and the gulls fell to your Harpoons. | Your long e and long a vowel teams are sealed.
  - Spanish: ¡Orilla de Cristal de Sal asegurada! Los cangrejos no tomaron el faro y las gaviotas cayeron ante tus Arpones. | Tus equipos de vocales con "e" y "a" largas están sellados.
- `w4-l01-vic-v2-2` (new, recorded)
  - Voice: The tide is going out toward the Mirror Shoals, where still tide pools shine like glass. Mirror Crabs and Deep Lurkers wait there. Rest up, Runner.
  - Captions: The tide is going out toward the Mirror Shoals, where still tide pools shine like glass. | Mirror Crabs and Deep Lurkers wait there. Rest up, Runner.
  - Spanish: La marea baja hacia los Bajíos Espejo, donde pozas quietas brillan como el vidrio. | Allí esperan los Mirror Crabs y los Deep Lurkers. Descansa, Corredor.

**Defeat**

- `w4-l01-def-v2-1` (new, recorded)
  - Voice: The creatures came from both sides and hit the lighthouse. Shake it off, Runner. Build near where the two roads meet, use acid on the crabs, and keep Flak or a Harpoon Gun ready for the gulls.
  - Captions: The creatures came from both sides and hit the lighthouse. Shake it off, Runner. | Build near where the two roads meet, use acid on the crabs, and keep Flak or a Harpoon Gun ready for the gulls.
  - Spanish: Las criaturas vinieron por ambos lados y golpearon el faro. Ánimo, Corredor. | Construye cerca de donde se unen los dos caminos, usa ácido contra los cangrejos y ten listo un Cañón Antiaéreo o un Cañón Arpón para las gaviotas.

## W4-L2 The Mirror Shoals

**Level facts.** Two rifts, a still pool, the old tide tower. Mirror Crabs (lasers bounce off). Deep Lurkers (huge, slow; frost and gravity barely slow them). New: Laser Turret (beam burns harder the longer it holds). Locks igh, oa, ow, ou.

**Check.** No scene had a voice line. All new.

**Opening**

- `w4-l02-open-v2-1` (new, recorded)
  - Voice: The Mirror Shoals, Runner. Still tide pools shine like glass, and both rifts are open again. Mirror Crabs have shells like mirrors, and Deep Lurkers are huge, slow beasts from the deep.
  - Captions: The Mirror Shoals, Runner. Still tide pools shine like glass, and both rifts are open again. | Mirror Crabs have shells like mirrors, and Deep Lurkers are huge, slow beasts from the deep.
  - Spanish: Los Bajíos Espejo, Corredor. Pozas quietas brillan como el vidrio y las dos grietas están abiertas otra vez. | Los Mirror Crabs tienen caparazones como espejos y los Deep Lurkers son bestias enormes y lentas de las profundidades.
- `w4-l02-open-v2-2` (new, recorded)
  - Voice: Your new Laser Turret burns harder the longer it holds a creature. It will not aim at a Mirror Crab, so use flame or acid on the crabs. Read the vowel teams i g h, o a, o w, and o u to seal the shoals.
  - Captions: Your new Laser Turret burns harder the longer it holds a creature. It will not aim at a Mirror Crab, so use flame or acid on the crabs. | Read the vowel teams igh, oa, ow, and ou to seal the shoals.
  - Spanish: Tu nueva Torreta Láser quema más fuerte cuanto más tiempo apunta a una criatura. No apunta a un Mirror Crab, así que usa fuego o ácido contra los cangrejos. | Lee los equipos de vocales "igh", "oa", "ow" y "ou" para sellar los bajíos.

**Victory**

- `w4-l02-vic-v2-1` (new, recorded)
  - Voice: The Mirror Shoals are clear! Your lasers held on the Lurkers until they went down. Your vowel teams i g h, o a, o w, and o u are sealed.
  - Captions: The Mirror Shoals are clear! Your lasers held on the Lurkers until they went down. | Your vowel teams igh, oa, ow, and ou are sealed.
  - Spanish: ¡Bajíos Espejo asegurados! Tus láseres siguieron apuntando a los Lurkers hasta derribarlos. | Tus equipos de vocales "igh", "oa", "ow" y "ou" están sellados.
- `w4-l02-vic-v2-2` (new, recorded)
  - Voice: A bell is ringing across the water. Siren Reef is next, a coral reef where sand channels braid through the coral. Sirens sing there, and their song heals the creatures around them. Rest up, Runner.
  - Captions: A bell is ringing across the water. Siren Reef is next, a coral reef where sand channels braid through the coral. | Sirens sing there, and their song heals the creatures around them. Rest up, Runner.
  - Spanish: Una campana suena sobre el agua. Sigue el Arrecife de las Sirenas, un arrecife de coral donde canales de arena se entrelazan. | Allí cantan las Sirens y su canto cura a las criaturas a su alrededor. Descansa, Corredor.

**Defeat**

- `w4-l02-def-v2-1` (new, recorded)
  - Voice: The Lurkers and crabs got through to the tide tower. Shake it off, Runner. Lock a Laser on each Lurker, and use flame or acid on the Mirror Crabs, because lasers bounce off them.
  - Captions: The Lurkers and crabs got through to the tide tower. Shake it off, Runner. | Lock a Laser on each Lurker, and use flame or acid on the Mirror Crabs, because lasers bounce off them.
  - Spanish: Los Lurkers y los cangrejos llegaron a la torre de la marea. Ánimo, Corredor. | Fija un Láser en cada Lurker y usa fuego o ácido contra los Mirror Crabs, porque los láseres rebotan en ellos.

## W4-L3 Siren Reef

**Level facts.** Two braided sand channels, the old bell buoy. Sirens heal and shield nearby creatures. Tide Runners are very fast (frost slows them half as much). New: Tide Mortar (long shell, blast hits a group, cannot hit fliers). Locks oi, oy, aw, au; silent k and w taught.

**Check.** No scene had a voice line. All new.

**Opening**

- `w4-l03-open-v2-1` (new, recorded)
  - Voice: Siren Reef, Runner. Two sand channels braid through the coral, and we must hold the old bell buoy. Sirens heal and shield the creatures near them, and Tide Runners are very fast.
  - Captions: Siren Reef, Runner. Two sand channels braid through the coral, and we must hold the old bell buoy. | Sirens heal and shield the creatures near them, and Tide Runners are very fast.
  - Spanish: El Arrecife de las Sirenas, Corredor. Dos canales de arena se entrelazan entre el coral y debemos defender la vieja boya de campana. | Las Sirens curan y protegen a las criaturas cercanas, y los Tide Runners son muy veloces.
- `w4-l03-open-v2-2` (new, recorded)
  - Voice: Your new Tide Mortar lobs a heavy shell a long way and blasts a whole group. Tesla and flame catch the Runners. Read o i, o y, a w, and a u, and watch for the silent letters k n and w r.
  - Captions: Your new Tide Mortar lobs a heavy shell a long way and blasts a whole group. Tesla and flame catch the Runners. | Read oi, oy, aw, and au, and watch for the silent letters kn and wr.
  - Spanish: Tu nuevo Mortero de Marea lanza un proyectil pesado muy lejos y golpea a todo un grupo. La Aguja Tesla y el fuego atrapan a los Runners. | Lee "oi", "oy", "aw" y "au", y fíjate en las letras mudas "kn" y "wr".

**Victory**

- `w4-l03-vic-v2-1` (new, recorded)
  - Voice: Siren Reef is clear! The songs went quiet, and the Runners ran straight into your blasts. Your vowel teams and silent letters are sealed.
  - Captions: Siren Reef is clear! The songs went quiet, and the Runners ran straight into your blasts. | Your vowel teams and silent letters are sealed.
  - Spanish: ¡Arrecife de las Sirenas asegurado! Los cantos callaron y los Runners corrieron directo a tus explosiones. | Tus equipos de vocales y tus letras mudas están sellados.
- `w4-l03-vic-v2-2` (new, recorded)
  - Voice: Barnacle Wreck is next. A great ship lies wrecked on the sand, and its bell still rings. Barnacle Brutes heal fast behind thick shells, and Jelly Drifters float over the road. Rest up, Runner.
  - Captions: Barnacle Wreck is next. A great ship lies wrecked on the sand, and its bell still rings. | Barnacle Brutes heal fast behind thick shells, and Jelly Drifters float over the road. Rest up, Runner.
  - Spanish: Sigue el Naufragio de los Percebes. Un gran barco yace destrozado en la arena y su campana aún suena. | Los Barnacle Brutes se curan rápido tras caparazones gruesos y los Jelly Drifters flotan sobre el camino. Descansa, Corredor.

**Defeat**

- `w4-l03-def-v2-1` (new, recorded)
  - Voice: The Sirens kept the pack healing, and the Runners raced to the buoy. Shake it off, Runner. Hit the Sirens first or blast the whole group with a Tide Mortar, and catch the Runners with Tesla or flame.
  - Captions: The Sirens kept the pack healing, and the Runners raced to the buoy. Shake it off, Runner. | Hit the Sirens first or blast the whole group with a Tide Mortar, and catch the Runners with Tesla or flame.
  - Spanish: Las Sirens mantuvieron curándose al grupo y los Runners corrieron hasta la boya. Ánimo, Corredor. | Golpea primero a las Sirens o dispara a todo el grupo con un Mortero de Marea, y atrapa a los Runners con Tesla o fuego.

## W4-L4 Barnacle Wreck

**Level facts.** A wrecked ship, its bell is the Anchor. Barnacle Brutes (thick shell, heal fast; fire, acid and fog stop healing). Jelly Drifters float over the road (zap does nothing). New: Poison Fog (on the road, damage, no armor, no healing; at most 2). Locks oo (two sounds), ew, ue; ea as in head.

**Check.** No scene had a voice line. All new.

**Opening**

- `w4-l04-open-v2-1` (new, recorded)
  - Voice: Barnacle Wreck, Runner. A great ship lies wrecked in this cove, and we hold its old bell. Barnacle Brutes heal fast behind thick shells, and Jelly Drifters float over the road.
  - Captions: Barnacle Wreck, Runner. A great ship lies wrecked in this cove, and we hold its old bell. | Barnacle Brutes heal fast behind thick shells, and Jelly Drifters float over the road.
  - Spanish: El Naufragio de los Percebes, Corredor. Un gran barco yace destrozado en esta cala y defendemos su vieja campana. | Los Barnacle Brutes se curan rápido tras caparazones gruesos y los Jelly Drifters flotan sobre el camino.
- `w4-l04-open-v2-2` (new, recorded)
  - Voice: Your new Poison Fog sits on the road. It hurts creatures, strips their armor, and stops their healing. Zap does nothing to a Drifter, so use Flak or a Harpoon. Read the vowel teams o o with both sounds, e w, and u e, and e a as in head.
  - Captions: Your new Poison Fog sits on the road. It hurts creatures, strips their armor, and stops their healing. Zap does nothing to a Drifter, so use Flak or a Harpoon. | Read the vowel teams oo with both sounds, ew, and ue, and ea as in head.
  - Spanish: Tu nueva Niebla Venenosa se queda en el camino. Daña a las criaturas, les quita la armadura y detiene su curación. La electricidad no afecta a un Drifter, así que usa el Cañón Antiaéreo o un Arpón. | Lee los equipos "oo" con sus dos sonidos, "ew" y "ue", y "ea" como en head.

**Victory**

- `w4-l04-vic-v2-1` (new, recorded)
  - Voice: Barnacle Wreck is clear! The fog stopped the Brutes from healing, and the Drifters fell from the sky. Your o o, e w, and u e teams are sealed.
  - Captions: Barnacle Wreck is clear! The fog stopped the Brutes from healing, and the Drifters fell from the sky. | Your oo, ew, and ue teams are sealed.
  - Spanish: ¡Naufragio de los Percebes asegurado! La niebla impidió que los Brutes se curaran y los Drifters cayeron del cielo. | Tus equipos "oo", "ew" y "ue" están sellados.
- `w4-l04-vic-v2-2` (new, recorded)
  - Voice: The Leviathan Deep is next, a drowned shrine where the rift opens on two shores. Something huge is stirring under the water. Rest up, Runner, and bring everything you have.
  - Captions: The Leviathan Deep is next, a drowned shrine where the rift opens on two shores. | Something huge is stirring under the water. Rest up, Runner, and bring everything you have.
  - Spanish: Sigue la Profundidad del Leviatán, un santuario hundido donde la grieta se abre en dos orillas. | Algo enorme se agita bajo el agua. Descansa, Corredor, y trae todo lo que tienes.

**Defeat**

- `w4-l04-def-v2-1` (new, recorded)
  - Voice: The Brutes healed through our fire and reached the ship's bell. Shake it off, Runner. Poison Fog stops their healing and strips their shells. Use Flak or a Harpoon on the Drifters.
  - Captions: The Brutes healed through our fire and reached the ship's bell. Shake it off, Runner. | Poison Fog stops their healing and strips their shells. Use Flak or a Harpoon on the Drifters.
  - Spanish: Los Brutes se curaron a pesar de nuestro fuego y llegaron a la campana del barco. Ánimo, Corredor. | La Niebla Venenosa detiene su curación y les quita el caparazón. Usa el Cañón Antiaéreo o un Arpón contra los Drifters.

## W4-L5 The Leviathan Deep (boss)

**Level facts.** Two roads that never meet, a broken altar, two deep bays. The Leviathan (huge, thick shell, calls eels when hurt, comes up the east road; a Golem cannot hold it; fire and Poison Fog hurt it). Eel Strike leaps Golems and Spike Pits. Pirate Wraiths are invisible fliers that need a Sentinel Lens (visible on Easy). New: Net Boat (deep water). Locks ea, ow, oo each with two sounds. Rift Seal.

**Check.** No scene had a voice line. Opening and defeat new. The victory scene is left empty for the animated scene.

**Opening**

- `w4-l05-open-v2-1` (new, recorded)
  - Voice: The Leviathan Deep, Runner. A drowned shrine sits where two roads end, and the rift opens on both shores. We must hold the broken altar. The Leviathan is as big as a ship, and when it is hurt it calls eels.
  - Captions: The Leviathan Deep, Runner. A drowned shrine sits where two roads end, and the rift opens on both shores. We must hold the broken altar. | The Leviathan is as big as a ship, and when it is hurt it calls eels.
  - Spanish: La Profundidad del Leviatán, Corredor. Un santuario hundido donde terminan dos caminos y la grieta se abre en ambas orillas. Debemos defender el altar roto. | El Leviathan es tan grande como un barco y, cuando lo hieren, llama a las anguilas.
- `w4-l05-open-v2-2` (new, recorded)
  - Voice: Eels leap over Golems and Spike Pits, so use beams and shells. Pirate Wraiths are ghosts you cannot see without a Sentinel Lens. Your new Net Boat floats on deep water and slows what passes. Fill every lock, read the Rift Seal, and bring the Final Wave. Fire and Poison Fog hurt the Leviathan most.
  - Captions: Eels leap over Golems and Spike Pits, so use beams and shells. Pirate Wraiths are ghosts you cannot see without a Sentinel Lens. Your new Net Boat floats on deep water and slows what passes. | Fill every lock, read the Rift Seal, and bring the Final Wave. Fire and Poison Fog hurt the Leviathan most.
  - Spanish: Las anguilas saltan sobre los Gólems y los Fosos de Púas, así que usa rayos y proyectiles. Los Pirate Wraiths son fantasmas que no ves sin una Lente Centinela. Tu nuevo Bote de Redes flota en aguas profundas y frena lo que pasa. | Llena todos los candados, lee el Sello de la Grieta y trae la Oleada Final. El fuego y la Niebla Venenosa son lo que más daña al Leviathan.

**Victory.** None. A boss win plays its video.

**Defeat**

- `w4-l05-def-v2-1` (new, recorded)
  - Voice: The Leviathan rose up the east road, and the altar fell. Shake it off, Runner. A Golem cannot hold it. Hit it with fire and Poison Fog, and put a Sentinel Lens by the east road for the wraiths.
  - Captions: The Leviathan rose up the east road, and the altar fell. Shake it off, Runner. | A Golem cannot hold it. Hit it with fire and Poison Fog, and put a Sentinel Lens by the east road for the wraiths.
  - Spanish: El Leviathan subió por el camino del este y el altar cayó. Ánimo, Corredor. | Un Gólem no puede detenerlo. Golpéalo con fuego y Niebla Venenosa, y pon una Lente Centinela junto al camino del este para los espectros.

## W5-L1 Cinder Gate

**Level facts.** World 5, The Ashfall Caldera. Two rifts, two roads that cross on bridges over lava. The Anchor stands in a dark stone arch. Magma Slugs (flame cannot harm them, they heal; frost or fog stops the heal). Ash Imps (fast flying flock, fireproof). New: Cryo Cannon (frost, ground only). Locks ar, or.

**Check.** Only a caption-only stand-in before. All new. The opening also introduces World 5, because the boss victory before it is the video.

**Opening**

- `w5-l01-open-v2-1` (new, recorded)
  - Voice: Welcome to the Ashfall Caldera, Runner. This is Cinder Gate, on the side of a volcano. Two rifts are open, and their roads cross over the lava. Magma Slugs are hot rock that heals, and Ash Imps fly in quick flocks. We must hold the dark arch.
  - Captions: Welcome to the Ashfall Caldera, Runner. This is Cinder Gate, on the side of a volcano. Two rifts are open, and their roads cross over the lava. | Magma Slugs are hot rock that heals, and Ash Imps fly in quick flocks. We must hold the dark arch.
  - Spanish: Bienvenido a la Caldera de Ceniza, Corredor. Esta es la Puerta de Brasas, en la ladera de un volcán. Hay dos grietas abiertas y sus caminos se cruzan sobre la lava. | Los Magma Slugs son roca caliente que se cura y los Ash Imps vuelan en bandadas veloces. Debemos defender el arco oscuro.
- `w5-l01-open-v2-2` (new, recorded)
  - Voice: Flame cannot harm a slug or an imp. Your new Cryo Cannon shoots frost that slows a slug and stops it from healing. Use Flak or a Harpoon on the imps. Read a r and o r to seal the gate.
  - Captions: Flame cannot harm a slug or an imp. Your new Cryo Cannon shoots frost that slows a slug and stops it from healing. Use Flak or a Harpoon on the imps. | Read ar and or to seal the gate.
  - Spanish: El fuego no daña a los Slugs ni a los Imps. Tu nuevo Cañón Criogénico lanza escarcha que frena a un Slug y no lo deja curarse. Usa el Cañón Antiaéreo o un Arpón contra los Imps. | Lee "ar" y "or" para sellar la puerta.

**Victory**

- `w5-l01-vic-v2-1` (new, recorded)
  - Voice: Cinder Gate is sealed! Your frost stopped the slugs cold, and the arch still stands. Your a r and o r words are locked in.
  - Captions: Cinder Gate is sealed! Your frost stopped the slugs cold, and the arch still stands. | Your ar and or words are locked in.
  - Spanish: ¡Puerta de Brasas sellada! Tu escarcha detuvo a los Slugs y el arco sigue en pie. | Tus palabras con "ar" y "or" están aseguradas.
- `w5-l01-vic-v2-2` (new, recorded)
  - Voice: The road climbs now. The Lava Steps are next, stone stairs beside a fall of lava. Lava Drakes fly there in thick plates, and Spark Mites rush in by the dozen. Rest up, Runner.
  - Captions: The road climbs now. The Lava Steps are next, stone stairs beside a fall of lava. | Lava Drakes fly there in thick plates, and Spark Mites rush in by the dozen. Rest up, Runner.
  - Spanish: Ahora el camino sube. Siguen los Escalones de Lava, escaleras de piedra junto a una cascada de lava. | Allí vuelan los Lava Drakes con placas gruesas y los Spark Mites llegan por docenas. Descansa, Corredor.

**Defeat**

- `w5-l01-def-v2-1` (new, recorded)
  - Voice: The slugs healed faster than we could hurt them, and the arch fell. Shake it off, Runner. Put a Cryo Cannon or Poison Fog on their road to stop the healing, and keep Flak ready for the imps.
  - Captions: The slugs healed faster than we could hurt them, and the arch fell. Shake it off, Runner. | Put a Cryo Cannon or Poison Fog on their road to stop the healing, and keep Flak ready for the imps.
  - Spanish: Los Slugs se curaron más rápido de lo que podíamos dañarlos y el arco cayó. Ánimo, Corredor. | Pon un Cañón Criogénico o Niebla Venenosa en su camino para detener la curación, y ten listo un Cañón Antiaéreo para los Imps.

## W5-L2 Lava Steps

**Level facts.** One rift, one road down stone stairs, over a bridge across a lava fall. The Anchor stands in the arch at the bottom. Lava Drakes (fly, thick plates, flame does less). Spark Mites (fireproof packs). New: Rocket Launcher (chases ground or air, bursts). Locks er, ir, ur (one sound).

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w5-l02-open-v2-1` (new, recorded)
  - Voice: The Lava Steps, Runner. One long road comes down these stairs and over the lava, and we hold the arch at the bottom. Lava Drakes fly in plates of cooled lava, and Spark Mites rush in by the dozen.
  - Captions: The Lava Steps, Runner. One long road comes down these stairs and over the lava, and we hold the arch at the bottom. | Lava Drakes fly in plates of cooled lava, and Spark Mites rush in by the dozen.
  - Spanish: Los Escalones de Lava, Corredor. Un camino largo baja por estas escaleras y pasa sobre la lava, y defendemos el arco de abajo. | Los Lava Drakes vuelan con placas de lava fría y los Spark Mites llegan por docenas.
- `w5-l02-open-v2-2` (new, recorded)
  - Voice: Your new Rocket Launcher fires a rocket that chases its target, on the ground or in the air. Send rockets at the drakes, and hit the whole pack of mites at once. E r, i r, and u r all make one sound. Read them to seal the steps.
  - Captions: Your new Rocket Launcher fires a rocket that chases its target, on the ground or in the air. Send rockets at the drakes, and hit the whole pack of mites at once. | The teams er, ir, and ur all make one sound. Read them to seal the steps.
  - Spanish: Tu nuevo Lanzacohetes dispara un cohete que persigue a su objetivo, en la tierra o en el aire. Lanza cohetes a los Drakes y golpea a todo el grupo de Mites a la vez. | "er", "ir" y "ur" tienen el mismo sonido. Léelos para sellar los escalones.

**Victory**

- `w5-l02-vic-v2-1` (new, recorded)
  - Voice: The Lava Steps are held! Your rockets chased the drakes right out of the sky. Three spellings, one sound, and you read them all.
  - Captions: The Lava Steps are held! Your rockets chased the drakes right out of the sky. | Three spellings, one sound, and you read them all.
  - Spanish: ¡Escalones de Lava asegurados! Tus cohetes persiguieron a los Drakes hasta derribarlos. | Tres formas de escribirlo, un solo sonido, y las leíste todas.
- `w5-l02-vic-v2-2` (new, recorded)
  - Voice: Obsidian Hall is next, an old throne room of black glass inside the volcano. Its knights carry shields, and shades of smoke hide in the dark. Rest up, Runner.
  - Captions: Obsidian Hall is next, an old throne room of black glass inside the volcano. | Its knights carry shields, and shades of smoke hide in the dark. Rest up, Runner.
  - Spanish: Sigue el Salón de Obsidiana, una vieja sala del trono de vidrio negro dentro del volcán. | Sus caballeros llevan escudos y unas sombras de humo se esconden en la oscuridad. Descansa, Corredor.

**Defeat**

- `w5-l02-def-v2-1` (new, recorded)
  - Voice: The drakes flew over our line, and the mites swarmed the arch. Shake it off, Runner. Use Rockets or a Harpoon on the drakes. Flame cannot harm the mites, so use blasts that hit the whole pack.
  - Captions: The drakes flew over our line, and the mites swarmed the arch. Shake it off, Runner. | Use Rockets or a Harpoon on the drakes. Flame cannot harm the mites, so use blasts that hit the whole pack.
  - Spanish: Los Drakes volaron sobre nuestra defensa y los Mites invadieron el arco. Ánimo, Corredor. | Usa Cohetes o un Arpón contra los Drakes. El fuego no daña a los Mites, así que usa explosiones que golpeen a todo el grupo.

## W5-L3 Obsidian Hall

**Level facts.** Two rifts, two roads that join in a hall of black pillars and lead to a throne. Obsidian Knights (shield; arrows do nothing; zaps, blasts and light get through). Smoke Shades (hidden without a Sentinel Lens; visible on Easy). New: Prism Tower (beam splits to three creatures, passes a knight's shield). Locks ore, oar, the w rule (want, war, word).

**Check.** Only a caption-only stand-in before. All new. The shade line names the Lens and does not say the shades are always hidden, because Easy shows them.

**Opening**

- `w5-l03-open-v2-1` (new, recorded)
  - Voice: Obsidian Hall, Runner. Two roads meet between these black pillars, and they lead straight to the throne we must hold. Obsidian Knights carry shields, and arrows do nothing to them. Smoke Shades slip by like living smoke.
  - Captions: Obsidian Hall, Runner. Two roads meet between these black pillars, and they lead straight to the throne we must hold. | Obsidian Knights carry shields, and arrows do nothing to them. Smoke Shades slip by like living smoke.
  - Spanish: El Salón de Obsidiana, Corredor. Dos caminos se unen entre estos pilares negros y llevan directo al trono que debemos defender. | Los Obsidian Knights llevan escudos y las flechas no les hacen nada. Los Smoke Shades pasan como humo vivo.
- `w5-l03-open-v2-2` (new, recorded)
  - Voice: Your new Prism Tower splits its light to hit three creatures, and light goes through a knight's shield. A Sentinel Lens shows the shades. Read o r e and o a r, and watch the w. It can change the vowel after it, as in want, war, and word.
  - Captions: Your new Prism Tower splits its light to hit three creatures, and light goes through a knight's shield. A Sentinel Lens shows the shades. | Read ore and oar, and watch the w. It can change the vowel after it, as in want, war, and word.
  - Spanish: Tu nueva Torre de Prisma divide su luz para golpear a tres criaturas, y la luz atraviesa el escudo de un caballero. Una Lente Centinela muestra a los Shades. | Lee "ore" y "oar", y fíjate en la "w". Puede cambiar la vocal que sigue, como en want, war y word.

**Victory**

- `w5-l03-vic-v2-1` (new, recorded)
  - Voice: Obsidian Hall is ours! Your light broke past the shields, and the throne still stands. You read the tricky w words too. That is sharp work.
  - Captions: Obsidian Hall is ours! Your light broke past the shields, and the throne still stands. | You read the tricky w words too. That is sharp work.
  - Spanish: ¡El Salón de Obsidiana es nuestro! Tu luz atravesó los escudos y el trono sigue en pie. | También leíste las palabras difíciles con "w". Muy buen trabajo.
- `w5-l03-vic-v2-2` (new, recorded)
  - Voice: Charger Ridge is next. Two roads run down two ridges, with a deep gorge between them. Rock Chargers run there, and each hit can set them off. Rest up, Runner.
  - Captions: Charger Ridge is next. Two roads run down two ridges, with a deep gorge between them. | Rock Chargers run there, and each hit can set them off. Rest up, Runner.
  - Spanish: Sigue la Cresta de los Embestidores. Dos caminos bajan por dos crestas con un barranco profundo en medio. | Allí corren los Rock Chargers y cada golpe puede hacerlos embestir. Descansa, Corredor.

**Defeat**

- `w5-l03-def-v2-1` (new, recorded)
  - Voice: The knights marched through our arrows and took the throne. Shake it off, Runner. Arrows do nothing to them. Use a Prism Tower, a Tesla, or a blast, and add a Sentinel Lens to show the shades.
  - Captions: The knights marched through our arrows and took the throne. Shake it off, Runner. | Arrows do nothing to them. Use a Prism Tower, a Tesla, or a blast, and add a Sentinel Lens to show the shades.
  - Spanish: Los caballeros marcharon entre nuestras flechas y tomaron el trono. Ánimo, Corredor. | Las flechas no les hacen nada. Usa una Torre de Prisma, una Tesla o una explosión, y agrega una Lente Centinela para mostrar a los Shades.

## W5-L4 Charger Ridge

**Level facts.** Two rifts, two roads down two ridges with a gorge between them; both end at a beacon fire, the flare. Rock Chargers (a hit starts a charge; a shock or stun stops it). Ember Hounds (fast packs; leap road traps and Golems; flame does little). New: Shock Trap (on the road, zaps and stuns, at most 2). Locks air, are (one sound), ear, eer (one sound).

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w5-l04-open-v2-1` (new, recorded)
  - Voice: Charger Ridge, Runner. Two roads run down two ridges with a gorge between them, and both end at our signal fire, the flare. When you hit a Rock Charger, it charges. Ember Hounds run in packs and leap over traps.
  - Captions: Charger Ridge, Runner. Two roads run down two ridges with a gorge between them, and both end at our signal fire, the flare. | When you hit a Rock Charger, it charges. Ember Hounds run in packs and leap over traps.
  - Spanish: La Cresta de los Embestidores, Corredor. Dos caminos bajan por dos crestas con un barranco en medio, y los dos terminan en nuestra fogata de señal. | Cuando golpeas a un Rock Charger, embiste. Los Ember Hounds corren en jauría y saltan sobre las trampas.
- `w5-l04-open-v2-2` (new, recorded)
  - Voice: Your new Shock Trap goes on the road. It zaps a Charger and stops it cold for a bit. You can set two at most, so pick each spot with care. Read a i r and a r e, then e a r and e e r, to seal the ridge.
  - Captions: Your new Shock Trap goes on the road. It zaps a Charger and stops it cold for a bit. You can set two at most, so pick each spot with care. | Read air and are, then ear and eer, to seal the ridge.
  - Spanish: Tu nueva Trampa de Descarga va en el camino. Le da una descarga a un Charger y lo detiene un rato. Solo puedes poner dos, así que elige bien cada lugar. | Lee "air" y "are", y luego "ear" y "eer", para sellar la cresta.

**Victory**

- `w5-l04-vic-v2-1` (new, recorded)
  - Voice: Charger Ridge is held! You stopped the Chargers in their tracks, and the flare still burns. You held two roads and read four spellings. I am proud of you.
  - Captions: Charger Ridge is held! You stopped the Chargers in their tracks, and the flare still burns. | You held two roads and read four spellings. I am proud of you.
  - Spanish: ¡Cresta de los Embestidores asegurada! Detuviste a los Chargers en seco y la fogata sigue encendida. | Defendiste dos caminos y leíste cuatro formas de escribir. Estoy orgullosa de ti.
- `w5-l04-vic-v2-2` (new, recorded)
  - Voice: Do you feel the ground shake? That is the Titan Forge, on the floor of the caldera. A lord of stone and ash is waking up there. Rest up, Runner, and bring everything you have.
  - Captions: Do you feel the ground shake? That is the Titan Forge, on the floor of the caldera. | A lord of stone and ash is waking up there. Rest up, Runner, and bring everything you have.
  - Spanish: ¿Sientes temblar el suelo? Es la Forja del Titán, en el fondo de la caldera. | Allí despierta un señor de piedra y ceniza. Descansa, Corredor, y trae todo lo que tienes.

**Defeat**

- `w5-l04-def-v2-1` (new, recorded)
  - Voice: The Chargers ran down the ridge, and the flare went out. Shake it off, Runner. Set a Shock Trap on each road to stop a charge. The hounds leap over traps, so let your towers handle the pack.
  - Captions: The Chargers ran down the ridge, and the flare went out. Shake it off, Runner. | Set a Shock Trap on each road to stop a charge. The hounds leap over traps, so let your towers handle the pack.
  - Spanish: Los Chargers bajaron corriendo por la cresta y la fogata se apagó. Ánimo, Corredor. | Pon una Trampa de Descarga en cada camino para detener la embestida. Los Hounds saltan las trampas, así que deja la jauría a tus torres.

## W5-L5 Titan Forge (boss)

**Level facts.** The rift opens in the middle, at the giant's forge, and one road coils out to the flare. Fire Elementals (fire does nothing; frost hurts them much more). The Ashfall Titan (Final Wave only; hard hide; cannot be held; at two points it slams the ground, two Fire Elementals climb out, and towers near it freeze for 2 seconds). New: Plasma Cannon. Locks: every r sound (ar, or, er, air). Rift Seal.

**Check.** Only a caption-only stand-in before. Opening and defeat new. No victory scene: a boss win plays the video (the Dec 18 video until Mr. Scott's new scene comes).

**Opening**

- `w5-l05-open-v2-1` (new, recorded)
  - Voice: The Titan Forge, Runner. This time the rift is open in the middle, and the road coils out from the forge to our flare. Fire Elementals burn there. The Ashfall Titan comes last, a huge lord of stone and ash.
  - Captions: The Titan Forge, Runner. This time the rift is open in the middle, and the road coils out from the forge to our flare. | Fire Elementals burn there. The Ashfall Titan comes last, a huge lord of stone and ash.
  - Spanish: La Forja del Titán, Corredor. Esta vez la grieta está abierta en el centro y el camino sale en espiral desde la forja hasta nuestra fogata. | Allí arden los Fire Elementals. El Ashfall Titan llega al final, un señor enorme de piedra y ceniza.
- `w5-l05-open-v2-2` (new, recorded)
  - Voice: Your new Plasma Cannon scorches a big part of the road. Frost hurts the Elementals most. When the Titan is hurt, it slams the ground and freezes the towers near it, so spread them out. Read every r sound, fill the locks, read the Rift Seal, and bring the Final Wave.
  - Captions: Your new Plasma Cannon scorches a big part of the road. Frost hurts the Elementals most. When the Titan is hurt, it slams the ground and freezes the towers near it, so spread them out. | Read every r sound, fill the locks, read the Rift Seal, and bring the Final Wave.
  - Spanish: Tu nuevo Cañón de Plasma quema una gran parte del camino. La escarcha es lo que más daña a los Elementals. Cuando hieres al Titan, golpea el suelo y congela las torres cercanas, así que sepáralas. | Lee todos los sonidos con "r", llena los candados, lee el Sello de la Grieta y trae la Oleada Final.

**Victory.** None. A boss win plays its video.

**Defeat**

- `w5-l05-def-v2-1` (new, recorded)
  - Voice: The Titan walked out of the forge, and the flare went dark. Shake it off, Runner. No Golem can hold it, and fire will not hurt it much. Spread your towers along the road, and keep frost ready for the Elementals it calls.
  - Captions: The Titan walked out of the forge, and the flare went dark. Shake it off, Runner. | No Golem can hold it, and fire will not hurt it much. Spread your towers along the road, and keep frost ready for the Elementals it calls.
  - Spanish: El Titan salió de la forja y la fogata se apagó. Ánimo, Corredor. | Ningún Gólem puede detenerlo y el fuego no le hace mucho daño. Reparte tus torres a lo largo del camino y ten lista la escarcha para los Elementals que llama.

## W6-L1 Skyport Docks

**Level facts.** World 6, Skyport Zero. Two rifts on two docks in open sky, rope bridges to a middle dock, then the lighthouse. Sky Gliders (fast fliers; a trap cannot stop them). Hover Bots (a shell; a zap or a blast passes it). New: Drone Bay (two drones, zap, ground and air). Locks: two small words in one (sunset), two consonants in the middle (basket).

**Check.** Only a caption-only stand-in before. All new. The opening also introduces World 6, because the boss victory before it is the video.

**Opening**

- `w6-l01-open-v2-1` (new)
  - Voice: Welcome to Skyport Zero, Runner. These docks float in the open sky, tied together with rope bridges. Two rifts are open, and both roads lead to our lighthouse. Sky Gliders dive in on thin wings, and Hover Bots come in behind a hard shell.
  - Captions: Welcome to Skyport Zero, Runner. These docks float in the open sky, tied together with rope bridges. Two rifts are open, and both roads lead to our lighthouse. | Sky Gliders dive in on thin wings, and Hover Bots come in behind a hard shell.
  - Spanish: Bienvenido a Skyport Zero, Corredor. Estos muelles flotan en el cielo abierto, unidos por puentes de cuerda. Hay dos grietas abiertas y los dos caminos llevan a nuestro faro. | Los Sky Gliders bajan en picada con alas delgadas y los Hover Bots llegan detrás de un caparazón duro.
- `w6-l01-open-v2-2` (new)
  - Voice: Your new Drone Bay sends two drones to zap targets on the dock or in the air. A zap goes right through a Hover Bot's shell. Split each long word into parts, as in sunset and basket, then read the whole word to seal the docks.
  - Captions: Your new Drone Bay sends two drones to zap targets on the dock or in the air. A zap goes right through a Hover Bot's shell. | Split each long word into parts, as in sunset and basket, then read the whole word to seal the docks.
  - Spanish: Tu nueva Bahía de Drones envía dos drones que dan descargas en el muelle o en el aire. Una descarga atraviesa el caparazón de un Hover Bot. | Separa cada palabra larga en partes, como en sunset y basket, y luego lee la palabra entera para sellar los muelles.

**Victory**

- `w6-l01-vic-v2-1` (new)
  - Voice: The docks are held! Both bridges are quiet, and the lighthouse still shines. You split long words and then read them whole. That skill opens a lot of doors.
  - Captions: The docks are held! Both bridges are quiet, and the lighthouse still shines. | You split long words and then read them whole. That skill opens a lot of doors.
  - Spanish: ¡Los muelles resisten! Los dos puentes están en calma y el faro sigue brillando. | Separaste palabras largas y luego las leíste enteras. Esa habilidad abre muchas puertas.
- `w6-l01-vic-v2-2` (new)
  - Voice: Hangar Nine is next, a huge hangar with holes in its floor and open sky below. Jet Troopers fly there, and Riot Mechs walk behind heavy shields. Rest up, Runner.
  - Captions: Hangar Nine is next, a huge hangar with holes in its floor and open sky below. | Jet Troopers fly there, and Riot Mechs walk behind heavy shields. Rest up, Runner.
  - Spanish: Sigue el Hangar Nueve, un hangar enorme con hoyos en el piso y el cielo abierto debajo. | Allí vuelan los Jet Troopers y los Riot Mechs caminan detrás de escudos pesados. Descansa, Corredor.

**Defeat**

- `w6-l01-def-v2-1` (new)
  - Voice: The gliders and the bots got through, and the lighthouse went dark. Shake it off, Runner. A trap cannot stop a glider. Build towers that can hit the air, and use a zap or a big blast on each Hover Bot.
  - Captions: The gliders and the bots got through, and the lighthouse went dark. Shake it off, Runner. | A trap cannot stop a glider. Build towers that can hit the air, and use a zap or a big blast on each Hover Bot.
  - Spanish: Los Gliders y los Bots lograron pasar y el faro se apagó. Ánimo, Corredor. | Una trampa no detiene a un Glider. Construye torres que alcancen el aire y usa una descarga o una gran explosión contra cada Hover Bot.

## W6-L2 Hangar Nine

**Level facts.** Two rifts at the hangar doors, two roads that join on one long runway to the radar post. Jet Troopers (fast fliers, metal coat). Riot Mechs (slow, metal coat and shell). New: Sonic Cannon (on the road; slows and pushes back, ground and air; at most 2). Locks: open first parts (robot), the flex (cabin), y as a vowel.

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w6-l02-open-v2-1` (new)
  - Voice: Hangar Nine, Runner. A rift is open at each hangar door, and the two roads join on one long runway. We hold the radar post at the end. Jet Troopers fly fast in metal coats. Riot Mechs are slow, but a shell helps them take a lot of hits.
  - Captions: Hangar Nine, Runner. A rift is open at each hangar door, and the two roads join on one long runway. We hold the radar post at the end. | Jet Troopers fly fast in metal coats. Riot Mechs are slow, but a shell helps them take a lot of hits.
  - Spanish: El Hangar Nueve, Corredor. Hay una grieta abierta en cada puerta y los dos caminos se unen en una pista larga. Defendemos el puesto de radar al final. | Los Jet Troopers vuelan rápido con capas de metal. Los Riot Mechs son lentos, pero llevan un caparazón y aguantan muchos golpes.
- `w6-l02-open-v2-2` (new)
  - Voice: Your new Sonic Cannon goes on the road. Its blast slows robots on the ground and in the air, and pushes them back. If one consonant sits in the middle, try the long sound first, as in robot. Not a word? Flex to the short sound, as in cabin.
  - Captions: Your new Sonic Cannon goes on the road. Its blast slows robots on the ground and in the air, and pushes them back. | If one consonant sits in the middle, try the long sound first, as in robot. Not a word? Flex to the short sound, as in cabin.
  - Spanish: Tu nuevo Cañón Sónico va en el camino. Su onda frena a los robots en la tierra y en el aire, y los empuja hacia atrás. | Si hay una sola consonante en el medio, prueba primero el sonido largo, como en robot. ¿No es una palabra? Cambia al sonido corto, como en cabin.

**Victory**

- `w6-l02-vic-v2-1` (new)
  - Voice: Hangar Nine is ours! Both doors are sealed, and the radar post still turns. Long sound, short sound, you tried them both. Good readers check if a word makes sense.
  - Captions: Hangar Nine is ours! Both doors are sealed, and the radar post still turns. | Long sound, short sound, you tried them both. Good readers check if a word makes sense.
  - Spanish: ¡El Hangar Nueve es nuestro! Las dos puertas están selladas y el puesto de radar sigue girando. | Sonido largo, sonido corto, probaste los dos. Los buenos lectores revisan si una palabra tiene sentido.
- `w6-l02-vic-v2-2` (new)
  - Voice: Next we climb to the Cloud Deck, a ring of planks high in the clouds. Cloud Rays hide in the mist up there, so we will need sharp eyes. Rest up, Runner.
  - Captions: Next we climb to the Cloud Deck, a ring of planks high in the clouds. | Cloud Rays hide in the mist up there, so we will need sharp eyes. Rest up, Runner.
  - Spanish: Ahora subimos a la Cubierta de Nubes, un anillo de tablas en lo alto, entre las nubes. | Allí los Cloud Rays se esconden en la niebla, así que vamos a necesitar buena vista. Descansa, Corredor.

**Defeat**

- `w6-l02-def-v2-1` (new)
  - Voice: The mechs pushed down the runway and took the radar post. Shake it off, Runner. Zaps and big blasts go through a mech's shell. Set a Sonic Cannon on the road where your towers can reach, so they get more time to hit.
  - Captions: The mechs pushed down the runway and took the radar post. Shake it off, Runner. | Zaps and big blasts go through a mech's shell. Set a Sonic Cannon on the road where your towers can reach, so they get more time to hit.
  - Spanish: Los Mechs avanzaron por la pista y tomaron el puesto de radar. Ánimo, Corredor. | Las descargas y las grandes explosiones atraviesan el caparazón de un Mech. Pon un Cañón Sónico en el camino donde alcancen tus torres, para que tengan más tiempo de golpear.

## W6-L3 Cloud Deck

**Level facts.** Two rifts on the west side, two roads around one big open well, then the beacon. Cloud Rays (fly, hidden until a Radar Tower or Sentinel Lens sees them; visible on Easy). Storm Mechs (a zap does nothing). New: Radar Tower (shows hidden creatures in its ring). Locks: a consonant and le at the end (candle, table), three consonants in the middle (hundred).

**Check.** Only a caption-only stand-in before. All new. The ray lines do not say the rays are always hidden from the student, because Easy shows them.

**Opening**

- `w6-l03-open-v2-1` (new)
  - Voice: The Cloud Deck, Runner, high above the docks. Two roads run around one big hole in the planks, and we hold the beacon where they end. Cloud Rays fly hidden in the mist. Storm Mechs soak up every zap, so a zap will not harm them.
  - Captions: The Cloud Deck, Runner, high above the docks. Two roads run around one big hole in the planks, and we hold the beacon where they end. | Cloud Rays fly hidden in the mist. Storm Mechs soak up every zap, so a zap will not harm them.
  - Spanish: La Cubierta de Nubes, Corredor, muy por encima de los muelles. Dos caminos rodean un gran hoyo en las tablas y defendemos la baliza donde terminan. | Los Cloud Rays vuelan escondidos en la niebla. Los Storm Mechs absorben cada descarga, así que una descarga no les hace daño.
- `w6-l03-open-v2-2` (new)
  - Voice: Your new Radar Tower finds hidden rays, and then every tower can aim at them. Use frost, flame, or a blast on the mechs. If a word ends in a consonant and l e, count back three letters and split there, as in candle. Keep a blend in one part, as in hundred.
  - Captions: Your new Radar Tower finds hidden rays, and then every tower can aim at them. Use frost, flame, or a blast on the mechs. | If a word ends in a consonant and le, count back three letters and split there, as in candle. Keep a blend in one part, as in hundred.
  - Spanish: Tu nueva Torre de Radar encuentra a los Rays escondidos, y entonces todas las torres pueden apuntarles. Usa escarcha, fuego o una explosión contra los Mechs. | Si una palabra termina en consonante más "le", cuenta tres letras desde el final y separa ahí, como en candle. Deja juntas las consonantes que van juntas, como en hundred.

**Victory**

- `w6-l03-vic-v2-1` (new)
  - Voice: The Cloud Deck is held! You fought in the mist, and the beacon still shines. Count back, split, and read. You made long words look easy.
  - Captions: The Cloud Deck is held! You fought in the mist, and the beacon still shines. | Count back, split, and read. You made long words look easy.
  - Spanish: ¡La Cubierta de Nubes resiste! Peleaste en la niebla y la baliza sigue brillando. | Cuenta, separa y lee. Hiciste que las palabras largas parecieran fáciles.
- `w6-l03-vic-v2-2` (new)
  - Voice: Do you hear the thunder? The Storm Gantry is next, a steel frame in the middle of a storm. Giant Airships drift in there, and each one carries Jet Troopers. Rest up, Runner.
  - Captions: Do you hear the thunder? The Storm Gantry is next, a steel frame in the middle of a storm. | Giant Airships drift in there, and each one carries Jet Troopers. Rest up, Runner.
  - Spanish: ¿Oyes los truenos? Sigue la Grúa de la Tormenta, una torre de acero en medio de una tormenta. | Allí llegan Airships gigantes y cada uno lleva Jet Troopers. Descansa, Corredor.

**Defeat**

- `w6-l03-def-v2-1` (new)
  - Voice: The rays slipped by in the mist, and the beacon went dark. Shake it off, Runner. Put a Radar Tower or a Sentinel Lens by the road to show the rays. A zap does nothing to a Storm Mech, so hit it with frost, flame, or a blast.
  - Captions: The rays slipped by in the mist, and the beacon went dark. Shake it off, Runner. | Put a Radar Tower or a Sentinel Lens by the road to show the rays. A zap does nothing to a Storm Mech, so hit it with frost, flame, or a blast.
  - Spanish: Los Rays pasaron en la niebla y la baliza se apagó. Ánimo, Corredor. | Pon una Torre de Radar o una Lente Centinela junto al camino para mostrar a los Rays. Una descarga no le hace nada a un Storm Mech, así que golpéalo con escarcha, fuego o una explosión.

## W6-L4 Storm Gantry

**Level facts.** Two rifts at the top, two roads that meet on one cross beam, then the storm rod. Airships (slow, metal coat; three Jet Troopers come out when one is shot down). Hornet Drones (fly; jam a tower near the road for 2 seconds; cannot jam a road trap). New: Missile Silo (whole-map reach, slow, big blast). Locks: three or four parts (fantastic), two vowels that split (lion).

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w6-l04-open-v2-1` (new)
  - Voice: The Storm Gantry, Runner. Two roads meet on one cross beam, and we hold the storm rod below it. Airships are slow giants. Shoot one down, and three Jet Troopers fly out. Hornet Drones sting a tower near the road and jam it for a moment.
  - Captions: The Storm Gantry, Runner. Two roads meet on one cross beam, and we hold the storm rod below it. | Airships are slow giants. Shoot one down, and three Jet Troopers fly out. Hornet Drones sting a tower near the road and jam it for a moment.
  - Spanish: La Grúa de la Tormenta, Corredor. Dos caminos se unen en una viga y defendemos el pararrayos que está abajo. | Los Airships son gigantes lentos. Si derribas uno, salen volando tres Jet Troopers. Los Hornet Drones pican una torre cerca del camino y la bloquean un momento.
- `w6-l04-open-v2-2` (new)
  - Voice: Your new Missile Silo can reach the far end of the map. It is slow, but the blast is big, so hit the airships early. A long word is just more parts. Split it and read each part, as in fantastic. Two vowels can split, too, as in lion.
  - Captions: Your new Missile Silo can reach the far end of the map. It is slow, but the blast is big, so hit the airships early. | A long word is just more parts. Split it and read each part, as in fantastic. Two vowels can split, too, as in lion.
  - Spanish: Tu nuevo Silo de Misiles alcanza el otro extremo del mapa. Es lento, pero la explosión es grande, así que golpea pronto a los Airships. | Una palabra larga solo tiene más partes. Sepárala y lee cada parte, como en fantastic. Dos vocales también se pueden separar, como en lion.

**Victory**

- `w6-l04-vic-v2-1` (new)
  - Voice: The Storm Gantry is held! The storm rod still stands, and the thunder is moving off. You read words with three and four parts, one part at a time. I am proud of you.
  - Captions: The Storm Gantry is held! The storm rod still stands, and the thunder is moving off. | You read words with three and four parts, one part at a time. I am proud of you.
  - Spanish: ¡La Grúa de la Tormenta resiste! El pararrayos sigue en pie y los truenos se alejan. | Leíste palabras de tres y cuatro partes, una parte a la vez. Estoy orgullosa de ti.
- `w6-l04-vic-v2-2` (new)
  - Voice: Look up, Runner. That is Overlord Spire, the fortress that sends out all these machines. The robot in charge waits behind its gate. Rest up, and bring everything you have.
  - Captions: Look up, Runner. That is Overlord Spire, the fortress that sends out all these machines. | The robot in charge waits behind its gate. Rest up, and bring everything you have.
  - Spanish: Mira hacia arriba, Corredor. Esa es la Torre del Supremo, la fortaleza que envía todas estas máquinas. | El robot que manda espera detrás de la puerta. Descansa y trae todo lo que tienes.

**Defeat**

- `w6-l04-def-v2-1` (new)
  - Voice: The airships came too close, and the storm rod fell. Shake it off, Runner. Shoot an airship down far from the rod, so you have time to stop the troopers that fly out. Build some towers back from the road, where a Hornet Drone cannot jam them.
  - Captions: The airships came too close, and the storm rod fell. Shake it off, Runner. | Shoot an airship down far from the rod, so you have time to stop the troopers that fly out. Build some towers back from the road, where a Hornet Drone cannot jam them.
  - Spanish: Los Airships se acercaron demasiado y el pararrayos cayó. Ánimo, Corredor. | Derriba cada Airship lejos del pararrayos, para tener tiempo de detener a los Troopers que salen. Construye algunas torres lejos del camino, donde un Hornet Drone no pueda bloquearlas.

## W6-L5 Overlord Spire (boss)

**Level facts.** One rift in the fortress gate, one road that winds down the terraces to the beacon. Escort Gunships (big fliers, metal coat) with every World 6 machine. The Skyport Overlord (Final Wave only; metal coat and shell; cannot be held; at two points it calls two Escort Gunships). New: Orbital Laser (whole map, passes a shell, burns harder on one target). Locks: every way to split a word. Rift Seal.

**Check.** Only a caption-only stand-in before. Opening and defeat new. No victory scene: a boss win plays the World 6 video (S-550).

**Opening**

- `w6-l05-open-v2-1` (new)
  - Voice: Overlord Spire, Runner. One road winds down from the fortress gate, and we hold the beacon at the bottom. The machines of the skyport are all here, and Escort Gunships fly with them. The Skyport Overlord comes last, huge and slow, in a metal coat and a shell.
  - Captions: Overlord Spire, Runner. One road winds down from the fortress gate, and we hold the beacon at the bottom. The machines of the skyport are all here, and Escort Gunships fly with them. | The Skyport Overlord comes last, huge and slow, in a metal coat and a shell.
  - Spanish: La Torre del Supremo, Corredor. Un camino baja dando vueltas desde la puerta de la fortaleza y defendemos la baliza de abajo. Aquí están todas las máquinas del puerto y los Escort Gunships vuelan con ellas. | El Skyport Overlord llega al final, enorme y lento, con una capa de metal y un caparazón.
- `w6-l05-open-v2-2` (new)
  - Voice: Your new Orbital Laser fires a beam from the sky that goes right past a shell. When you hurt the Overlord, it calls gunships, so guard the sky. Split words every way you know, fill the locks, read the Rift Seal, and bring the Final Wave.
  - Captions: Your new Orbital Laser fires a beam from the sky that goes right past a shell. When you hurt the Overlord, it calls gunships, so guard the sky. | Split words every way you know, fill the locks, read the Rift Seal, and bring the Final Wave.
  - Spanish: Tu nuevo Láser Orbital dispara desde el cielo un rayo que atraviesa un caparazón. Cuando hieres al Overlord, llama Gunships, así que vigila el cielo. | Separa las palabras de todas las formas que conoces, llena los candados, lee el Sello de la Grieta y trae la Oleada Final.

**Victory.** None. A boss win plays its video.

**Defeat**

- `w6-l05-def-v2-1` (new)
  - Voice: The Overlord walked down from its gate, and the beacon went dark. Shake it off, Runner. Nothing can hold it in place. Use a beam to get past the shell, and keep towers that can hit the air ready for the gunships it calls.
  - Captions: The Overlord walked down from its gate, and the beacon went dark. Shake it off, Runner. | Nothing can hold it in place. Use a beam to get past the shell, and keep towers that can hit the air ready for the gunships it calls.
  - Spanish: El Overlord bajó desde su puerta y la baliza se apagó. Ánimo, Corredor. | Nada puede sujetarlo. Usa un rayo para atravesar el caparazón y ten listas torres que alcancen el aire para los Gunships que llama.

## W7-L1 Vault Gate

**Level facts.** World 7, The Sunken Vault. One rift in an old gate; the road splits around a flooded floor and joins again before the camp. Vault Guardians (stone; arrows and rail shots do nothing; light, flame or a zap). Tomb Swarm (little, fast, many). New: Chrono Tower (slows ground and air, little harm, at most 2). Locks: -s and -es, -ed, -ing.

**Check.** Only a caption-only stand-in before. All new. The opening also introduces World 7, because the boss victory before it is the video. The endings are taught with whole words (plans, jumped, hoping), because a voice reads -ed and -es badly alone.

**Opening**

- `w7-l01-open-v2-1` (new)
  - Voice: Welcome to the Sunken Vault, Runner. A rift glows in the old gate. The road splits around a flooded floor, and both sides lead to our camp. Vault Guardians are stone giants, and arrows bounce off them. Tomb Swarms are little bugs that rush in by the crowd.
  - Captions: Welcome to the Sunken Vault, Runner. A rift glows in the old gate. The road splits around a flooded floor, and both sides lead to our camp. | Vault Guardians are stone giants, and arrows bounce off them. Tomb Swarms are little bugs that rush in by the crowd.
  - Spanish: Bienvenido a la Bóveda Hundida, Corredor. Una grieta brilla en la vieja puerta. El camino se divide alrededor de un piso inundado y los dos lados llevan a nuestro campamento. | Los Vault Guardians son gigantes de piedra y las flechas rebotan en ellos. Los Tomb Swarms son bichos pequeños que llegan en multitud.
- `w7-l01-open-v2-2` (new)
  - Voice: Your new Chrono Tower slows time inside its ring, on the road and in the air. It does little harm, so set strong towers next to it. Words have endings now, as in plans, jumped, and hoping. Read the base word, then its ending, to seal the gate.
  - Captions: Your new Chrono Tower slows time inside its ring, on the road and in the air. It does little harm, so set strong towers next to it. | Words have endings now, as in plans, jumped, and hoping. Read the base word, then its ending, to seal the gate.
  - Spanish: Tu nueva Torre del Tiempo hace que todo vaya más lento dentro de su anillo, en el camino y en el aire. Hace poco daño, así que pon torres fuertes a su lado. | Ahora las palabras tienen terminaciones, como en plans, jumped y hoping. Lee la palabra base y luego su terminación para sellar la puerta.

**Victory**

- `w7-l01-vic-v2-1` (new)
  - Voice: Vault Gate is sealed! The stone giants have stopped, and our camp is safe. You found the base word under every ending. That is how a big word gets small.
  - Captions: Vault Gate is sealed! The stone giants have stopped, and our camp is safe. | You found the base word under every ending. That is how a big word gets small.
  - Spanish: ¡Puerta de la Bóveda sellada! Los gigantes de piedra se detuvieron y nuestro campamento está a salvo. | Encontraste la palabra base debajo de cada terminación. Así una palabra grande se hace pequeña.
- `w7-l01-vic-v2-2` (new)
  - Voice: We go deeper now, to the Rune Hall, a room of carved stones that glow. Rune Golems march there, and a shell of runes guards each one. Rest up, Runner.
  - Captions: We go deeper now, to the Rune Hall, a room of carved stones that glow. | Rune Golems march there, and a shell of runes guards each one. Rest up, Runner.
  - Spanish: Ahora vamos más adentro, al Salón de las Runas, una sala de piedras talladas que brillan. | Allí marchan los Rune Golems y un caparazón de runas protege a cada uno. Descansa, Corredor.

**Defeat**

- `w7-l01-def-v2-1` (new)
  - Voice: The stone giants walked through our shots and took the camp. Shake it off, Runner. Arrows and rail shots bounce off a Guardian. Use light, flame, or a zap. Slow the bugs down first, then hit the whole swarm with a blast.
  - Captions: The stone giants walked through our shots and took the camp. Shake it off, Runner. | Arrows and rail shots bounce off a Guardian. Use light, flame, or a zap. Slow the bugs down first, then hit the whole swarm with a blast.
  - Spanish: Los gigantes de piedra caminaron entre nuestros disparos y tomaron el campamento. Ánimo, Corredor. | Las flechas y los disparos de riel rebotan en un Guardian. Usa luz, fuego o una descarga. Primero frena a los bichos y luego golpea a todo el enjambre con una explosión.

## W7-L2 Rune Hall

**Level facts.** Two rifts in two old doors; the roads cross between carved rune stones, then run to the camp. Rune Golems (while the rune shell is up most hits do a third of their harm; only a zap cracks it, for 4 seconds, then it grows back). Glyph Wisps (fastest in the vault, hidden; visible on Easy). New: Arc Lance (one long zap bolt). Locks: -er and -est, -ly, -ful and -less, -ness and -ment.

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w7-l02-open-v2-1` (new)
  - Voice: The Rune Hall, Runner. Two old doors stand open, and their roads cross on the way to our camp. A Rune Golem wears a glowing shell, and most hits do little while the shell is up. Glyph Wisps are the fastest beasts in the vault, and they hide in the dark.
  - Captions: The Rune Hall, Runner. Two old doors stand open, and their roads cross on the way to our camp. | A Rune Golem wears a glowing shell, and most hits do little while the shell is up. Glyph Wisps are the fastest beasts in the vault, and they hide in the dark.
  - Spanish: El Salón de las Runas, Corredor. Hay dos puertas viejas abiertas y sus caminos se cruzan antes de llegar a nuestro campamento. | Un Rune Golem lleva un caparazón que brilla, y casi todos los golpes hacen poco mientras está activo. Los Glyph Wisps son las bestias más rápidas de la bóveda y se esconden en la oscuridad.
- `w7-l02-open-v2-2` (new)
  - Voice: Your new Arc Lance shoots a zap far down the road, and a zap cracks a rune shell. The shell grows back, so keep the zaps coming. Endings build longer words here, as in faster, quickly, careless, and darkness. Read the base word, then its ending.
  - Captions: Your new Arc Lance shoots a zap far down the road, and a zap cracks a rune shell. The shell grows back, so keep the zaps coming. | Endings build longer words here, as in faster, quickly, careless, and darkness. Read the base word, then its ending.
  - Spanish: Tu nueva Lanza Eléctrica dispara una descarga muy lejos por el camino, y una descarga rompe un caparazón de runas. El caparazón vuelve a crecer, así que sigue con las descargas. | Aquí las terminaciones forman palabras más largas, como en faster, quickly, careless y darkness. Lee la palabra base y luego su terminación.

**Victory**

- `w7-l02-vic-v2-1` (new)
  - Voice: The Rune Hall is quiet! Both doors are shut, and our camp is safe. You took long words apart and put them back together. That is strong reading.
  - Captions: The Rune Hall is quiet! Both doors are shut, and our camp is safe. | You took long words apart and put them back together. That is strong reading.
  - Spanish: ¡El Salón de las Runas está en calma! Las dos puertas están cerradas y nuestro campamento está a salvo. | Separaste palabras largas y las volviste a juntar. Eso es leer muy bien.
- `w7-l02-vic-v2-2` (new)
  - Voice: I see gold light up ahead. The Gilded Crypt is next, a hall of gold statues with three open doors. Its beetles wear thick coats of gold, and its spiders are made of crystal. Rest up, Runner.
  - Captions: I see gold light up ahead. The Gilded Crypt is next, a hall of gold statues with three open doors. | Its beetles wear thick coats of gold, and its spiders are made of crystal. Rest up, Runner.
  - Spanish: Veo una luz dorada más adelante. Sigue la Cripta Dorada, una sala de estatuas de oro con tres puertas abiertas. | Sus escarabajos llevan capas gruesas de oro y sus arañas son de cristal. Descansa, Corredor.

**Defeat**

- `w7-l02-def-v2-1` (new)
  - Voice: The golems kept their shells up and marched into camp. Shake it off, Runner. Only a zap cracks a rune shell, and the shell grows back. Set two or three zap towers close together. Add a Radar Tower or a Sentinel Lens to show the wisps.
  - Captions: The golems kept their shells up and marched into camp. Shake it off, Runner. | Only a zap cracks a rune shell, and the shell grows back. Set two or three zap towers close together. Add a Radar Tower or a Sentinel Lens to show the wisps.
  - Spanish: Los Golems mantuvieron sus caparazones y entraron al campamento. Ánimo, Corredor. | Solo una descarga rompe un caparazón de runas, y el caparazón vuelve a crecer. Pon dos o tres torres de descarga juntas. Agrega una Torre de Radar o una Lente Centinela para mostrar a los Wisps.

## W7-L3 Gilded Crypt

**Level facts.** Three rifts in three doors, three roads between gold statues; two join first, and the third joins near the camp. Gilded Beetles (slow, a gold coat stops most of each hit; the Gamma Ray passes it). Crystal Spiders (fast; beams of light do nothing; one splits into three Tomb Swarm bugs). New: Gamma Ray (passes a coat; the beast glows and keeps losing health). Locks: un-, re-, pre-, dis- and mis-.

**Check.** Only a caption-only stand-in before. All new. The prefixes are taught with whole words, because a voice reads re- and pre- badly alone.

**Opening**

- `w7-l03-open-v2-1` (new)
  - Voice: The Gilded Crypt, Runner. Three doors stand open in this hall of gold statues, and three roads run to our camp. Gilded Beetles are slow, and a thick gold coat stops most of each hit. Crystal Spiders are fast, and a beam of light bounces right off them.
  - Captions: The Gilded Crypt, Runner. Three doors stand open in this hall of gold statues, and three roads run to our camp. | Gilded Beetles are slow, and a thick gold coat stops most of each hit. Crystal Spiders are fast, and a beam of light bounces right off them.
  - Spanish: La Cripta Dorada, Corredor. Hay tres puertas abiertas en esta sala de estatuas de oro y tres caminos llevan a nuestro campamento. | Los Gilded Beetles son lentos y una capa gruesa de oro detiene casi todo el daño de cada golpe. Los Crystal Spiders son rápidos y los rayos de luz rebotan en ellos.
- `w7-l03-open-v2-2` (new)
  - Voice: Your new Gamma Ray goes right past a gold coat. A beast it hits keeps glowing, and the glow keeps hurting it. When a spider breaks, three small bugs run out. A word part goes first here, as in unlock, restart, prepaid, and disagree. Read the prefix, then the base.
  - Captions: Your new Gamma Ray goes right past a gold coat. A beast it hits keeps glowing, and the glow keeps hurting it. When a spider breaks, three small bugs run out. | A word part goes first here, as in unlock, restart, prepaid, and disagree. Read the prefix, then the base.
  - Spanish: Tu nuevo Rayo Gamma atraviesa una capa de oro. La bestia que golpea se queda brillando, y ese brillo le sigue haciendo daño. Cuando una araña se rompe, salen tres bichos pequeños. | Aquí una parte de la palabra va primero, como en unlock, restart, prepaid y disagree. Lee el prefijo y luego la palabra base.

**Victory**

- `w7-l03-vic-v2-1` (new)
  - Voice: The Gilded Crypt is sealed! You watched three doors at once, and our camp still stands. You read the prefix, then the base, and the word opened right up.
  - Captions: The Gilded Crypt is sealed! You watched three doors at once, and our camp still stands. | You read the prefix, then the base, and the word opened right up.
  - Spanish: ¡Cripta Dorada sellada! Vigilaste tres puertas a la vez y nuestro campamento sigue en pie. | Leíste el prefijo, luego la palabra base, y la palabra se abrió.
- `w7-l03-vic-v2-2` (new)
  - Voice: Do you hear that hiss? Sand is pouring into the next room. We go to the Shifting Sands. Sand Wraiths run there, and shots go right past them. Rest up, Runner.
  - Captions: Do you hear that hiss? Sand is pouring into the next room. We go to the Shifting Sands. | Sand Wraiths run there, and shots go right past them. Rest up, Runner.
  - Spanish: ¿Oyes ese sonido? Está entrando arena en la próxima sala. Vamos a las Arenas Movedizas. | Allí corren los Sand Wraiths y los disparos los atraviesan. Descansa, Corredor.

**Defeat**

- `w7-l03-def-v2-1` (new)
  - Voice: The beetles soaked up our shots and reached the camp. Shake it off, Runner. A Gamma Ray goes past the gold coat, so build one near the camp, where the roads meet. Beams do nothing to a spider, so use a zap or a blast on it.
  - Captions: The beetles soaked up our shots and reached the camp. Shake it off, Runner. | A Gamma Ray goes past the gold coat, so build one near the camp, where the roads meet. Beams do nothing to a spider, so use a zap or a blast on it.
  - Spanish: Los escarabajos aguantaron nuestros disparos y llegaron al campamento. Ánimo, Corredor. | Un Rayo Gamma atraviesa la capa de oro, así que construye uno cerca del campamento, donde se unen los caminos. Los rayos de luz no le hacen nada a una araña, así que usa una descarga o una explosión.

## W7-L4 Shifting Sands

**Level facts.** One rift in one door; the road splits around a pit of sand, and both sides run to the camp. Sand Wraiths (fast; shots and blasts go past; light hurts them; an Ion Beam hit makes them solid for 3 seconds). Shadow Twins (hidden, visible on Easy; one splits into two Glyph Wisps). New: Ion Beam (light, stronger the longer it stays). Locks: -tion and -sion, -ture, -able, roots.

**Check.** Only a caption-only stand-in before. All new. The Laser Turret named in the defeat does light damage and is on the level's build bar.

**Opening**

- `w7-l04-open-v2-1` (new)
  - Voice: The Shifting Sands, Runner. One door is open, and the road splits around a pit of sand. Both sides lead to our camp. Sand Wraiths are fast, and shots and blasts go right past them. Shadow Twins hide in the dark, and when one breaks, it splits into two wisps.
  - Captions: The Shifting Sands, Runner. One door is open, and the road splits around a pit of sand. Both sides lead to our camp. | Sand Wraiths are fast, and shots and blasts go right past them. Shadow Twins hide in the dark, and when one breaks, it splits into two wisps.
  - Spanish: Las Arenas Movedizas, Corredor. Hay una puerta abierta y el camino se divide alrededor de un pozo de arena. Los dos lados llevan a nuestro campamento. | Los Sand Wraiths son rápidos y los disparos y las explosiones los atraviesan. Los Shadow Twins se esconden en la oscuridad y, cuando uno se rompe, se divide en dos Wisps.
- `w7-l04-open-v2-2` (new)
  - Voice: When your new Ion Beam hits a wraith, the sand turns solid for a moment, and then every cannon can hit it. Endings get longer here, as in action, picture, and readable. Some words have a root inside, as in report. Find the parts, and read them in order.
  - Captions: When your new Ion Beam hits a wraith, the sand turns solid for a moment, and then every cannon can hit it. | Endings get longer here, as in action, picture, and readable. Some words have a root inside, as in report. Find the parts, and read them in order.
  - Spanish: Cuando tu nuevo Rayo de Iones le da a un Wraith, la arena se vuelve sólida por un momento, y entonces todos los cañones le dan. | Aquí las terminaciones son más largas, como en action, picture y readable. Algunas palabras tienen una raíz adentro, como en report. Busca las partes y léelas en orden.

**Victory**

- `w7-l04-vic-v2-1` (new)
  - Voice: The Shifting Sands are still! The door is shut, and our camp is safe. You found the root, added the ending, and read the word. I am proud of you.
  - Captions: The Shifting Sands are still! The door is shut, and our camp is safe. | You found the root, added the ending, and read the word. I am proud of you.
  - Spanish: ¡Las Arenas Movedizas están quietas! La puerta está cerrada y nuestro campamento está a salvo. | Encontraste la raíz, agregaste la terminación y leíste la palabra. Estoy orgullosa de ti.
- `w7-l04-vic-v2-2` (new)
  - Voice: Only one door is left, and the Vault Keeper sits behind it. It is the oldest and strongest beast in the vault. Rest up, Runner, and bring everything you have.
  - Captions: Only one door is left, and the Vault Keeper sits behind it. | It is the oldest and strongest beast in the vault. Rest up, Runner, and bring everything you have.
  - Spanish: Solo queda una puerta y el Vault Keeper está sentado detrás de ella. | Es la bestia más antigua y más fuerte de la bóveda. Descansa, Corredor, y trae todo lo que tienes.

**Defeat**

- `w7-l04-def-v2-1` (new)
  - Voice: The wraiths ran right through our shots and took the camp. Shake it off, Runner. Light can hurt sand. Build an Ion Beam or a Laser Turret, and let the Ion Beam turn a wraith solid for your cannons. A Radar Tower or a Sentinel Lens shows the twins.
  - Captions: The wraiths ran right through our shots and took the camp. Shake it off, Runner. | Light can hurt sand. Build an Ion Beam or a Laser Turret, and let the Ion Beam turn a wraith solid for your cannons. A Radar Tower or a Sentinel Lens shows the twins.
  - Spanish: Los Wraiths corrieron entre nuestros disparos y tomaron el campamento. Ánimo, Corredor. | La luz sí le hace daño a la arena. Construye un Rayo de Iones o una Torreta Láser, y deja que el Rayo de Iones vuelva sólido a un Wraith para tus cañones. Una Torre de Radar o una Lente Centinela muestra a los Twins.

## W7-L5 Keeper Throne (boss)

**Level facts.** One rift behind the throne, one road with a long stretch across the room to the camp. Vault Drakes (fly, made of sand). The Vault Keeper (Final Wave only; gold coat and shell; cannot be held; at two points it turns to sand for 3 seconds, and then only light or the sniper hurts it until an Ion Beam makes it solid). New: Phase Sniper (very long reach, no coat stops it, hits sand, sees hidden beasts, at most 3). Locks: every word part of the vault. Rift Seal.

**Check.** Only a caption-only stand-in before. Opening and defeat new. No victory scene: a boss win plays the World 7 video (S-551).

**Opening**

- `w7-l05-open-v2-1` (new)
  - Voice: Keeper Throne, Runner, the last room of the vault. One road comes down from the throne and runs across the whole room to our camp. Vault Drakes are made of sand, and they fly. The Vault Keeper comes last, huge and slow, in a thick coat of gold.
  - Captions: Keeper Throne, Runner, the last room of the vault. One road comes down from the throne and runs across the whole room to our camp. | Vault Drakes are made of sand, and they fly. The Vault Keeper comes last, huge and slow, in a thick coat of gold.
  - Spanish: El Trono del Guardián, Corredor, la última sala de la bóveda. Un camino baja desde el trono y cruza toda la sala hasta nuestro campamento. | Los Vault Drakes son de arena y vuelan. El Vault Keeper llega al final, enorme y lento, con una capa gruesa de oro.
- `w7-l05-open-v2-2` (new)
  - Voice: Your new Phase Sniper shoots from very far away. No coat can stop its shot, and it can hit sand. When you hurt the Keeper, it turns to sand for a moment. Read every word part you know, fill the locks, read the Rift Seal, and bring the Final Wave.
  - Captions: Your new Phase Sniper shoots from very far away. No coat can stop its shot, and it can hit sand. When you hurt the Keeper, it turns to sand for a moment. | Read every word part you know, fill the locks, read the Rift Seal, and bring the Final Wave.
  - Spanish: Tu nuevo Francotirador de Fase dispara desde muy lejos. Ninguna capa detiene su disparo y le da a la arena. Cuando hieres al Keeper, se vuelve arena por un momento. | Lee todas las partes de palabras que conoces, llena los candados, lee el Sello de la Grieta y trae la Oleada Final.

**Victory.** None. A boss win plays its video.

**Defeat**

- `w7-l05-def-v2-1` (new)
  - Voice: The Keeper walked across the room, and our camp fell. Shake it off, Runner. Nothing can hold it in place. Light, a zap, or the sniper goes past its shell. When it turns to sand, hit it with an Ion Beam to make it solid.
  - Captions: The Keeper walked across the room, and our camp fell. Shake it off, Runner. | Nothing can hold it in place. Light, a zap, or the sniper goes past its shell. When it turns to sand, hit it with an Ion Beam to make it solid.
  - Spanish: El Keeper cruzó la sala y nuestro campamento cayó. Ánimo, Corredor. | Nada puede sujetarlo. La luz, una descarga o el francotirador atraviesan su caparazón. Cuando se vuelve arena, dale con un Rayo de Iones para volverlo sólido.

## W8-L1 Rift Edge

**Level facts.** World 8, The Rift Core. Two rifts, two roads side by side with a glowing crack between them, then the camp. Rift Wraiths (fast; shots and blasts go past; light hurts them; the Ion Beam makes them solid). Void Hulks (slow giants, thick plates; frost barely slows them more). New: Photon Cannon (wide, slow blast; plates do not stop it; hurts a wraith). Locks: Latin prefixes (connect, import, submarine, transport).

**Check.** Only a caption-only stand-in before. All new. The opening also introduces World 8, because the boss victory before it is the video. The opening says most shots go past a wraith, because the new Photon Cannon's blast does not.

**Opening**

- `w8-l01-open-v2-1` (new)
  - Voice: Welcome to the Rift Core, Runner. This is where the rifts begin. Two roads run side by side along a glowing crack in the ground, and both end at our camp. Rift Wraiths are fast, and most shots go right past them. Void Hulks are slow giants in thick plates.
  - Captions: Welcome to the Rift Core, Runner. This is where the rifts begin. Two roads run side by side along a glowing crack in the ground, and both end at our camp. | Rift Wraiths are fast, and most shots go right past them. Void Hulks are slow giants in thick plates.
  - Spanish: Bienvenido al Núcleo de la Grieta, Corredor. Aquí es donde empiezan las grietas. Dos caminos van lado a lado junto a una grieta que brilla en el suelo y los dos terminan en nuestro campamento. | Los Rift Wraiths son rápidos y casi todos los disparos los atraviesan. Los Void Hulks son gigantes lentos con placas gruesas.
- `w8-l01-open-v2-2` (new)
  - Voice: Your new Photon Cannon sends out a slow, wide blast of light. Plates do not stop it, and it can hurt a wraith. Words here start with old Latin parts, as in connect, import, submarine, and transport. Learn the part, and you can read many more words.
  - Captions: Your new Photon Cannon sends out a slow, wide blast of light. Plates do not stop it, and it can hurt a wraith. | Words here start with old Latin parts, as in connect, import, submarine, and transport. Learn the part, and you can read many more words.
  - Spanish: Tu nuevo Cañón de Fotones lanza una explosión de luz lenta y ancha. Las placas no la detienen y le hace daño a un Wraith. | Aquí las palabras empiezan con partes antiguas del latín, como en connect, import, submarine y transport. Aprende la parte y podrás leer muchas palabras más.

**Victory**

- `w8-l01-vic-v2-1` (new)
  - Voice: Rift Edge is sealed! Both rifts are shut, and our camp is safe. One small word part helped you read word after word. That is real power.
  - Captions: Rift Edge is sealed! Both rifts are shut, and our camp is safe. | One small word part helped you read word after word. That is real power.
  - Spanish: ¡Borde de la Grieta sellado! Las dos grietas están cerradas y nuestro campamento está a salvo. | Una pequeña parte te ayudó a leer palabra tras palabra. Eso es poder de verdad.
- `w8-l01-vic-v2-2` (new)
  - Voice: The road goes deeper now. The Null Field is next, where one road crosses over itself. No tower can stand on its black glass, and beams bounce off its Mirror Knights. Rest up, Runner.
  - Captions: The road goes deeper now. The Null Field is next, where one road crosses over itself. | No tower can stand on its black glass, and beams bounce off its Mirror Knights. Rest up, Runner.
  - Spanish: Ahora el camino va más adentro. Sigue el Campo Nulo, donde un camino se cruza consigo mismo. | Ninguna torre puede pararse en su vidrio negro y los rayos de luz rebotan en sus Mirror Knights. Descansa, Corredor.

**Defeat**

- `w8-l01-def-v2-1` (new)
  - Voice: The hulks walked through everything we had and took the camp. Shake it off, Runner. Start to hit a hulk early, and do not stop. A Photon Cannon or a Gamma Ray goes right through its plates. Light can hurt the wraiths, too.
  - Captions: The hulks walked through everything we had and took the camp. Shake it off, Runner. | Start to hit a hulk early, and do not stop. A Photon Cannon or a Gamma Ray goes right through its plates. Light can hurt the wraiths, too.
  - Spanish: Los Hulks caminaron entre todo lo que teníamos y tomaron el campamento. Ánimo, Corredor. | Empieza a golpear pronto a un Hulk y no pares. Un Cañón de Fotones o un Rayo Gamma atraviesa sus placas. La luz también les hace daño a los Wraiths.

## W8-L2 Null Field

**Level facts.** One rift, one road that crosses over itself on the way to the camp; no tower can stand on the black null glass. Null Swarms (fast; a zap does nothing). Mirror Knights (slow; beams of light do nothing; plates and a shell). New: Photon Spire (a chain that jumps from beast to beast; plates and glass do not stop it). Locks: Greek parts (telescope, photograph, biology, centimeter).

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w8-l02-open-v2-1` (new)
  - Voice: The Null Field, Runner. One road crosses over itself on the way to our camp. No tower can stand on the black null glass, so pick your spots. Null Swarms are fast, and a zap cannot hurt them. Mirror Knights are slow, and beams of light bounce off their plates.
  - Captions: The Null Field, Runner. One road crosses over itself on the way to our camp. No tower can stand on the black null glass, so pick your spots. | Null Swarms are fast, and a zap cannot hurt them. Mirror Knights are slow, and beams of light bounce off their plates.
  - Spanish: El Campo Nulo, Corredor. Un camino se cruza consigo mismo antes de llegar a nuestro campamento. Ninguna torre puede pararse en el vidrio negro, así que elige bien tus lugares. | Los Null Swarms son rápidos y una descarga no les hace daño. Los Mirror Knights son lentos y los rayos de luz rebotan en sus placas.
- `w8-l02-open-v2-2` (new)
  - Voice: Your new Photon Spire sends a photon that jumps from beast to beast. Glass plates do not stop it. Build near the crossing, so each beast walks past twice. Words here are built from Greek parts, as in telescope, photograph, biology, and centimeter. Find the parts, then read the word.
  - Captions: Your new Photon Spire sends a photon that jumps from beast to beast. Glass plates do not stop it. Build near the crossing, so each beast walks past twice. | Words here are built from Greek parts, as in telescope, photograph, biology, and centimeter. Find the parts, then read the word.
  - Spanish: Tu nueva Torre de Fotones lanza un fotón que salta de bestia en bestia. Las placas de vidrio no lo detienen. Construye cerca del cruce, para que cada bestia pase dos veces. | Aquí las palabras se forman con partes griegas, como en telescope, photograph, biology y centimeter. Busca las partes y luego lee la palabra.

**Victory**

- `w8-l02-vic-v2-1` (new)
  - Voice: The Null Field is quiet! The rift is shut, and our camp is safe. Those are words that scientists use, and you read them. I am proud of you.
  - Captions: The Null Field is quiet! The rift is shut, and our camp is safe. | Those are words that scientists use, and you read them. I am proud of you.
  - Spanish: ¡El Campo Nulo está en calma! La grieta está cerrada y nuestro campamento está a salvo. | Esas son palabras que usan los científicos, y tú las leíste. Estoy orgullosa de ti.
- `w8-l02-vic-v2-2` (new)
  - Voice: The Hydra Pools are next, where one road runs around a long, dark pool. When a Rift Hydra falls, it splits into three. Rest up, Runner.
  - Captions: The Hydra Pools are next, where one road runs around a long, dark pool. | When a Rift Hydra falls, it splits into three. Rest up, Runner.
  - Spanish: Siguen los Estanques de la Hidra, donde un camino rodea un estanque largo y oscuro. | Cuando un Rift Hydra cae, se divide en tres. Descansa, Corredor.

**Defeat**

- `w8-l02-def-v2-1` (new)
  - Voice: The swarm ran past our towers and took the camp. Shake it off, Runner. A zap cannot hurt a Null Swarm, so slow it down and use a blast or a Photon Spire. Beams bounce off a Mirror Knight, so hit it with photons.
  - Captions: The swarm ran past our towers and took the camp. Shake it off, Runner. | A zap cannot hurt a Null Swarm, so slow it down and use a blast or a Photon Spire. Beams bounce off a Mirror Knight, so hit it with photons.
  - Spanish: El enjambre pasó corriendo junto a nuestras torres y tomó el campamento. Ánimo, Corredor. | Una descarga no le hace daño a un Null Swarm, así que frénalo y usa una explosión o una Torre de Fotones. Los rayos de luz rebotan en un Mirror Knight, así que golpéalo con fotones.

## W8-L3 Hydra Pools

**Level facts.** One rift, one road around a long pool to the camp; only a Net Boat can float on the water. Rift Hydras (big, slow; one splits into three Null Swarms). Shade Lords (hidden, visible on Easy; a shell). New: Starfall Array (very long reach, a wide patch, cannot aim at a hidden beast). Locks: Latin and Greek parts together. Whole sentences to read.

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w8-l03-open-v2-1` (new)
  - Voice: The Hydra Pools, Runner. One road runs around a long pool to our camp, and only a Net Boat can float on the water. A Rift Hydra is big and slow, and it splits into three Null Swarms when it falls. Shade Lords come hidden in the dark.
  - Captions: The Hydra Pools, Runner. One road runs around a long pool to our camp, and only a Net Boat can float on the water. | A Rift Hydra is big and slow, and it splits into three Null Swarms when it falls. Shade Lords come hidden in the dark.
  - Spanish: Los Estanques de la Hidra, Corredor. Un camino rodea un estanque largo hasta nuestro campamento y solo un Bote de Redes puede flotar en el agua. | Un Rift Hydra es grande y lento, y cuando cae se divide en tres Null Swarms. Los Shade Lords llegan escondidos en la oscuridad.
- `w8-l03-open-v2-2` (new)
  - Voice: Your new Starfall Array rains bolts on a wide patch of road, but it cannot aim at a hidden beast. A Radar Tower shows the Shade Lords. You know the word parts here, so you can read brand new words. Read whole sentences, too, and let the marks guide your voice.
  - Captions: Your new Starfall Array rains bolts on a wide patch of road, but it cannot aim at a hidden beast. A Radar Tower shows the Shade Lords. | You know the word parts here, so you can read brand new words. Read whole sentences, too, and let the marks guide your voice.
  - Spanish: Tu nueva Lluvia de Estrellas hace caer rayos sobre un tramo ancho del camino, pero no puede apuntarle a una bestia escondida. Una Torre de Radar muestra a los Shade Lords. | Conoces las partes de las palabras de aquí, así que puedes leer palabras nuevas. Lee también oraciones enteras y deja que los signos guíen tu voz.

**Victory**

- `w8-l03-vic-v2-1` (new)
  - Voice: The Hydra Pools are still! The rift is shut, and our camp is safe. You read whole sentences, and brand new words did not stop you.
  - Captions: The Hydra Pools are still! The rift is shut, and our camp is safe. | You read whole sentences, and brand new words did not stop you.
  - Spanish: ¡Los Estanques de la Hidra están quietos! La grieta está cerrada y nuestro campamento está a salvo. | Leíste oraciones enteras y las palabras nuevas no te detuvieron.
- `w8-l03-vic-v2-2` (new)
  - Voice: Blackout Hollow is next, where the road winds across the floor of a deep hollow. Gloom Moths crawl there in swarms, and they jam the towers close to the road. Rest up, Runner.
  - Captions: Blackout Hollow is next, where the road winds across the floor of a deep hollow. | Gloom Moths crawl there in swarms, and they jam the towers close to the road. Rest up, Runner.
  - Spanish: Sigue la Hondonada del Apagón, donde el camino da vueltas por el fondo de una hondonada profunda. | Allí los Gloom Moths se arrastran en enjambres y bloquean las torres que están cerca del camino. Descansa, Corredor.

**Defeat**

- `w8-l03-def-v2-1` (new)
  - Voice: The hydras split, and the swarms ran into our camp. Shake it off, Runner. A hydra is two jobs. Drop the big one, then slow the three swarms and hit them with a blast. A zap will not hurt them. A Radar Tower shows the Shade Lords.
  - Captions: The hydras split, and the swarms ran into our camp. Shake it off, Runner. | A hydra is two jobs. Drop the big one, then slow the three swarms and hit them with a blast. A zap will not hurt them. A Radar Tower shows the Shade Lords.
  - Spanish: Las hidras se dividieron y los enjambres entraron a nuestro campamento. Ánimo, Corredor. | Una hidra son dos trabajos. Tumba a la grande, luego frena a los tres enjambres y dales con una explosión. Una descarga no les hace daño. Una Torre de Radar muestra a los Shade Lords.

## W8-L4 Blackout Hollow

**Level facts.** One rift, one road across the floor of a sunken hollow to the camp; build on the floor or the rim, never on the slope. Gloom Moths (crawl; jam a tower close to the road; cannot jam a road trap or a Golem). Prism Drakes (fly, plates; beams do nothing). New: Nova Bomb (slow to load, a very wide blast). Locks: Latin and Greek parts together. Short passages, three reads each.

**Check.** Only a caption-only stand-in before. All new.

**Opening**

- `w8-l04-open-v2-1` (new)
  - Voice: Blackout Hollow, Runner. One road winds across the floor to our camp. Build on the floor or up on the rim, because the slope will not hold a tower. Gloom Moths crawl in and jam towers close to the road. Prism Drakes fly, and no beam can hurt them.
  - Captions: Blackout Hollow, Runner. One road winds across the floor to our camp. Build on the floor or up on the rim, because the slope will not hold a tower. | Gloom Moths crawl in and jam towers close to the road. Prism Drakes fly, and no beam can hurt them.
  - Spanish: La Hondonada del Apagón, Corredor. Un camino da vueltas por el fondo hasta nuestro campamento. Construye en el fondo o arriba en el borde, porque la ladera no sostiene una torre. | Los Gloom Moths se arrastran y bloquean las torres que están cerca del camino. Los Prism Drakes vuelan y ningún rayo láser les hace daño.
- `w8-l04-open-v2-2` (new)
  - Voice: Your new Nova Bomb loads slowly, and then one blast hits a very wide patch of road. Slow the swarm down first, so the blast has time to load. You will read short passages here, three times each. Take your time, and make each read a little smoother.
  - Captions: Your new Nova Bomb loads slowly, and then one blast hits a very wide patch of road. Slow the swarm down first, so the blast has time to load. | You will read short passages here, three times each. Take your time, and make each read a little smoother.
  - Spanish: Tu nueva Bomba Nova carga despacio, y luego una sola explosión golpea un tramo muy ancho del camino. Primero frena al enjambre, para que la explosión tenga tiempo de cargar. | Aquí leerás textos cortos, tres veces cada uno. Tómate tu tiempo y haz que cada lectura salga un poco más fluida.

**Victory**

- `w8-l04-vic-v2-1` (new)
  - Voice: Blackout Hollow is held! The moths are gone, and every light is on again. You kept on reading in the dark. I am proud of you.
  - Captions: Blackout Hollow is held! The moths are gone, and every light is on again. | You kept on reading in the dark. I am proud of you.
  - Spanish: ¡La Hondonada del Apagón resiste! Los Moths se fueron y todas las luces están encendidas otra vez. | Seguiste leyendo en la oscuridad. Estoy orgullosa de ti.
- `w8-l04-vic-v2-2` (new)
  - Voice: This is it, Runner. The Heart of the Rift is next, the place where it all began. Something huge is waiting at the bottom of the pit. Rest up, and bring everything you have.
  - Captions: This is it, Runner. The Heart of the Rift is next, the place where it all began. | Something huge is waiting at the bottom of the pit. Rest up, and bring everything you have.
  - Spanish: Llegó la hora, Corredor. Sigue el Corazón de la Grieta, el lugar donde todo empezó. | Algo enorme espera en el fondo del pozo. Descansa y trae todo lo que tienes.

**Defeat**

- `w8-l04-def-v2-1` (new)
  - Voice: The moths jammed our towers, and the camp went dark. Shake it off, Runner. Build up on the rim or well back from the road, where a moth cannot reach. No beam can hurt a drake, so use other towers that can hit the air.
  - Captions: The moths jammed our towers, and the camp went dark. Shake it off, Runner. | Build up on the rim or well back from the road, where a moth cannot reach. No beam can hurt a drake, so use other towers that can hit the air.
  - Spanish: Los Moths bloquearon nuestras torres y el campamento se quedó a oscuras. Ánimo, Corredor. | Construye arriba en el borde o bien lejos del camino, donde un Moth no alcance. Ningún rayo láser le hace daño a un Drake, así que usa otras torres que alcancen el aire.

## W8-L5 Heart of the Rift (boss)

**Level facts.** Two rifts, west and east, that take turns in Waves 1 to 5; the scout report says which is next. One last road winds around a deep pit to the camp. Rift Champions (thick coat and a shell; a zap, a beam or a photon blast passes the shell). The Heart of the Rift (Final Wave only; comes up out of the pit; coat and shell; cannot be held; at two points it calls a champion from each rift). New: Photon Fortress (reaches the whole road, loads slowly, no coat or shell stops it). Locks: long words from three worlds. Rift Seal. A story in eight parts.

**Check.** Only a caption-only stand-in before. Opening and defeat new. No victory scene: a boss win plays the World 8 video with captions (S-556, S-557).

**Opening**

- `w8-l05-open-v2-1` (new)
  - Voice: This is the Heart of the Rift, Runner. Two rifts feed one last road, and it winds around a deep pit. Read each scout report. It tells you which rift is next. Rift Champions wear a thick coat and a shell. The Heart itself comes last, up out of the pit.
  - Captions: This is the Heart of the Rift, Runner. Two rifts feed one last road, and it winds around a deep pit. Read each scout report. It tells you which rift is next. | Rift Champions wear a thick coat and a shell. The Heart itself comes last, up out of the pit.
  - Spanish: Este es el Corazón de la Grieta, Corredor. Dos grietas llevan a un último camino que rodea un pozo profundo. Lee cada informe del explorador. Te dice qué grieta sigue. | Los Rift Champions llevan una capa gruesa y un escudo. El Corazón llega al final y sale del pozo.
- `w8-l05-open-v2-2` (new)
  - Voice: Your new Photon Fortress can reach the whole road from one spot. It loads slowly, but no coat or shell can stop its blast. When you hurt the Heart, it calls champions from both rifts. You are ready. Fill the locks, read the last Rift Seal, and bring the Final Wave.
  - Captions: Your new Photon Fortress can reach the whole road from one spot. It loads slowly, but no coat or shell can stop its blast. When you hurt the Heart, it calls champions from both rifts. | You are ready. Fill the locks, read the last Rift Seal, and bring the Final Wave.
  - Spanish: Tu nueva Fortaleza de Fotones alcanza todo el camino desde un solo lugar. Carga despacio, pero ninguna capa ni escudo detiene su explosión. Cuando hieres al Corazón, llama campeones de las dos grietas. | Estás listo. Llena los candados, lee el último Sello de la Grieta y trae la Oleada Final.

**Victory.** None. A boss win plays its video.

**Defeat**

- `w8-l05-def-v2-1` (new)
  - Voice: The Heart climbed out of the pit, and our camp fell. Shake it off, Runner. You have come too far to stop now. Nothing can hold it in place, but a photon blast goes past its shell. Use a Chrono Tower to slow the champions.
  - Captions: The Heart climbed out of the pit, and our camp fell. Shake it off, Runner. You have come too far to stop now. | Nothing can hold it in place, but a photon blast goes past its shell. Use a Chrono Tower to slow the champions.
  - Spanish: El Corazón salió del pozo y nuestro campamento cayó. Ánimo, Corredor. Has llegado demasiado lejos para rendirte ahora. | Nada puede sujetarlo, pero una explosión de fotones atraviesa su escudo. Usa una Torre del Tiempo para frenar a los campeones.

## Old boss victory text (for the animated scenes later)

- **w1-l5:** You did it, Runner! The Thornking shattered, the crown rift collapsed, and sunlight is breaking back over the entire Thornwood. Every short vowel is yours now. Rest up and celebrate this win. Beyond the northern mountains, World Two is already calling for a Rift Runner.
- **w2-l5:** The Iron Warden is broken, and the Furnace Core grows cool. A pillar of pure Anchor light seals the last volcanic rift above the Sunken Foundry. Every digraph and consonant blend in the foundry is yours now, Runner. Step into the silver dawn beyond these iron arches. New skies and stronger magic await ahead.
