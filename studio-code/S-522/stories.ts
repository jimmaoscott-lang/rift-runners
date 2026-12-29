// S-522 (Claude, Dec 29): story cards, from World 8 Level 5 (docs/W8-L5-ORDERS.md in the director's repo). A story is told in parts that
// come in order. A part is read once and then has one question about what it means. word: the word of the level that names the part's Rift
// Lock. question: "..." is where the answer goes; the answer is not in the part. clue: the sentence that gives the best clue, from 1.
// Each part has one recorded clip in the ui pack: story.<id>.v1. Do not add, drop or change a line without Claude.

export interface StoryPart {
  id: string;
  title: string;
  word: string;
  sentences: string[];
  question: string;
  answer: string;
  others: [string, string];
  clue: number;
}

export interface Story {
  id: string;
  title: string;
  parts: StoryPart[];
}

export interface StoryLine {
  id: string;
  title: string;
  line: string;
  es: string;
}

/** The rule card under each part. Never a lock. */
export const STORY_SO_FAR: StoryLine = {
  id: 'rule.road_so_far.v1',
  title: 'The road so far',
  line: 'A story has parts. Think back to the last part before you begin the next one.',
  es: 'Una historia tiene partes. Recuerda la parte anterior antes de empezar la siguiente.',
};

/** The line under a question. */
export const LOOK_BACK: StoryLine = {
  id: 'rule.look_back.v1',
  title: 'Look back',
  line: 'You can look back at the story to find the answer.',
  es: 'Puedes volver a la historia para buscar la respuesta.',
};

/** The story of each level that has one. */
export const STORIES: Record<string, Story> = {};
