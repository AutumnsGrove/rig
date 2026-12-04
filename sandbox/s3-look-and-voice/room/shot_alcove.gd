extends SceneTree

func _initialize() -> void:
	_run.call_deferred()


func _run() -> void:
	var scene := (load("res://room/alcove.tscn") as PackedScene).instantiate()
	root.add_child(scene)
	for _i in 40:
		await physics_frame
	await RenderingServer.frame_post_draw
	var path := OS.get_environment("SAVE")
	if path.is_empty():
		path = "/tmp/alcove.png"
	root.get_texture().get_image().save_png(path)
	print("saved ", path)
	quit()
