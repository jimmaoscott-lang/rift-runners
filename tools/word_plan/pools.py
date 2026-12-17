"""Candidate pools for the word plan (Claude, Dec 6, 2026).

Token format: word, then optional marks.
  *       Spanish cognate (same meaning, close spelling: class / clase)
  !       heart word (irregular; allowed only from its world's heart list)
  =a-b    syllable split (worked out by the builder when left out)
  =a-b=m  syllable split and word parts (un+lock, hope+ing)
Runes use the same format. Order inside a pool does not matter.
"""

REAL = {}
RUNES = {}

REAL["w3-l4"] = """
long thing song king ring wing hang sing lung sting cling fang
think thank bank* link tank* sink rank blank* blink ink chunk sank
match catch pitch patch ditch hatch fetch notch latch clutch stitch batch
still well off tell less class* miss hill shell grass spell cliff moss chill
mist help gift left desk next
hope note* cape* kite cube* ride
"""

REAL["w3-l5"] = """
since place face nice chance* price space* race ice dance* twice prince* slice fence
age page* stage huge judge bridge edge cage ridge badge ledge wedge plunge
strong spring strike split string strap stretch stroke scratch throne splash shrink stripe scrape
most find old told kind post mind child hold gold cold wild bolt troll
brave drive globe* smile flame
"""

REAL["w3-boss"] = """
time make made take home use* same state* game name life side line five hope late gave fine
date drive size trade vote* code* safe base* note* wide rule broke ride lake scale rose* prime*
rise grade* stone zone* smoke smile wave spoke prize frame plate* chose brave slide globe* tune
tribe* throne flame crane skate stove blaze shape cube* cute
"""

REAL["w4-l1"] = """
see need feel keep free three tree green deep sleep speed street steel wheel sweep
each team please east eat sea speak clean reach dream heat seat steam teach least
wait main paid pain train* claim brain chain rain paint trail plain sail grain faith
way may day say play pay stay gray bay clay spray tray stray sway ray
"""

REAL["w4-l2"] = """
right high might night light fight flight bright tight sight slight sigh fright
road goal* coach coast* boat load coal coat throat oak soap goat toast float roast
show low grow slow throw snow bowl own how now down town brown crown crowd
out house found south ground sound round mouth proud count loud cloud mouse shout scout sprout
"""

REAL["w4-l3"] = """
point oil choice voice join joint noise soil coin boil spoil foil coil moist hoist
boy joy toy soy ploy coy
law saw draw raw dawn straw jaw lawn hawk crawl claw paw flaw yawn drawn shawl thaw
cause* launch fault* fraud* sauce pause* clause vault haul haunt taunt
know knot knock knee wrap wreck write wrong knight wrist kneel
"""

REAL["w4-l4"] = """
good look took book food room soon cool foot wood moon proof pool cook stood tool roof tooth spoon scoop
boot hood wool shook bloom booth smooth groove
new few news knew crew grew drew threw flew blew chew stew dew
true due blue clue glue cue hue
head bread spread thread breath health wealth sweat meant threat deaf dread
"""

REAL["w4-boss"] = """
sea beast stream dream heat seal leak head breath dread threat spread wealth
glow flow grown throw owl growl howl frown crowd brown blown slow
gloom doom boom loom cool pool moon tooth hook crook shook brook stood wool hood
deep reef sweep wait chain sail spray sway bright fight float boat coast* foam cloud
sound shout south voice point dawn hawk claw haul vault crew threw true blue
"""

REAL["w5-l1"] = """
part start hard far car large art* march star park mark card dark charge bar smart farm arm yard
sharp chart harm charm shark spark barn arch scar scarf carve
for or north* short form* force* sort born port* sport* storm fort* forth corn horn torn fork cord porch
horse forge torch cork thorn scorn snort orb norm* stork lord
"""

REAL["w5-l2"] = """
her per term* serve* nerve* verse* clerk stern herb herd verb* fern perch germ* perk merge swerve
first girl third sir firm* birth bird shirt dirt skirt stir thirst birch swirl smirk chirp twirl whirl squirm
turn church hurt burn nurse burst curve* urge* burnt fur purse surf curb turf blur curl spur churn lurk hurl surge curt
"""

