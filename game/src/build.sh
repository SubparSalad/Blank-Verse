#!/bin/bash
# build.sh <version>: packs game/ and pairs it with the release players. Output in out/
set -e
V=$1; cd .; python3 tools/gdx.py code game/src; python3 tools/blankrooms.py off; python3 tools/parse_rooms.py; cp data/story*.txt data/asides.txt data/errands.txt game/data/
B=~/godotengine/godot/bin; O=out; rm -rf "$O"; L=$O/blank-verse-linux-$V; W=$O/blank-verse-windows-$V; mkdir -p $L $W
cp tools/pack.gd game/pack.gd; $B/godot.linuxbsd.template_debug.x86_64 --headless --path game --script res://pack.gd -- $L/BlankVerse.pck | grep PACK; rm game/pack.gd
cp $L/BlankVerse.pck $W/; cp $B/godot.linuxbsd.template_release.x86_64 $L/BlankVerse.x86_64; chmod 755 $L/BlankVerse.x86_64
cp $B/godot.windows.template_release.x86_64.exe $W/BlankVerse.exe
for d in $L $W; do cp tools/README-build.txt $d/README.txt; cat ~/godotengine/godot/LICENSE.txt ~/godotengine/godot/COPYRIGHT.txt > $d/ENGINE-LICENCES.txt; cp game/fonts/OFL.txt $d/FONT-LICENCE.txt; done
cd $O; tar --owner=0 --group=0 --numeric-owner -czf blank-verse-linux-$V.tar.gz blank-verse-linux-$V; python3 -c "import shutil;shutil.make_archive('blank-verse-windows-$V','zip','.','blank-verse-windows-$V')"
sha256sum *.tar.gz *.zip | tee SHA256SUMS; ls -l
