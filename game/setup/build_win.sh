while ! grep -q done3 ~/build.log; do sleep 5; done
cd ~/godotengine/godot
scons -j3 profile=$HOME/custom.py platform=windows use_mingw=yes d3d12=no target=template_release > ~/b2.log 2>&1; echo done2b $? >> ~/build.log
