LID='<img src="img/lid.webp" width="56" height="48" alt="">'
def row(h,t,d): return f'<li><a href="#{h}">{LID}<b>{t}</b><span>{d}</span></a></li>'
CONTENTS=f'''<section class="view" id="contents">
<h1><img src="img/logo.webp" width="2080" height="480" alt="Blank Verse"></h1>
<p class="tag">Change log, patch notes and player guides for the chapter 1 test build</p>
<div class="sheet">
<ul class="index">
{row('patch-notes','Patch notes','What 0.2.0-ch1 changes, what it leaves alone, and the faults we know about.')}
{row('change-log','Change log','Every version so far, newest first, with work that is finished but not released.')}
{row('getting-started','Getting started','Installing the game, the buttons, saving, camping and the shops.')}
{row('battle-guide','Battle guide','Holding a foe, letting go, your Flourishes, and both bosses of chapter 1.')}
{row('chapter-1','Chapter 1 walkthrough','Every stop from the beach to the Milkmaid’s Rest, with chests, duties and Asides.')}
</ul>
<h2 id="the-game">The game</h2>
<p>Blank Verse is a role-playing game about Caz Hallowmast, seventeen, who takes old war machines to pieces on a beach, and about the axe Caz works with, which has been listening for ten years and finally answers back. Talking weapons like this one are called Gravers. You walk through towns and the insides of machines, and you fight side-on and in real time along the Battle Line.</p>
<h2 id="this-build">This build</h2>
<p>Version 0.2.0-ch1 is a test build. Please read these three points before you judge it.</p>
<ul>
<li>It holds chapter 1 only, from the opening to the Milkmaid’s Rest. The road goes on after that, but the next town isn’t built yet.</li>
<li>The figures, portraits, rooms and battle stages are placeholders for finished art.</li>
<li>An automatic player has finished the chapter from start to end. No person has yet, and the Windows version has not been started on a Windows computer.</li>
</ul>
</div></section>'''

PATCH=f'''<p class="lead">This version changes how Blank Verse looks. It does not change how it plays: the story, the rules of a fight, the foes and the prices are the same as in 0.1.0-ch1.</p>
<p class="soft">Test build, 31 December 2026, for Linux and Windows. It replaces 0.1.0-ch1.</p>
<h2 id="wide-picture">A wider, sharper picture</h2>
<ul>
<li>The game now opens in a 1280 by 720 window instead of 960 by 720. [[F11]] switches to full screen.</li>
<li>Rooms and fights are drawn with square pixels at 640 by 360. Words, paper and portraits are drawn smoothly on top and stay sharp on larger screens.</li>
<li>Six drawn battle stages replace the plain bands of colour that stood behind every fight.</li>
</ul>
<div class="pair pairs">{pic('old-held','A fight in version 0.1.0: Caz and Severine hit a held Lamp Walker in front of flat bands of colour','<b>0.1.0-ch1.</b> The same foes, before.',w=960)}{pic('held','The same fight in version 0.2.0, wider, inside the machine, with a paper strip for health and Verve','<b>0.2.0-ch1.</b> A drawn stage and the new battle display.')}</div>
<h2 id="conversations">Conversations</h2>
<ul>
<li>There is a new dialogue window on songbook paper, with the speaker’s name on a ribbon and a large portrait.</li>
<li>Gravers speak on amber paper, so you can always tell a weapon from its owner.</li>
<li>The question stays on the screen while you choose an answer. Before, it closed and you had to remember it.</li>
</ul>
<div class="pair pairs">{pic('old-haggle','A choice in version 0.1.0: three answers in a small box, with no sign of the question','<b>0.1.0-ch1.</b> Three answers, and no question.',w=960)}{pic('haggle','The same choice in version 0.2.0: Hob the Younger’s portrait and question stay below the three answers','<b>0.2.0-ch1.</b> The question waits with you.')}</div>
<h2 id="battle-display">The battle display</h2>
<ul>
<li>The strip of music paper along the bottom is redrawn, with larger portraits and names, clear health bars, and your full health beside what you have left.</li>
<li>When somebody is hurt, the lost health drains away behind the bar, so you can see what the blow cost.</li>
<li>Damage numbers are larger and look struck, and the foe’s name and health have a plate of their own at the top.</li>
<li>While a foe is held, the button for letting go and the number of Kept hits now show on the strip too.</li>
</ul>
<h2 id="menus-map-title">Menus, map and title</h2>
<p>The menus, shops, map, title screen and logo are redrawn in the same songbook style as the dialogue.</p>
{pic('options','The Options page: music, sounds, words, difficulty, battle control, Pottle’s lid and screen on a sheet of songbook paper','The Options page in the new style.')}
<h2 id="old-saves">Saves from 0.1.0-ch1</h2>
<p>We made a save in 0.1.0-ch1 and opened it in 0.2.0-ch1 on Linux. It loaded in the right place with the right party. That is one test, so keep a copy of a save you care about. <a href="#where-saves-are">Where saves are kept</a></p>
<h2 id="known-faults">Known faults</h2>
<ul>
<li><b>Captain Brask is hard at level 4.</b> In test fights with nobody at the controls, a level 5 party won eight out of eight. At level 4 it won one out of eight at best. The <a href="#captain-brask">battle guide</a> has a plan for him.</li>
<li><b>Holding Captain Brask while he is at the lever doesn’t stop the pull.</b> From reading the code, he finishes it as soon as you let go. Knock him off the lever instead.</li>
<li><b>The next town says “Not yet built.”</b> Chapter 1 ends at the Milkmaid’s Rest.</li>
<li>The menu says you can camp at a well. You can’t. Camp on the open road, in Gran’s Hut or in The Big Toe.</li>
<li>The Options page says [[J]] hurries the text. In a conversation only [[K]] and [[L]] do.</li>
<li>“Try again, gently” leaves the difficulty on Story after the fight. Change it back in Options if you want to.</li>
<li>The songbook’s Song versions page shows the short name “strand” instead of a title.</li>
<li>Nothing in chapter 1 refills the pot. The four things you start with are all you get.</li>
<li>The large map is coarse, and menus leave the sides of the wide screen empty.</li>
</ul>
<h2 id="not-tested">Not tested yet</h2>
<ul>
<li>The Windows version, on Windows.</li>
<li>Any gamepad.</li>
<li>The music and sound effects. Nobody has listened to them yet.</li>
<li>Speed on an ordinary graphics card.</li>
<li>A whole chapter played by a person. Difficulty and pace come from the automatic player, which has finished the chapter every time we ran it on this version.</li>
</ul>
<h2 id="files">Files</h2>
{table(['System','File','Size','SHA-256'],[
['Linux','<code>blank-verse-linux-0.2.0-ch1.tar.gz</code>','51.2 MB','<code>25bec310e57b011a408a804e02825d40c54c1fbad50123758fe12c0040a63a68</code>'],
['Windows','<code>blank-verse-windows-0.2.0-ch1.zip</code>','49.5 MB','<code>e14071bae218f25f757bf2377a289c7b59569f25c42fa80d2fc6448f39928f75</code>']])}
<p><a href="#install">How to install</a></p>'''

