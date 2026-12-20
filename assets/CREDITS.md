# Credits

Every outside asset used in the game. Only CC0, OFL or similarly open licenses.

| Asset | Where it is | Author | License |
|---|---|---|---|
| Lexend font | `assets/fonts/lexend-*.woff2` | The Lexend Project Authors | SIL Open Font License 1.1 (`assets/fonts/LEXEND-OFL.txt`) |
| OpenDyslexic font | `assets/fonts/opendyslexic-*.woff2` | Abbie Gonzalez | SIL Open Font License 1.1 (`assets/fonts/OPENDYSLEXIC-OFL.txt`) |
| Cinzel and JetBrains Mono fonts | Studio build, from the `@fontsource/cinzel` and `@fontsource/jetbrains-mono` packages (S-338) | The Cinzel Project Authors; JetBrains | SIL Open Font License 1.1 |
| Voice audio | `assets/audio/` | Made with Azure AI Speech neural voices | Generated for this project (see DESIGN.md open question 4) |
| Cut scene videos (3 per level) | `assets/video/` | Generated with Google Gemini, by Mr. Scott | Generated for this project; subject to Google's Gemini terms of use (DESIGN.md section 4.4) |
| Painted maps, character pictures and level card stills | `assets/art/` | Generated with Google Gemini, by Mr. Scott, for this project (copied from his Studio build; backgrounds removed and files resized by Claude) | Generated for this project; subject to Google's Gemini terms of use |

Made in this project (no outside source): every 3D model (defenders, creatures, trees, rift, camp), the terrain, glow effects, icons and sound effects, all built in code. Phaser was used in M1 and M2 and removed in M3.
- three.js r128 (`game/lib/three.min.js`), MIT License, copyright three.js authors. License in `game/lib/THREE-LICENSE.txt`. Code library, not art.
