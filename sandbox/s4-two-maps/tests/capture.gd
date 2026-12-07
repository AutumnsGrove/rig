extends SceneTree

## Boots the world windowed and saves the viewport at its real 320 x 180 at
## four moments: both bodies in the yard, Seth working the hatch, the light
## under the shed door with him out of frame, and the hatch open on return.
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
	await _shot("yard-both")

	# Send Seth from beside the hatch, and catch the job part-way.
	await _teleport("Amanda", 64, 132)
	await _press_action("interact")
	await _wait(150)
	await _shot("seth-working")

	# Let it finish, then go inside and look at the door.
	await _wait(150)
	await _teleport("Amanda", 240, 40)
	await _walk(["move_up"], 45)
	await _shot("shed-telltale")

	# Catch Seth's line on the way past, subtitles and all.
	await _seconds(3.0)
	await _shot("shed-talk")

	# And back out to the open hatch.
	await _walk(["move_down"], 45)
	await _shot("yard-open")

	quit(0)


func _teleport(who: String, x: float, y: float) -> void:
	_main.get_node(who).global_position = Vector2(x, y)
	for i in 3:
		await process_frame


func _press_action(action: String) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	Input.parse_input_event(event)
	for i in 3:
		await process_frame


func _seconds(seconds: float) -> void:
	await create_timer(seconds).timeout
	for i in 3:
		await process_frame


func _wait(frames: int) -> void:
	for i in frames:
		await physics_frame
	for i in 3:
		await process_frame


func _walk(actions: Array, frames: int) -> void:
	for action in actions:
		Input.action_press(action)
	await _wait(frames)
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