REAL["w5-l3"] = """
more store score core shore wore ore tore lore chore swore spore snore bore sore
board roar soar boar hoard coarse oar
want work world war watch word worth wash worst worse squad warm ward warn swap swamp swan wand
swarm wasp worm squash warp squat wall wart swab
harsh marsh starch scorch stark dorm gorge tarp
"""

REAL["w5-l4"] = """
air* hair fair pair* chair stair flair lair
care share rare* square dare spare bare scare stare flare glare snare hare mare fare
year near clear fear dear ear rear gear spear smear beard shear
peer deer cheer steer sheer veer sneer
farm storm bird burn more board star shirt church shore warm north turn first dark roar score
"""

REAL["w5-boss"] = """
forge spark charge march harsh sharp scar barn chart yard art* arch
storm horn torch scorn sport* north* thorn fork score shore roar board
burn burst curve* churn surge hurl first birth third swirl stern serve* verse*
air* chair stair flair share scare square glare near clear spear smear steer cheer
war warm swarm worst world worth word wand swamp watch
"""

# W6-L1: replaced Dec 17 by tools/power-plan/step9w6l1/mkpool.py (made-up word share 0.15, new pool). Do not rebuild
# docs/word-plan.json from this draft without rerunning that script after build.py.
REAL["w6-l1"] = """
out+side in+side sun+set air+port net+work bed+room rail+way rail+road mid+night mean+while feed+back lap+top
high+way back+ground down+town class+room light+house foot+print coast+line land+slide sun+rise text+book
play+ground space+ship ship+wreck sun+light rain+bow
public problem market common perfect happen attack forget success respect effect expect normal western contact
insect subject sister impact captain winter traffic bottom target silver artist window garden border chapter
signal button pattern plastic shelter mountain
"""

REAL["w6-l2"] = """
music* human* open final* local* basic* robot* tiger* pilot* hero* zero* item focus crisis* climate* student* secret* protect* program* broken
never second* level seven river visit* model* modern* travel solid* finish limit* planet* novel* panel* cabin* comet* metal*
try fly dry sky cry shy spy why
happy party army crazy lucky plenty twenty tiny navy duty heavy dirty city study
"""

REAL["w6-l3"] = """
little middle table simple* single battle handle apple bottle circle* cable* stable* temple* uncle angle* settle noble* gentle
cattle eagle jungle humble marble puzzle bundle needle candle title*
children hundred monster central* complete* complex* district* extra* contract* address congress* explain conflict* extreme*
empty instant* constant* contrast* entrance hungry angry explore* sandwich pumpkin lobster inspect fortress instinct* spectrum pilgrim complain concrete*
"""

REAL["w6-l4"] = """
family* different* however general* together president* important* several understand example energy* personal* industry*
average medical* september* evidence* federal* october* property* november* december* difficult* hospital* capital* committee
conference* consider* positive* significant* enemy animal* benefit develop strategy* afternoon fantastic* festival* document* element* establish*
idea* radio* video* media* lion diet* giant* quiet create* poem* cruel*=cru-el fuel=fu-el trial=tri-al client* patriot* museum* stadium* studio* piano* violin*
"""

REAL["w6-boss"] = """
public problem market common perfect subject chapter signal pattern plastic shelter border captain winter silver
robot* tiger* pilot* hero* zero* item focus crisis* student* secret* broken frozen music* human* final*
battle handle temple* noble* eagle jungle puzzle candle title* cable* bottle circle* gentle marble angle*
family* different* president* important* understand energy* evidence* federal* capital* committee enemy animal* develop strategy* over+lord
"""

REAL["w7-l1"] = """
days=day+s things=thing+s games=game+s hands=hand+s rights=right+s points=point+s plans=plan+s rules=rule+s songs=song+s steps=step+s
facts=fact+s boxes=box+es classes=class+es wishes=wish+es churches=church+es matches=match+es branches=branch+es taxes=tax+es
started=start+ed wanted=want+ed asked=ask+ed played=play+ed turned=turn+ed helped=help+ed jumped=jump+ed landed=land+ed voted=vote+ed
named=name+ed stopped=stop+ed planned=plan+ed dropped=drop+ed hoped=hope+ed saved=save+ed traded=trade+ed marched=march+ed fixed=fix+ed
printed=print+ed melted=melt+ed raised=raise+ed
making=make+ing taking=take+ing using=use+ing writing=write+ing getting=get+ing sitting=sit+ing running=run+ing stopping=stop+ing
hoping=hope+ing playing=play+ing sleeping=sleep+ing thinking=think+ing standing=stand+ing spending=spend+ing saving=save+ing
driving=drive+ing trading=trade+ing voting=vote+ing planning=plan+ing landing=land+ing marching=march+ing
"""

