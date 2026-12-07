extends SceneTree

## A headless walk of S4's foundation: the viewport shows exactly the map, the
## body moves at the speed its scene sets, walls and crates are solid, and the
## doorway is a doorway.
##
## Run: godot --headless --path . --script res://tests/walk.gd

var _passed := 0
var _failed := 0


func _init() -> void:
	call_deferred("_run")


func _run() -> void:
	var main: Node = (load("res://scenes/main.tscn") as PackedScene).instantiate()
	root.add_child(main)
	await process_frame
	await process_frame

	var amanda: CharacterBody2D = main.get_node("Amanda")
	var camera: Camera2D = main.get_node("Camera")

	_check("amanda starts clear of the crates and hatch", amanda.global_position.is_equal_approx(Vector2(160, 150)))

	# The map is exactly one 320 x 180 screen, and the camera does not move.
	_check("the view is the whole map", camera.get_screen_center_position().is_equal_approx(Vector2(160, 90)))

	# Walk right. 20 physics frames at 72 px/s is about 24 px.
	var start := amanda.global_position
	await _hold(["move_right"], 20)
	var walked := amanda.global_position - start
	_check("walking right moves her right", walked.x > 15.0 and walked.x < 30.0)
	_check("walking right does not drift her vertically", absf(walked.y) < 1.0)

	# The top wall stops her, and she keeps her footing rather than clipping in.
	amanda.global_position = Vector2(160, 30)
	await physics_frame
	await _hold(["move_up"], 60)
	_check("the wall stops her", amanda.global_position.y > 8.0 and amanda.global_position.y < 13.0)

	# Walking along the wall slides rather than sticking.
	start = amanda.global_position
	await _hold(["move_up", "move_right"], 20)
	_check("she slides along the wall", amanda.global_position.x - start.x > 15.0)
	_check("still pressed against the wall", amanda.global_position.y < 13.0)

	# The doorway is drawn and closed for now; step 2 turns it into a walk.
	amanda.global_position = Vector2(240, 30)
	await physics_frame
	await _hold(["move_up"], 60)
	_check("the doorway is shut in step 1", amanda.global_position.y > 8.0)

	# A crate is solid.
	amanda.global_position = Vector2(276, 168)
	await physics_frame
	await _hold(["move_up"], 40)
	_check("a crate stops her", amanda.global_position.y > 148.0 and amanda.global_position.y < 160.0)

	# Nothing she did moved the camera.
	_check("the camera never moves", camera.get_screen_center_position().is_equal_approx(Vector2(160, 90)))

	print("")
	if _failed == 0:
		print("S4 walk: %d checks passed" % _passed)
		quit(0)
	else:
		print("S4 walk: %d passed, %d FAILED" % [_passed, _failed])
		quit(1)


func _hold(actions: Array, frames: int) -> void:
	for action in actions:
		Input.action_press(action)
	for i in frames:
		await physics_frame
	for action in actions:
		Input.action_release(action)
	await physics_frame
	await physics_frame


func _check(what: String, ok: bool) -> void:
	if ok:
		_passed += 1
		print("  ok   %s" % what)
	else:
		_failed += 1
		print("  FAIL %s" % what)