LOG=f'''<p class="lead">Every version of Blank Verse so far, newest first.</p>
<p>A version number that ends in -ch1 is a test build that holds chapter 1 only.</p>
<h2 id="unreleased">Unreleased</h2>
<p class="soft">Finished in the game’s source, but in no build you can play. Any of it may change before a release.</p>
<h3>Added</h3>
<ul>
<li>Three sounds: a footstep, a landing, and a warning before a foe’s heavy attack.</li>
<li>Chips fly off blows, and dust comes off running, landing and heavy swings. Flourishes leave after-images, and a clean guard rings and flashes.</li>
</ul>
<h3>Changed</h3>
<ul>
<li>Captain Brask is level 4 instead of level 5. In test fights with nobody at the controls, a level 4 party now wins 13 out of 14, and a level 3 party 1 out of 8.</li>
<li>Every blow stops the picture for a moment, and heavy blows stop it for longer. The figure that was hit shudders, and the last foe falls in slow motion.</li>
<li>Letting go pauses for a quarter of a second. Then the Kept hits land one by one, each with a drum note, and the total comes last.</li>
<li>Menus fill the wide screen. The songbook keeps its page list, purse, pot, day and playing time on the left, and party cards show health, level, orders, bond and what the next level needs.</li>
<li>Shops, wells, cooking and camp show a portrait beside the list.</li>
<li>The world map is redrawn with painted ground, roads and coast, moving water, cloud shadows, and sea to the horizon.</li>
<li>The paper map has an inked coast, mountains, woods and roads.</li>
</ul>
<h3>Fixed</h3>
<ul>
<li>A button pressed while a blow stops the picture is now kept, not lost.</li>
<li>Faces on the songbook’s verse page no longer overlap.</li>
</ul>
<h3>Written, not playable</h3>
<ul>
<li>The story text of chapters 2 to 5 and the epilogue is written. Their places are not drawn yet, so no build contains them.</li>
<li>71 of a planned 140 Asides are written. The builds below hold the 14 that belong to chapter 1.</li>
</ul>
<h2 id="v0-2-0">0.2.0-ch1</h2>
<p class="soft">31 December 2026. Test build for Linux and Windows. <a href="#patch-notes">Read the full patch notes</a></p>
<h3>Added</h3>
<ul>
<li>A dialogue window with name ribbons and large portraits, and amber paper for Gravers.</li>
<li>Six drawn battle stages.</li>
<li>A plate for the foe’s name and health, struck damage numbers, and health that drains behind the bar.</li>
</ul>
<h3>Changed</h3>
<ul>
<li>The window is 1280 by 720. Rooms and fights are drawn at 640 by 360 with square pixels, and words and paper are smooth on top.</li>
<li>The battle display is wide for one or two fighters and compact for three or four.</li>
<li>A question stays on the screen while you choose an answer.</li>
<li>The menus, shops, map, title screen and logo share one songbook style.</li>
</ul>
<h2 id="v0-1-0">0.1.0-ch1</h2>
<p class="soft">31 December 2026. The first test build, for Linux and Windows.</p>
<h3>Added</h3>
<ul>
<li>Chapter 1, playable from the opening to the Milkmaid’s Rest: Sennet Strand, Underfoot, the walking machine Grandstride, and the road between them.</li>
<li>Battles on the Battle Line with Caz and Severine, two bosses, and Holds, Kept hits and Flourishes.</li>
<li>14 Asides and three optional duties in Underfoot.</li>
<li>Cooking, camping, good mornings and bonds, and 15 pages for saves.</li>
<li>Three levels of difficulty, and three ways to control a fight.</li>
<li>Smelling Salts at the smith’s in Underfoot, because Severine often falls early against Captain Brask.</li>
</ul>
<h3>Fixed while making this build</h3>
<ul>
<li>Many enemy attacks were cancelled, and a fight could freeze for good.</li>
<li>A loaded save could put you back in the wrong spot.</li>
<li>The words of an Aside ran as fast as the screen could draw them.</li>
<li>Both bosses were rebalanced.</li>
</ul>
<h3>Files</h3>
{table(['System','File','Size','SHA-256'],[
['Linux','<code>blank-verse-linux-0.1.0-ch1.tar.gz</code>','49.7 MB','<code>1442808ed810ec92249a44e49857ed6bbc982692947055708d3737f7cfdf11fd</code>'],
['Windows','<code>blank-verse-windows-0.1.0-ch1.zip</code>','47.9 MB','<code>38ec2cbfba2ced3dbadac44ae0fee04b7c6e806d867f4fdc0beaeca35d3d3f6b</code>']])}'''

