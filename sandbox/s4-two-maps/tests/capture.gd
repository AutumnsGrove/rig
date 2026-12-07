extends SceneTree

## Boots the world windowed and saves the viewport at its real 320 x 180 at
## three moments: both bodies in the yard, Seth driven at the hatch, and the
## shed with Seth left behind in the yard.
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

	# Hand control to Seth and stand him at the hatch.
	await _teleport("Amanda", 124, 114)
	await _press_switch()
	await _walk(["move_left"], 25)
	await _shot("seth-hatch")

	# Hand it back, then walk Amanda through the shed door.
	await _press_switch()
	await _teleport("Amanda", 240, 40)
	await _walk(["move_up"], 45)
	await _shot("shed")

	quit(0)


func _teleport(who: String, x: float, y: float) -> void:
	_main.get_node(who).global_position = Vector2(x, y)
	for i in 3:
		await process_frame


func _press_switch() -> void:
	var event := InputEventAction.new()
	event.action = "switch"
	event.pressed = true
	Input.parse_input_event(event)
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