REAL["w7-l2"] = """
faster=fast+er fastest=fast+est harder=hard+er stronger=strong+er strongest=strong+est bigger=big+er biggest=big+est deeper=deep+er
longest=long+est safer=safe+er darker=dark+er farmer=farm+er teacher=teach+er leader=lead+er speaker=speak+er happier=happy+er
quickly=quick+ly clearly=clear+ly nearly=near+ly mainly=main+ly slightly=slight+ly suddenly=sudden+ly badly=bad+ly deeply=deep+ly
sadly=sad+ly freely=free+ly openly=open+ly happily=happy+ly easily=easy+ly firmly=firm+ly
careful=care+ful helpful=help+ful painful=pain+ful faithful=faith+ful powerful=power+ful thankful=thank+ful hopeful=hope+ful
useful=use+ful harmful=harm+ful endless=end+less helpless=help+less careless=care+less fearless=fear+less homeless=home+less restless=rest+less
darkness=dark+ness kindness=kind+ness sickness=sick+ness weakness=weak+ness sadness=sad+ness happiness=happy+ness goodness=good+ness
treatment*=treat+ment payment=pay+ment agreement=agree+ment shipment=ship+ment punishment=punish+ment settlement=settle+ment
amendment*=amend+ment statement=state+ment
"""

REAL["w7-l3"] = """
unlock=un+lock unknown=un+known unfair=un+fair unhappy=un+happy unsafe=un+safe uncommon=un+common unclear=un+clear unlike=un+like
unpaid=un+paid unseen=un+seen unreal=un+real unlucky=un+lucky untold=un+told unfold=un+fold unable=un+able unpack=un+pack unload=un+load unwrap=un+wrap
return=re+turn replace=re+place repeat*=re+peat restart=re+start refill=re+fill reset=re+set reuse*=re+use remake=re+make
rewrite=re+write repay=re+pay regain=re+gain renew=re+new retreat=re+treat recharge=re+charge replay=re+play recount=re+count
prefix*=pre+fix preset=pre+set prepaid=pre+paid preteen=pre+teen prewar=pre+war preseason=pre+season prevent*=pre+vent
present*=pre+sent preserve*=pre+serve pretend*=pre+tend prepare*=pre+pare
dislike=dis+like disagree=dis+agree disarm=dis+arm discount=dis+count disorder*=dis+order distrust=dis+trust displace=dis+place
disgrace*=dis+grace disloyal*=dis+loyal disrespect=dis+respect mistake=mis+take mislead=mis+lead
misuse=mis+use mismatch=mis+match misfit=mis+fit
"""

REAL["w7-l4"] = """
action* nation* station* section* motion* mention* fiction* option* election* protection* direction* attention* vacation* 
tension* version* invasion* explosion*
picture* future* nature* culture* capture* feature mixture creature* adventure* structure* texture* fracture*
readable=read+able washable=wash+able enjoyable=enjoy+able agreeable=agree+able fixable=fix+able 
remarkable=remark+able reasonable=reason+able affordable=afford+able teachable=teach+able visible* possible*
transport*=trans+port export*=ex+port import*=im+port report=re+port construct*=con+struct instruct*=in+struct inject*=in+ject
reject*=re+ject subject=sub+ject interrupt*=inter+rupt disrupt=dis+rupt inspect*=in+spect respect*=re+spect predict*=pre+dict
extract*=ex+tract contract*=con+tract subtract*=sub+tract transform*=trans+form graph photograph*=photo+graph
"""

