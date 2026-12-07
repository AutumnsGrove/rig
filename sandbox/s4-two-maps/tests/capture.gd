extends SceneTree

## Boots the yard windowed, walks Amanda to two places, and saves the viewport
## at its real 320 x 180 so the greybox can be judged at game scale.
##
## Run: godot --path . --script res://tests/capture.gd --quit-after 900
## Output: screenshots/ (gitignored)

const OUT := "res://screenshots/"


func _init() -> void:
	call_deferred("_run")


func _run() -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(OUT))
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	root.add_child(main)
	for i in 8:
		await process_frame
	await _shot("yard-start")

	# Stand at the hatch, so the two sizes are in one frame.
	await _walk(["move_left"], 50)
	await _walk(["move_up"], 22)
	await _shot("yard-hatch")

	# Walk to the doorway and be turned away by it.
	await _walk(["move_right"], 40)
	await _walk(["move_up"], 60)
	await _shot("yard-door")

	quit(0)


func _walk(actions: Array, frames: int) -> void:
	for action in actions:
		Input.action_press(action)
	for i in frames:
		await physics_frame
	for action in actions:
		Input.action_release(action)
	for i in 4:
		await process_frame


func _shot(which: String) -> void:
	await RenderingServer.frame_post_draw
	var image := root.get_texture().get_image()
	var path := ProjectSettings.globalize_path(OUT + which + ".png")
	image.save_png(path)
	print("wrote %s %dx%d" % [path, image.get_width(), image.get_height()])
