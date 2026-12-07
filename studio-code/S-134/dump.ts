import { DEFENDERS, CREATURES, LEVELS } from '../src/data/level1';
import fs from 'node:fs';
fs.writeFileSync(process.argv[2], JSON.stringify({ DEFENDERS, CREATURES, LEVELS }));
