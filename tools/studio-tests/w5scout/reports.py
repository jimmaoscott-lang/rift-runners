# S-297 source: World 5 scout reports with their own questions (Claude, Dec 19). kind, answer, others, question text set by kind.
Q = {
 'first': ('What will come first?', '¿Qué va a venir primero?'),
 'last': ('What will come last?', '¿Qué va a venir al final?'),
 'not': ('What will not come in this wave?', '¿Qué no va a venir en esta ola?'),
}
V = {  # action questions
 'stomp in': '¿Qué va a entrar pisando fuerte?',
 'rush in': '¿Qué va a entrar corriendo?',
 'march out': '¿Qué va a salir marchando?',
 'soar in': '¿Qué va a entrar volando?',
 'charge out': '¿Qué va a salir a la carga?',
 'slip out': '¿Qué va a salir sin hacer ruido?',
 'rise': '¿Qué se va a alzar?',
}
R = {
'w5-l2': [
 ('w5s02', 2, 'stomp in', 'brute', ['slug', 'drake'], 'The slug and the quick beast will start this wave. The imp and the drake come next. Then the brute will stomp in, and the mite herd is at the back.'),
 ('w5s03', 3, 'not', 'slug', ['drake', 'imp'], 'The mite herd will rush out to start this wave. The drake, the quick beast and the brute come next. The float beast and the imp are at the back.'),
 ('w5s04', 4, 'last', 'imp', ['drake', 'mite'], 'The drake will lead this wave. Then come the slug, the mite herd, the float beast, the quick beast and the brute. The imp flock is at the back.'),
 ('w5s05', 5, 'rush in', 'mite', ['slug', 'drake'], 'The slug will start this wave, with the brute and the drake close by. The mite herd will rush in next. The float beast, the imp and the quick beast are at the back.'),
 ('w5s06', 6, 'first', 'imp', ['drake', 'slug'], 'The slug will be at the back of this wave. The imp flock will lead it, and the drake, the mite herd, the float beast, the quick beast and the brute come next.'),
 ('w5s07', 7, 'last', 'imp', ['mite', 'brute'], 'The drake will burst out to start this wave! The mite herd, the brute, the slug, the float beast and the quick beast come next. At the back will be the imp flock.'),
],
'w5-l3': [
 ('w5t02', 2, 'first', 'imp', ['drake', 'knight'], 'A new beast, the shade, will be at the back of this wave. The imp flock will lead it. The drake, the mite herd and the knight come next.'),
 ('w5t03', 3, 'last', 'mite', ['knight', 'imp'], 'The shade will slip out to start this wave. The knight, the slug, the imp and the drake come next. The mite herd is at the back.'),
 ('w5t04', 4, 'march out', 'knight', ['slug', 'shade'], 'To start this wave, the knight will march out. Then come the slug, the shade, the mite herd, the drake and the imp.'),
 ('w5t05', 5, 'not', 'brute', ['knight', 'drake'], 'The mite herd will rush out to start this wave. The knight and the shade come next. The drake, the slug and the imp are at the back.'),
 ('w5t06', 6, 'first', 'drake', ['shade', 'mite'], 'The mite herd will be at the back of this wave. The drake will lead it, and the shade, the knight, the imp and the slug come next.'),
 ('w5t07', 7, 'soar in', 'drake', ['knight', 'shade'], 'The knight will march out to start this wave. The shade will slip in next. Then the drake will soar in, and the mite herd, the slug and the imp are at the back.'),
],
'w5-l4': [
 ('w5u02', 2, 'last', 'hound', ['knight', 'shade'], 'The mite herd will rush out to start this wave. The knight, the shade and the rock beast come next. A new beast, the hound pack, will run in at the end.'),
 ('w5u03', 3, 'charge out', 'beast', ['hound', 'drake'], 'To start this wave, the rock beast will charge out. The hound pack, the drake, the mite herd and the knight come next, and the shade is at the back.'),
 ('w5u04', 4, 'not', 'slug', ['hound', 'knight'], 'The hound pack will run out to start this wave. The rock beast and the shade come next. The drake, the mite herd and the knight are at the back.'),
 ('w5u05', 5, 'first', 'shade', ['beast', 'knight'], 'The drake will be at the back of this wave. The shade will lead it, and the rock beast, the hound pack, the knight and the mite herd come next.'),
 ('w5u06', 6, 'last', 'mite', ['hound', 'shade'], 'The knight will march out to start this wave. The hound pack, the rock beast, the drake and the shade come next. The mite herd will be at the back.'),
 ('w5u07', 7, 'not', 'imp', ['hound', 'drake'], 'The rock beast will charge out to start this wave, with the hound pack close by. Then come the shade, the knight and the drake. The mite herd is at the back.'),
],
'w5-l5': [
 ('w5v02', 2, 'slip out', 'shade', ['slug', 'hound'], 'The slug will start this wave. Then the shade will slip out, and the hound pack and the blaze come next. The imp flock is at the back.'),
 ('w5v03', 3, 'not', 'mite', ['blaze', 'knight'], 'The rock beast will charge out to start this wave. The blaze, the drake and the hound pack come next. The knight is at the back.'),
 ('w5v04', 4, 'last', 'mite', ['shade', 'blaze'], 'The shade will slip out to start this wave. The blaze and the slug come next, and the mite herd will rush in at the end.'),
 ('w5v05', 5, 'first', 'knight', ['blaze', 'imp'], 'The imp flock will be at the back of this wave. The knight will lead it, and the blaze, the rock beast and the hound pack come next.'),
 ('w5v06', 6, 'not', 'hound', ['blaze', 'slug'], 'The drake will soar out to start this wave. The blaze, the shade and the slug come next. The mite herd is at the back.'),
 ('w5v07', 7, 'last', 'drake', ['knight', 'hound'], 'The blaze will start this wave. The knight, the rock beast and the hound pack come next. The drake will be at the back.'),
 ('w5v07b', 7, 'rise', 'lord', ['blaze', 'drake'], 'To start this wave, the forge lord will rise! The blaze, the knight, the rock beast, the hound pack and the drake come next.'),
],
}
def question(kind):
    if kind in Q: return Q[kind]
    return ('What will %s?' % kind, V[kind])