START=f'''<p class="lead">What you need, how to start, which button does what, and how to keep your place.</p>
<h2 id="what-you-need">What you need</h2>
<ul>
<li>A Linux or Windows computer with graphics that support OpenGL 3.3.</li>
<li>About 80 MB of free space.</li>
<li>A keyboard, or a gamepad. The gamepad layout is built in, but it hasn’t been tested on a real one.</li>
</ul>
<p>The game doesn’t use the internet.</p>
<h2 id="install">Install and start</h2>
<h3>Linux</h3>
<ol>
<li>Unpack <code>blank-verse-linux-0.2.0-ch1.tar.gz</code> into a folder of your choice.</li>
<li>Start <code>BlankVerse.x86_64</code>, the only program in the folder.</li>
</ol>
<pre><code>tar -xzf blank-verse-linux-0.2.0-ch1.tar.gz
cd blank-verse-linux-0.2.0-ch1
./BlankVerse.x86_64</code></pre>
<h3>Windows</h3>
<ol>
<li>Right-click <code>blank-verse-windows-0.2.0-ch1.zip</code> and choose Extract All. Don’t start the game from inside the zip.</li>
<li>Open the new folder and start <code>BlankVerse.exe</code>.</li>
</ol>
<p>The program isn’t signed, so Windows may warn you about it. If you want to be sure you have the right file first, compare its checksum with the one in the <a href="#files">patch notes</a>.</p>
<div class="note"><p><b>Keep the folder together.</b> <code>BlankVerse.pck</code> holds the whole game and has to stay beside the program. To remove the game, delete the folder.</p></div>
<h2 id="title-menu">The title menu</h2>
{pic('title','The title screen: the Blank Verse logo over a sea at dusk, a small lamp-lit boat in the sky, and the menu','Go on singing appears once you have a save.')}
{table(['Choice','What it does'],[
['A new song','Starts a new game.'],
['Go on singing','Opens the list of your saves.'],
['Quick save','Opens your quick save. It works once and is then gone.'],
['Where it left off','Opens the last automatic save.'],
['Options','Sound, difficulty and the rest. You can change all of it later, too.'],
['Quit','Closes the game.']])}
<h2 id="controls">Controls</h2>
{table(['To do this','Keyboard','Gamepad'],[
['Move','[[Arrows]] or [[W]] [[A]] [[S]] [[D]]','D-pad or left stick'],
['Yes, talk, look, use','[[K]], [[X]], [[Enter]] or [[Space]]','[[A]]'],
['No, back','[[L]], [[C]], [[Esc]] or [[Backspace]]','[[B]]'],
['Open the menu','[[I]] or [[V]]','[[Y]]'],
['Pause','[[P]]','[[Start]]'],
['Walk slowly','Hold [[L]]','Hold [[B]]'],
['Turn the view on the map','[[Q]] and [[E]]','[[LB]] and [[RB]]'],
['Change the map’s size','[[T]] or [[F]]','[[Back]]'],
['Hurry a scene','Hold [[U]] and [[E]]','Hold [[LT]] and [[RB]]'],
['Full screen','[[F11]]','None']])}
<p>The <a href="#fight-buttons">battle guide</a> lists the buttons for a fight.</p>
<h2 id="options-first">Options worth setting first</h2>
<dl>
<dt><b>Difficulty</b></dt><dd>On Story, foes hit about a third less hard and your Holds last a second longer. On Hard, foes have a quarter more health and attack, and act sooner.</dd>
<dt><b>Battle control</b></dt><dd>By hand means that you do everything. Assisted walks up to the foe and guards for you, so you only choose when to strike. Hands off fights for you.</dd>
<dt><b>Pottle’s lid</b></dt><dd>This sets how often you meet foes on the road. Loose means more fights, and Tied down means hardly any.</dd>
<dt><b>Words</b></dt><dd>Slow, Normal, or At once.</dd>
</dl>
<h2 id="on-the-road">On the road</h2>
{pic('aside','Caz stands by the road on the world map while Galliard speaks on amber paper: Caz, when there’s a fight, do you hear drums?','An Aside on the road. The small map is in the corner.')}
<p>Pottle, the brass pot that walks beside Caz, hears foes before you do. When the lid rattles, a fight is a little over a second away. Stand still at once and the foe goes the other way.</p>
<p>Foes that are five or more levels below you leave you alone.</p>
<p>Sometimes a Graver starts to hum. Stand still for a moment and the party talks. These short scenes are called Asides. Walk on and they stop, and they pick up again later. Most of them can only be heard for part of the chapter, and the <a href="#asides">walkthrough</a> says when.</p>
<h2 id="saving">Saving</h2>
{talk(('gran','Tell the well how you are. Every place has a well. I like to think it gets back to me somehow.'),src='From chapter 1')}
<ul>
<li><b>Wells</b> save your game and heal everybody. You have 15 pages to save on.</li>
<li><b>Automatic saves</b> happen at points in the story. Open the last one with Where it left off.</li>
<li><b>A quick save</b> can be made in camp. It opens once.</li>
</ul>
<h3 id="where-saves-are">Where saves are kept</h3>
<p>On Linux they are in <code>~/.local/share/BlankVerse</code>. On Windows they should be in <code>%APPDATA%\\BlankVerse</code>, the usual place for this engine, but we haven’t checked that on Windows. The same folder holds <code>logs/godot.log</code>, which is worth sending with a fault report.</p>
<h2 id="camp">Camp, cooking and good mornings</h2>
<p>You can camp on the open road, in Gran’s Hut and in The Big Toe. Open the menu and choose Camp.</p>
<ul>
<li><b>Sleep</b> uses one thing from the pot and heals everybody. In the morning you choose who to say good morning to, and that friend’s bond grows.</li>
<li><b>Cook</b> to make one part of the party stronger. You start with four things for the pot and find no more in chapter 1, so spend them with care. A night at the inn costs 10 marks and nothing from the pot.</li>
</ul>
{pic('morning','The morning page: Who do you say good morning to? Caz, Galliard, Severine or Ottoline','Gravers like to be asked, too.')}
{table(['Dish','Needs','What it does','How it tastes'],[
['Gran’s Soup','2','Health up 12%','“It tastes like being told to sit down.”'],
['Tinned Anything','1','Guard up 12%','“Like a wall that means well.”'],
['Tide Porridge','2','Strength up 12%','“Hot, grey, and on your side.”']])}
<h2 id="bonds">Bonds</h2>
<p>Each fighter has a bond with their Graver. It grows with every fight, meal, good morning, Aside and duty, and moves through five ranks: Strangers, Acquainted, Company, Friends and Old Friends. From Company on, Holds last half a second longer. Friends can keep 18 hits on a held foe instead of 12, and Old Friends 24.</p>
<h2 id="shops">Shops</h2>
<p>You start with 120 marks and three Heels of Bread. Shops buy things back at half price.</p>
{table(['Item','Marks','What it does','Sold in'],[
['Heel of Bread','20','Mends about a third of one friend’s health','Both'],
['Sticking Plaster','30','Ends Burning, Slowed, Shaken and Skipping','Both'],
['Pocket Tea','45','Gives one friend two notes of Verve','Both'],
['Lamp Oil','50','Fire on every foe','Underfoot'],
['Hill Cheese','60','Hits harder for 20 seconds','Underfoot'],
['Underfoot Pie','70','Mends most of one friend’s health','Underfoot'],
['Smelling Salts','120','Gets a fallen friend up again','Underfoot'],
['Smith’s Leather','140','Armour: Guard 7','Underfoot'],
['Ground Edge','160','Weapon edge: Strength up 8. There is a free one in the Shin','Underfoot'],
['Lucky Turnip','300','Keepsake: half as much money again from every fight','Underfoot'],
['Ash Grip','380','Weapon edge: Strength up 13','Underfoot'],
['A Lost Tooth','400','Keepsake: more health','Underfoot']],num=(1,))}
<p>A keepsake that is worn for 20 fights becomes a Habit. Its effect then stays when you take it off.</p>
<h2 id="trouble">If something goes wrong</h2>
<ul>
<li><b>The game doesn’t open.</b> Check that <code>BlankVerse.pck</code> is in the same folder as the program and that you unpacked everything.</li>
<li><b>The log says “Could not load global script cache”.</b> That line is harmless and appears every time.</li>
<li><b>A fight is too hard.</b> When you lose, choose Try again, gently. It starts the fight over with full health and switches the difficulty to Story.</li>
<li><b>You found a fault.</b> Note the version in the corner of the title screen, the place, and what you did just before.</li>
</ul>'''

