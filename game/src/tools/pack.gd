extends SceneTree
# Packs game/ into a .pck. godot --headless --path game --script <this> -- out.pck
func _init():
	var out: String = OS.get_cmdline_user_args()[0]; var p := PCKPacker.new(); var e := p.pck_start(out); var n := 0
	if e != OK: print("PACK FAIL start ", e); quit(1); return
	for f in walk("res://"):
		if f.ends_with("chk.gd") or f.ends_with("pack.gd"): continue
		e = p.add_file(f, ProjectSettings.globalize_path(f)); n += 1
		if e != OK: print("PACK FAIL ", f, " ", e); quit(1); return
	e = p.flush(); print("PACKED ", n, " files, result ", e); quit(0 if e == OK else 1)
func walk(d: String) -> Array:
	var r := []
	for f in DirAccess.get_files_at(d): r.append(d.path_join(f))
	for s in DirAccess.get_directories_at(d): if not s.begins_with("."): r.append_array(walk(d.path_join(s)))
	return r
