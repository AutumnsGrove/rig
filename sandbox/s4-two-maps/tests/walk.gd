extends SceneTree

## A headless walk of S4's foundation: the viewport shows exactly the map, the
## body moves at the speed its scene sets, walls and crates are solid, and the
## doorway is a walk between two maps.
##
## Run: godot --headless --path . --script res://tests/walk.gd

const YARD := "res://scenes/yard.tscn"
const SHED := "res://scenes/shed.tscn"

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
	var holder: Node2D = main.get_node("MapHolder")

	_check("the yard is the first map", _map(holder) == YARD)
	_check("amanda starts clear of the crates and hatch", amanda.global_position.is_equal_approx(Vector2(160, 150)))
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

	# A crate is solid.
	amanda.global_position = Vector2(276, 168)
	await physics_frame
	await _hold(["move_up"], 40)
	_check("a crate stops her", amanda.global_position.y > 148.0 and amanda.global_position.y < 160.0)

	# A door is a walk: north through the yard doorway.
	amanda.global_position = Vector2(240, 40)
	await physics_frame
	var through := await _walk_until(["move_up"], func() -> bool: return _map(holder) == SHED, 90)
	_check("the doorway leads to the shed", through)
	_check("only one map is loaded", holder.get_child_count() == 1)
	_check("she arrives on the door's x", absf(amanda.global_position.x - 240.0) < 0.5)
	_check("she arrives inside the shed", amanda.global_position.y > 150.0 and amanda.global_position.y < 172.0)
	_check("the camera did not move", camera.get_screen_center_position().is_equal_approx(Vector2(160, 90)))

	# The bench in the shed is solid, so the map swapped underneath her.
	amanda.global_position = Vector2(60, 90)
	await physics_frame
	await _hold(["move_up"], 40)
	_check("the shed's furniture is solid", amanda.global_position.y > 54.0 and amanda.global_position.y < 62.0)

	# And the same door brings her back, on the same x.
	amanda.global_position = Vector2(240, 160)
	await physics_frame
	var back := await _walk_until(["move_down"], func() -> bool: return _map(holder) == YARD, 90)
	_check("the same door brings her back", back)
	_check("she arrives on the door's x again", absf(amanda.global_position.x - 240.0) < 0.5)
	_check("she arrives inside the yard", amanda.global_position.y > 8.0 and amanda.global_position.y < 18.0)
	_check("only one map is loaded after the return", holder.get_child_count() == 1)

	# A wall is not a door.
	amanda.global_position = Vector2(100, 40)
	await physics_frame
	await _hold(["move_up"], 60)
	_check("a wall does not swap the map", _map(holder) == YARD)
	_check("the wall still stops her", amanda.global_position.y > 8.0 and amanda.global_position.y < 13.0)

	print("")
	if _failed == 0:
		print("S4 walk: %d checks passed" % _passed)
		quit(0)
	else:
		print("S4 walk: %d passed, %d FAILED" % [_passed, _failed])
		quit(1)


func _map(holder: Node) -> String:
	if holder.get_child_count() == 0:
		return ""
	return holder.get_child(0).scene_file_path


func _hold(actions: Array, frames: int) -> void:
	for action in actions:
		Input.action_press(action)
	for i in frames:
		await physics_frame
	for action in actions:
		Input.action_release(action)
	await physics_frame
	await physics_frame


func _walk_until(actions: Array, until: Callable, max_frames: int) -> bool:
	for action in actions:
		Input.action_press(action)
	var reached := false
	for i in max_frames:
		await physics_frame
		if until.call():
			reached = true
			break
	for action in actions:
		Input.action_release(action)
	await physics_frame
	await physics_frame
	return reached


func _check(what: String, ok: bool) -> void:
	if ok:
		_passed += 1
		print("  ok   %s" % what)
	else:
		_failed += 1
		print("  FAIL %s" % what)
