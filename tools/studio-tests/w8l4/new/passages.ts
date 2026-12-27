// S-501 (Claude, Dec 27): passage cards, from World 8 Level 4 (docs/W8-L4-ORDERS.md in the director's repo). A passage is three
// sentences, 18 to 26 words, and it is read three times in a battle. word: the word of the level that names the passage's Rift Lock.
// questions: one for each read, for the tap path. sentence counts from 1; the card shows that sentence with the answer taken out.
// The whole passage has one recorded clip in the ui pack: passage.<id>.v1. Do not add, drop or change a line without Claude.

export interface PassageQuestion {
  sentence: 1 | 2 | 3;
  answer: string;
  others: [string, string];
}

export interface PassageEntry {
  id: string;
  word: string;
  sentences: [string, string, string];
  questions: [PassageQuestion, PassageQuestion, PassageQuestion];
}

export interface PassageLine {
  id: string;
  line: string;
  es: string;
}

/** What each read is for. */
export const PASSAGE_READ_LINES: [PassageLine, PassageLine, PassageLine] = [
  { id: 'rule.passage_read1.v1', line: 'First read. Get each word.', es: 'Primera lectura. Lee bien cada palabra.' },
  { id: 'rule.passage_read2.v1', line: 'Second read. Keep the words and follow the marks.', es: 'Segunda lectura. Lee bien las palabras y sigue los signos.' },
  { id: 'rule.passage_read3.v1', line: 'Third read. Make it sound like speaking.', es: 'Tercera lectura. Haz que suene como cuando hablas.' },
];

/** The rule card "Read it again". Never a lock. */
export const READ_AGAIN: PassageLine & { title: string } = {
  id: 'rule.read_again.v1',
  title: 'Read it again',
  line: 'Good readers go back. The first read is for the words. The next read is for the sense and the sound.',
  es: 'Leer otra vez no es empezar de cero. Cada lectura sale mejor.',
};

export const PASSAGE_BANKS: Record<string, PassageEntry[]> = {
};
