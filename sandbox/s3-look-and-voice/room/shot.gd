extends SceneTree
## Capture the comparison room to a PNG and quit. Bounded by --quit-after as
## well, so it can never sit on the desktop.

func _initialize() -> void:
	_run.call_deferred()


func _run() -> void:
	var scene := (load("res://room/room.tscn") as PackedScene).instantiate()
	root.add_child(scene)
	for _i in 30:
		await physics_frame
	await RenderingServer.frame_post_draw
	root.get_texture().get_image().save_png("/tmp/room.png")
	print("saved /tmp/room.png")
	quit()
