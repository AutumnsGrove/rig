extends SceneTree

## Boots the yard windowed, walks Amanda to the hatch and through the door, and
## saves the viewport at its real 320 x 180 at each stop, so the greybox can be
## judged at game scale.
##
## Run: godot --path . --script res://tests/capture.gd --quit-after 900
## Output: screenshots/ (gitignored)

const OUT := "res://screenshots/"

var _main: Node


func _init() -> void:
	call_deferred("_run")


func _run() -> void:
	DirAccess.make_dir_recursive_absolute(ProjectSettings.globalize_path(OUT))
	_main = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	root.add_child(_main)
	for i in 8:
		await process_frame
	await _shot("yard-start")

	# Stand at the hatch, so two sizes are in one frame.
	await _walk(["move_left"], 50)
	await _walk(["move_up"], 22)
	await _shot("yard-hatch")

	# Step through the shed door.
	await _teleport(240, 40)
	await _walk(["move_up"], 45)
	await _shot("shed")

	# And back out the way she came.
	await _walk(["move_down"], 40)
	await _shot("yard-back")

	quit(0)


func _teleport(x: float, y: float) -> void:
	_main.get_node("Amanda").global_position = Vector2(x, y)
	for i in 3:
		await process_frame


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
