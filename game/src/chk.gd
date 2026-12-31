extends SceneTree
func _init():
	for f in ["data","ui","story","field","battle","world","menu","title","bot","main"]:
		var s = load("res://src/"+f+".gd"); print(f, " ", s != null and s.can_instantiate())
	quit()