BATTLE=f'''<p class="lead">Fights are real-time and side-on. You move left and right along the Battle Line, and your best weapon is patience: stop a foe, pile on blows, and let them all land at once.</p>
{talk(('sev','You hit things. There is a difference. Watch.'),('ott','Oh, are we teaching? I love teaching.'),src='From the lesson in the Ankle, chapter 1')}
<h2 id="the-screen">The screen</h2>
{pic('held','Caz and Severine fight a held Lamp Walker inside Grandstride, with numbered marks on the display',pins=((75.5,7.5),(88.4,20),(68.8,41.5),(35.6,95),(28.6,84.5),(86.5,92.5)))}
<ol class="key">
<li><b>The foe</b> you are aiming at, and its health.</li>
<li><b>Hits</b> you have landed in a row.</li>
<li><b>Kept hits</b> on a held foe. The ring round the number is the time left.</li>
<li><b>Health</b>, as a number and a bar.</li>
<li><b>Verve</b>, as four notes.</li>
<li><b>Let Go</b> appears here while a foe is held.</li>
</ol>
<h2 id="fight-buttons">Buttons in a fight</h2>
{table(['To do this','Keyboard','Gamepad'],[
['Attack','[[J]] or [[Z]]','[[X]]'],
['Flourish','[[K]], alone or with a direction','[[A]]'],
['Guard','Hold [[L]], facing the foe','Hold [[B]]'],
['Jump','[[Up]]','Up'],
['Line Break','[[Q]]','[[LB]]'],
['Touch a held foe','[[E]]','[[RB]]'],
['Call a friend','Hold [[U]] or [[Shift]], then [[J]], [[K]] or [[L]]','Hold [[LT]], then [[X]], [[A]] or [[B]]'],
['Aim at the next foe','[[O]] or [[Tab]]','[[RT]]'],
['Pause and open the battle menu','[[I]] or [[P]]','[[Y]] or [[Start]]']])}
<p>The battle menu stops the fight. Use it for items, orders, choosing Flourishes, changing the control setting, or running away. You can’t run from a boss or a story fight.</p>
<h2 id="strike-guard-step">Strike, guard, step aside</h2>
<h3>Strike</h3>
<ul>
<li>Press [[J]] three times for a combination. The third blow is the hardest and knocks the foe back.</li>
<li>Hold a direction towards the foe with [[J]] to lunge further.</li>
<li>Hold [[Up]] with [[J]] to launch the foe. Press [[J]] again in the air.</li>
</ul>
<h3>Guard</h3>
<p>Guarding cuts a blow to a quarter. If you raise your guard in the last fifth of a second before the blow lands, the game shows “Clean!”. A clean guard takes no harm and gives you 5 Verve.</p>
<h3>Line Break</h3>
<p>[[Q]] steps you off the Battle Line for about two thirds of a second and costs 5 Verve. Most attacks pass you by, and flames go out. You step towards the front unless you hold [[Up]], which steps you back. It’s ready again after a little over a second.</p>
<h2 id="verve">Verve</h2>
<p>Verve pays for Flourishes and Line Breaks. You have four notes of 25 each, and you start a fight with 30. If you walk into a foe from behind in a room, you start with 50.</p>
<ul>
<li>Each ordinary hit you land gives 2.</li>
<li>Each hit from a Flourish gives 1.</li>
<li>Being hurt gives 2, and a clean guard gives 5.</li>
<li>Pocket Tea gives 50.</li>
</ul>
<h2 id="hold">Hold, load, let go</h2>
{talk(('sev','Once it is held, strike it as often as you can. The blows wait. When it wakes, it feels them all.'),('gal','When I’ve got hold of a thing, I can feel the other end. I think I could let go.'),src='From the lesson in the Ankle, chapter 1')}
<ol>
<li><b>Hold.</b> Dead Stop (Caz) or Stand Fast (Severine) freezes one foe for 3 seconds, or a boss for 2.4. You can hold one foe at a time.</li>
<li><b>Load.</b> Hit it with everything. The blows are kept, not dealt. A held foe keeps up to 12 hits, and each one makes the whole load 6% stronger.</li>
<li><b>Step clear.</b> If you caught the foe in the middle of a swing, that swing still lands when it wakes. A dashed white outline on the ground shows where.</li>
<li><b>Let go.</b> Press [[E]] with Caz and every blow lands at once. If the time runs out instead, only half the load lands.</li>
</ol>
<div class="note"><h3>What a full load is worth</h3><p>Twelve kept blows of 15 add up to 180. The bonus for twelve hits is 72%, so letting go deals 309. If the time runs out, it deals 154.</p></div>
{pic('letgo','The Kept hits burst out of the Lamp Walker, with a total of 281','Letting go. The large number is the total.')}
<h3>Turn a swing against its owner’s friends</h3>
<p>A swing that lands after a Hold hits the foe’s own side for more than twice its usual harm. Hold a foe in the middle of a swing, and its friends are the ones in danger. Severine’s touch, called Shift, moves a held foe towards the nearest other foe, so you can choose where the swing comes down.</p>
<p>After a Hold, a boss can’t be held again for four seconds. The game shows “It shrugs it off” if you try.</p>
<h2 id="flourishes">Flourishes</h2>
<p>Each fighter has six places for Flourishes: [[K]] alone, with a side, with up, with down, with [[Q]], and with [[E]]. Choose them in the menu or during a fight.</p>
{pic('flourishes','The Flourishes page for Caz: Hullsplitter alone, Dead Stop to the side, and four empty places')}
{table(['Flourish','Who','Verve','Learned','What it does'],[
['Hullsplitter','Caz','15','From the start','A heavy overhead chop'],
['Dead Stop','Caz','25','The lesson in the Ankle','Holds one foe'],
['Crane Swing','Caz','20','Level 6','A spinning sweep that drags foes into one heap'],
['Cast Off','Caz','18','Level 10, Acquainted','Throws the axe and catches it'],
['Good Posture','Severine','15','From the start','A long, correct thrust'],
['Stand Fast','Severine','25','From the start','Holds one foe'],
['Close Ranks','Severine','20','Level 8','Three thrusts that push foes back'],
['Get Up, My Dear','Severine','40','Level 12','Gets a fallen friend up']],num=(2,))}
<p>Most players will finish chapter 1 around level 5, before the later Flourishes. Leave the [[Q]] and [[E]] places empty at first: those buttons also do a Line Break or a touch.</p>
<h2 id="friends">Friends and orders</h2>
<p>Your friends fight on their own and follow an order that you set in the menu. You can change it in the middle of a fight.</p>
{table(['Order','What your friend does'],[
['Attack','Fights the nearest foe.'],
['Defend','Guards, and stands between foes and the back.'],
['Support','Heals first, then casts.'],
['Follow me','Goes for the foe you are aiming at.'],
['Hold for me','Saves Verve and freezes whatever is about to hit you.'],
['Load up','Rushes to any held foe and piles on hits.']],stack=False)}
<p>Load up is the quickest way to fill a Hold. To <b>Call</b> a friend, hold [[U]] and press [[J]], and they use their main Flourish at once. You can’t move while you hold [[U]].</p>
<h2 id="afflictions">Afflictions</h2>
<p>You can meet two in chapter 1. A Sticking Plaster ends either of them.</p>
<ul>
<li><b>Shaken</b> stops you from guarding for 6 seconds. It comes from a Lamp Moth’s dust.</li>
<li><b>Burning</b> eats at your health for 4 seconds. It comes from Captain Brask’s steam, and a Line Break puts it out.</li>
</ul>
<h2 id="foes">Foes of chapter 1</h2>
{table(['Foe','Level','Marks','May drop','Watch for'],[
['Skip Crab','1','8','Heel of Bread','Blinks a short way along the Line'],
['Skip Dog','2','10','Heel of Bread','Blinks a short way along the Line'],
['Wreck Gull','2','9','Pocket Tea','Stays in the air: jump, or launch it'],
['Hill Goat','3','12','Hill Cheese','Charges'],
['Lamp Moth','4','14','Lamp Oil','Dust that leaves you Shaken'],
['Lamp Walker','4','16','Lamp Oil','A stomp, and a bolt along the Line'],
['Lamp Sentry','5','24','Sticking Plaster','A slow, heavy club. It’s hard to stagger, so hold it'],
['Stone Wolf','7','22','Hill Cheese','Far above your level on the road to Underfoot. Run if you must']],num=(1,2))}
<h2 id="the-crane">Boss: the Crane</h2>
{pic('crane','Caz stands at the foot of the Crane, a brass and iron machine three times Caz’s height, on the beach','The tip says it all: it moves in jerks, then stops dead.')}
<p>You meet it alone, at level 1 or 2, before you have learned to hold.</p>
<ol>
<li><b>Wait.</b> It has three moves: a swing of the hook, a walk of three steps, and a stomp. Guard, or stay out of reach.</li>
<li><b>Hit it while it’s stopped.</b> After each move it stands still for well over a second, and it takes 1.7 times the harm. Get close and use the three-hit combination, then a Hullsplitter. One of each fits into a single stop.</li>
<li><b>Get out in time.</b> When it starts to move again, raise your guard or step away.</li>
</ol>
<h2 id="captain-brask">Boss: Captain Brask</h2>
{pic('brask','Caz and Severine corner Captain Brask on the Knee, under the tip: Stop him before he pulls the lever!','The small gauge on the right counts how far the foot has dropped.')}
<p>Be level 5. Bring two Smelling Salts, a few pies or loaves, and a Sticking Plaster. Save at the well in the Gear Loft first.</p>
<ol>
<li><b>At the start</b> he uses a thrust, a triple thrust, and steam that sets you Burning. Guard the thrusts, and use a Line Break against the steam. Hold him, load him and let go.</li>
<li><b>Below about 70% of his health</b> he runs to the right for the lever. He takes two and a half seconds to pull it. Follow him and hit him: three blows knock him off. He tries again about every nine seconds.</li>
<li><b>Below about a third</b> he forgets the lever and fights faster, with his fists and steam. Keep a Hold ready for the finish.</li>
</ol>
<div class="note"><h3>Don’t hold him at the lever</h3><p>In this build a Hold only pauses the pull, and he finishes it as soon as you let go. Hold him before he sets off, or knock him off with plain blows. Each pull drops the foot and throws the party about. A fifth pull puts his health back to 72%, but it also gets your party up again with full health.</p></div>
<h2 id="losing">When you lose</h2>
<p>Losing costs you nothing except the items you used. You have three choices.</p>
<ul>
<li><b>Try again</b> starts the fight over with full health.</li>
<li><b>Try again, gently</b> does the same and switches the difficulty to Story. It stays there until you change it back in Options.</li>
<li><b>Put the book down</b> goes back to the title.</li>
</ul>'''

