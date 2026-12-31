#!/bin/bash
# run.sh h <botarg>  headless | run.sh x <botarg>  with a virtual screen
G=~/godotengine/godot/bin/godot.linuxbsd.template_debug.x86_64
cd . && python3 tools/gdx.py code game/src
if [ $1 = h ]; then timeout ${T:-120} $G --headless --path game -- "$2" 2>&1; else timeout ${T:-120} xvfb-run -a -s "-screen 0 1280x720x24" $G --path game --fixed-fps 60 --audio-driver Dummy --rendering-driver opengl3 -- "$2" 2>&1; fi | grep -v '^ *$\|global script cache\|get_global_class_list\|^Godot Engine\|XKEYBOARD\|^OpenGL\|V-Sync\|gl_manager\|Keeping screen\|screen_set_keep\|cached shader\|shader_gles3\|sandbox'
