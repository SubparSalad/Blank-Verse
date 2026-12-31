cd ~/godotengine/godot
scons -j4 profile=$HOME/custom.py platform=linuxbsd target=template_debug > ~/b1.log 2>&1; echo done1 $? >> ~/build.log
scons -j4 profile=$HOME/custom.py platform=windows use_mingw=yes target=template_release > ~/b2.log 2>&1; echo done2 $? >> ~/build.log
scons -j4 profile=$HOME/custom.py platform=linuxbsd target=template_release > ~/b3.log 2>&1; echo done3 $? >> ~/build.log