def stop(id,t,y,sub,red=0): return f'<li><a href="#{id}"><img src="img/note{2 if red else 0}.webp" width="36" height="48" alt="" style="--y:{y}px">{t}<small>{sub}</small></a></li>'
WALK=f'''<p class="lead">Every stop in order, with what to do, what to pick up, and when to listen.</p>
<p>This page gives away what happens in chapter 1. It says nothing about later chapters.</p>
<h2 id="route">The route</h2>
<ol class="route">
{stop('sennet-strand','Sennet Strand',22,'Boss: the Crane',1)}
{stop('road-to-underfoot','The road',12,'First Asides')}
{stop('underfoot','Underfoot',2,'Shop, inn, well')}
{stop('the-ankle','The Ankle',12,'Learn to hold')}
{stop('the-shin','The Shin',7,'Free weapon edge')}
{stop('mess-room','The Mess Room',17,'No fight')}
{stop('gear-loft','The Gear Loft',2,'Lever and well')}
{stop('the-knee','The Knee',-3,'Boss: Brask',1)}
{stop('back-in-underfoot','Underfoot again',12,'Three duties')}
{stop('milkmaids-rest','The Milkmaid’s Rest',22,'End of chapter 1')}
</ol>
<p class="soft small">Red notes are boss fights.</p>
<p>The automatic player fights everything in its way. It reaches level 2 after the Crane, level 3 after the lesson in the Ankle, level 4 in the Shin and level 5 at the Knee. If you are behind that, fight a little more before Captain Brask.</p>

<h2 id="sennet-strand">Sennet Strand</h2>
<span class="goal">“The loose plate is halfway down the beach. Cut it free.”</span>
{pic('strand','Sennet Strand: Caz on a beach of brick-red wreckage, by a hut with a round roof and a door')}
<ol>
<li>Walk to the loose plate halfway along the beach and press [[K]]. Two Skip Crabs come out from under it.</li>
<li>Go to the far end of the beach, to the east, and sit with Caz’s mother. The axe speaks up. Then you fight a crab, a dog and another crab.</li>
<li>Beat <a href="#the-crane">the Crane</a>.</li>
<li>After supper and a night’s sleep, Gran gives you 3 Heels of Bread, 2 Pocket Teas and 80 marks. Say your first good morning.</li>
<li>Lean over the well in the middle of the beach. It saves the game and heals you.</li>
<li>Say goodbye to your mother, then leave by the west end of the beach. Marl’s shop sells bread, tea and plasters if you want more.</li>
</ol>

<h2 id="road-to-underfoot">The road to Underfoot</h2>
<span class="goal">“Take the road east to Underfoot.”</span>
<p>Follow the road east. Crabs, dogs, gulls and goats live near the beach. Closer to Underfoot you may meet a Stone Wolf at level 7, which is too strong for one person at this point. Stand still when Pottle’s lid rattles.</p>
<p>Three Asides can only be heard before you reach Underfoot. One of them needs six fights behind you, so stop and listen on the way.</p>

<h2 id="underfoot">Underfoot</h2>
<span class="goal">“Buy one pie at the stall by the east wall. Bring it to The Big Toe.”</span>
{pic('underfoot','Underfoot: a cobbled square under white enamel, with washing on a line, a well and three townspeople')}
<ol>
<li>Severine Valcroft arrests you as you arrive, and takes you to The Big Toe, the inn. Its door is in the upper left of the square.</li>
<li>Buy a pie from Hob the Younger at the stall by the east wall. However you haggle, it costs 40 marks. If you can’t pay, he gives it to you.</li>
<li>Stand still on the way back for an Aside, then take the pie to Severine. Both of your bonds grow.</li>
<li>After the visitor leaves, go out into the square. The foot of the great machine drops, and Severine joins you at your own level.</li>
<li>Shop with Hollis the smith. Smelling Salts are the best buy for what is coming. Don’t buy the Ground Edge, because there is a free one in the Shin.</li>
<li>Save at the well, then climb the rope ladder under the foot.</li>
</ol>
<p>You can’t leave town by road until Captain Brask is beaten. You can always climb back down from the Ankle to shop and save.</p>

<h2 id="the-ankle">Grandstride: the Ankle</h2>
<span class="goal">“Go up the leg. Pistons can be stopped, and let go again.”</span>
{pic('ankle','The Ankle: a brown brick floor inside the machine, a white piston, a Lamp Walker and a Lamp Moth')}
<ul>
<li>A lesson fight against a Lamp Walker and a Lamp Moth teaches you to <a href="#hold">hold and let go</a>.</li>
<li>Touch a piston with [[K]] to stop it. Touch it again to let it go. It moves again by itself after about nine seconds.</li>
<li><b>Chests:</b> 80 marks in the lower right, and an Underfoot Pie on the ledge in the upper left.</li>
<li><b>Way on:</b> ride a piston up and leave at the top right.</li>
</ul>

<h2 id="the-shin">Grandstride: the Shin</h2>
{pic('shin','The Shin: Caz beside a Lamp Sentry on a ledge between two white pistons')}
<ul>
<li>A Lamp Walker and a Lamp Moth are on the floor. A Lamp Sentry, slow and heavy, stands on the middle ledge.</li>
<li><b>Chests:</b> 2 Pocket Teas in the lower right, and the Ground Edge at the left of the middle ledge. Put the edge on Caz’s axe straight away.</li>
<li><b>Way on:</b> stop the left piston halfway up to step onto the middle ledge. The second piston takes you to the top. Leave at the top right.</li>
</ul>

<h2 id="mess-room">Grandstride: the Mess Room</h2>
<p>There is no fight here. Take your time, look around, and walk on.</p>

<h2 id="gear-loft">Grandstride: the Gear Loft</h2>
<span class="goal">“Find the lever that opens the gate, then climb to the Knee.”</span>
{pic('loft','The Gear Loft: Caz beside a well, with a Lamp Walker behind a blue-green gate above')}
<ol>
<li>Fight the Lamp Sentry and the Lamp Moth, or walk round them.</li>
<li>Ride the piston to the ledge in the upper left. The chest there holds the Loft Cog, a keepsake that makes its wearer strike harder.</li>
<li>Pull the lever on the same ledge to open the gate.</li>
<li>Behind the gate are two Lamp Walkers and a chest with 2 Underfoot Pies.</li>
<li>Use the well in the lower right. It’s the last one before the boss.</li>
<li>Leave at the upper right.</li>
</ol>

<h2 id="the-knee">Grandstride: the Knee</h2>
{pic('knee','The Knee: Caz and Severine face Captain Brask beside an empty red chair')}
<p>Be level 5 before you walk up to Captain Brask. The <a href="#captain-brask">battle guide</a> has the full plan. The short version: knock him off the lever, use Line Breaks against the steam, and get Severine up quickly when she falls.</p>

<h2 id="back-in-underfoot">Back in Underfoot</h2>
<p>Three duties are pinned to the notice by the inn door. None of them is needed to go on, and each one makes the bonds of Caz and Severine grow. Do them before you leave.</p>
{pic('duties','The Duties page: One bolt, loose. One swing, too low. One saying, out of date.','“Signed, S. Valcroft. Nobody is to be late.”')}
{table(['Duty','How to do it'],[
['One bolt, loose','Ask Hollis the smith for a spanner. Then go to Hob the Younger at the pie stall.'],
['One swing, too low','Ask Mags for some washing line. Then see the boy by the swing.'],
['One saying, out of date','Talk to Hob the Elder and choose a new saying. All three answers count.']])}

<h2 id="milkmaids-rest">The Milkmaid’s Rest</h2>
<span class="goal">“Meet Warden Lull at the small Rest, up the road to the east.”</span>
{pic('milkrest','The Milkmaid’s Rest: a green field with trees, where Severine waits beside Warden Lull')}
<p>Take the road east out of Underfoot. What happens here ends the chapter, and the card says Good Morning. Afterwards you can walk on and hear the last two Asides. The next town on the road says “Not yet built.”</p>

<h2 id="asides">All 14 Asides</h2>
<p>Stand still for a moment when a Graver hums. Nine of the fourteen can be missed, so this list is in the order in which they close.</p>
{table(['When you can hear it','What they talk about'],[
['On the road, before you reach Underfoot','Where the sea has gone'],
['On the road, before you reach Underfoot','A hat that Galliard used to have'],
['On the road, before you reach Underfoot, after six fights','Whether you were rude to a crab'],
['While you are carrying the pie','What the pie smells like'],
['After the arrest, before the foot drops','Square rivets'],
['Inside Grandstride, after the lesson','The nine machines Caz has taken to pieces'],
['Inside Grandstride, once you reach the Shin','How high up you are'],
['Inside Grandstride, after the Mess Room','The cook'],
['After Captain Brask, before the Milkmaid’s Rest','Who won'],
['Any time after the lesson','Drums'],
['Any time after the lesson','A joke about a duck'],
['Any time after Captain Brask','Turnips, arranged by rank'],
['After the Milkmaid’s Rest','What the axe felt'],
['After the Milkmaid’s Rest','Dust']],stack=False)}'''

VIEWS=[('patch-notes','Patch notes: 0.2.0-ch1',PATCH),('change-log','Change log',LOG),('getting-started','Getting started',START),('battle-guide','Battle guide',BATTLE),('chapter-1','Chapter 1 walkthrough',WALK)]
