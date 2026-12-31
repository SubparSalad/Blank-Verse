# Brief for helpers drawing far folk
You are drawing townspeople sprite sheets for an original PS1-spirit JRPG (2D sprites, about 90 pixels tall, posed 3D model rendered to small pixels). Everything is installed in scratch/w. Work only in your own cast file(s) in scratch/w/far. Do not edit far.py, anything in scratch/w/folk or scratch/w/s3, or any other helper's file; if a shared garment needs a change, subclass or copy it into your cast file.

Read in this order: scratch/w/far/HOWTO.md, scratch/w/far/far.py, scratch/w/folk/folk.py (class Fig: how poses, legs, arms and faces work), then skim scratch/w/folk/parts.py, props.py, moves.py. scratch/w/folk/cast4.py is the worked example of finished people: copy its pattern exactly (person(...), stand, gait, near, hold, rows). cast2.py has G_, table, carry, FEEL; cast3.py has chair, cloak, scarf-like bits. scratch/w/far/proto.py has one rough person per place, as a starting point for clothes.

Each person needs: the shared rows (they come by themselves), 4 to 6 rows of their own (at least one with 3 or 4 drawings that tells something about daily life where they come from, one funny or tender one), and FEEL() (laugh, surprise, sad). 38 to 48 drawings in all. No fighting, no weapons.

Rules
- Each drawing is a whole new pose that is held. Strong, readable poses with a clear outline; weight on the feet; bodies lean and twist. No tiny in-between changes.
- Clothes and customs are invented. Never copy a real people's dress, holy things or stereotypes. Everyone is dignified, warm and a bit funny, like good late-90s JRPG townsfolk. No names, no plot: the name is a role.
- Vary age, build, skin, hair and face. Two people from one place must differ in outline, not only colour.
- One strong colour per person, muted others. Patterns need lines 2 pixels thick or they turn to noise.
- `title` is one short, warm, funny line in plain words. `rough` (optional) says honestly what is still weak.
- Yaw: 90 faces the viewer, 12 faces right, -90 faces away, 55 to 70 three-quarter. Use 20 to 45 for work done to the side. Hands are (forward, up, outward) from the shoulder in arm lengths; feet (forward, lift, outward) in hip heights. The right hand (hR) is nearest the viewer when facing right. Keep hands and props off the face.
- Nothing may touch the edge of the 160 by 152 cell (ground at 70 across, 16 up). rowsf.py warns you.

Loop: write a person, `python3 lookf.py <module> <person> 5 out.png` and look; fix the model until it is lovely at both sizes; add rows, `python3 rowsf.py <module> <person> all 4 out.png` and look at every drawing; fix what is unclear, poking through, floating or cut off. Also check `rowsf.py ... base`. Then `python3 makef.py <module> a,b,c` and look at each sheet.png. Look for: knees through skirts, hands inside bodies, props floating, faces hidden, feet off the ground when standing, unreadable props. Use your own output file names (put your module name in them), so helpers don't overwrite each other. Images above about 1900 pixels wide are hard to see, so look at one or two people at a time.

Free tools only. Do not touch the project folder (the lead copies finished work), GitHub, or any paid service. Do not post messages to anyone. When finished, answer with: the people made, drawings each, sheet folder names, and honest weak spots, in under 150 words.
