import sheet
S='Chapter %d foe. First pass, free method. # drawings.'
for ks,c in((('skip-crab','skip-dog','hill-goat','wreck-gull','lamp-moth','lamp-walker','lamp-sentry'),1),(('low-bell','handbell','late-lampman','late-boarder','rest-robber','somebodys-coat','stone-wolf','tusker','rook-of-kessel'),2),(('wave-pike','rope-eel','slow-jelly'),3),(('karstholm-guard','karstholm-sergeant','harbour-guard','harbour-archer'),4),(('nobodys-uniform','amber-elk'),5)):
    for k in ks: sheet.relabel(k,S%c,'SPOILER: chapter 5' if c==5 else None); sheet.ship(k)