REAL["w7-boss"] = """
started=start+ed marched=march+ed voted=vote+ed traded=trade+ed landed=land+ed printed=print+ed planned=plan+ed
nation* station* election* invasion* direction* protection* action* motion* version*
return=re+turn replace=re+place retreat=re+treat reform*=re+form restart=re+start regain=re+gain renew=re+new repay=re+pay
transport*=trans+port export*=ex+port import*=im+port report=re+port construct*=con+struct inspect*=in+spect respect*=re+spect
predict*=pre+dict extract*=ex+tract contract*=con+tract transform*=trans+form interrupt*=inter+rupt
culture* future* picture* nature* adventure* treatment*=treat+ment settlement=settle+ment amendment*=amend+ment agreement=agree+ment
statement=state+ment powerful=power+ful careful=care+ful unfair=un+fair unknown=un+known disagree=dis+agree mistake=mis+take
taxes=tax+es rights=right+s uncommon=un+common
"""

REAL["w8-l1"] = """
across before after under behind below beside inside outside until without within along upon travel* escape explore*
mountain* river forest* desert* kingdom border settlement colony* highland homeland north* south east west western eastern
northern distance* trail bridge tunnel* canal* railroad highway crossing=cross+ing landmark coastline wagon cabin* camp* fort*
march* retreat attack* defend* capture* defeat cannon* explored*=explore+ed crossed=cross+ed marched=march+ed camped=camp+ed
hillside riverbank sunset farmland plains=plain+s mapped=map+ed
"""

REAL["w8-l2"] = """
vote* voter=vote+er election* amendment* constitution* republic* democracy* senate* candidate* protest* equal* equality* segregation*
strike industry* invention* telegraph* immigrant* reform* progress* suffrage* document* independence* revolution* colonist* patriot*
loyalist debate* comma* exclaim* sentence elected=elect+ed protected=protect+ed represent* representative* supreme* executive* branch
veto* federal* profit* market trade import* export* rights=right+s taxes=tax+es citizen justice* liberty* freedom nation* president*
congress* treaty capital* state* county elect* candidates=candidate+s ruling=rule+ing
public* problem* program* worker=work+er
"""

REAL["w8-l3"] = """
shouted=shout+ed argued insisted=insist+ed demanded=demand+ed admitted=admit+ed conflict* theme* setting plot mood tone* poem* poet*
novel* chapter quote speaker hero* protagonist* metaphor* stanza thesis* evidence* argument* claim reason contrast* climax*
pleaded=plead+ed grumbled=grumble+ed boasted=boast+ed asked=ask+ed yelled=yell+ed explained=explain+ed complained=complain+ed
groaned=groan+ed gasped=gasp+ed snapped=snap+ed warned=warn+ed joked=joke+ed sighed=sigh+ed voice speech story* scream screamed=scream+ed
cheered=cheer+ed began begin* ended=end+ed told sharply=sharp+ly softly=soft+ly loudly=loud+ly quietly=quiet+ly
whispered=whisper+ed remarked=remark+ed added=add+ed ordered=order+ed shrugged=shrug+ed nodded=nod+ed
smiled=smile+ed frowned=frown+ed hissed=hiss+ed growled=growl+ed roared=roar+ed
"""

REAL["w8-l4"] = """
cause* effect* result* reason compare* contrast* describe* explain predict* detail* idea* infer* inference* conclude* conclusion*
sequence* problem* solution* event* timeline evidence* support chart graph* map* data* observe* energy* planet* climate* volcano*
erosion* fossil* mineral* habitat* environment pollution* recycle magnet* gravity* orbit* method* however finally=final+ly
second* third first next instead unless example* fraction* product* total* angle* triangle* circle* square
volume* surface* diagram* label pattern* model* sample* record* report topic* chapter
"""

REAL["w8-boss"] = """
champion* destiny* rescue defender shadow darkness silence* thunder portal* fortress battle remember together sacrifice* strength
wisdom freedom beginning ending final* ultimate* powerful endless hopeful fearless unstoppable unbroken reunite restore protect*
defeat destroy* explode* eruption* collapse* escape heroic* mighty blazing glowing crumbling rift core seal sealed=seal+ed
commander* warden runner rising awaken unite* united* sunrise thundering=thunder+ing shattered=shatter+ed defended=defend+ed
protected=protect+ed return* reclaim restart midnight starlight sunlight homeland stronghold
"""
