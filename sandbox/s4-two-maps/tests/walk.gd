extends SceneTree

## A headless walk of S4: the viewport shows exactly one map, both maps stay
## resident, a doorway is a walk between maps, the second body is a different
## size and speed, and sending him to the hatch happens without her watching.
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
	var seth: CharacterBody2D = main.get_node("Seth")
	var camera: Camera2D = main.get_node("Camera")
	var maps: Node2D = main.get_node("Maps")
	var hatch: Variant = main.get_node("Maps/Yard/Hatch")
	var telltale: Variant = main.get_node("Maps/Shed/Telltale")
	var dialogue: Variant = main.get_node("Dialogue")

	_check("both maps are resident", maps.get_child_count() == 2)
	_check("the yard is the current map", main.current_map.scene_file_path == YARD)
	_check("amanda starts in the yard", amanda.global_position.is_equal_approx(Vector2(160, 150)))
	_check("seth stands by the hatch", seth.global_position.is_equal_approx(Vector2(120, 110)))
	_check("the view is the whole yard", camera.get_screen_center_position().is_equal_approx(Vector2(160, 90)))

	# Amanda walks; Seth does not.
	var start := amanda.global_position
	await _hold(["move_right"], 20)
	var walked := amanda.global_position - start
	_check("walking right moves amanda right", walked.x > 15.0 and walked.x < 30.0)
	_check("walking right does not drift her vertically", absf(walked.y) < 1.0)
	_check("seth stays put while she walks", seth.global_position.is_equal_approx(Vector2(120, 110)))

	# The top wall stops her, and she slides along it.
	amanda.global_position = Vector2(160, 30)
	await physics_frame
	await _hold(["move_up"], 60)
	_check("the wall stops her", amanda.global_position.y > 8.0 and amanda.global_position.y < 13.0)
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
	var through := await _walk_until(["move_up"], func() -> bool: return main.current_map.scene_file_path == SHED, 90)
	_check("the doorway leads to the shed", through)
	_check("she arrives on the door's x", absf(amanda.global_position.x - 600.0) < 0.5)
	_check("she arrives inside the shed", amanda.global_position.y > 150.0 and amanda.global_position.y < 172.0)
	_check("the view moves to the shed", camera.get_screen_center_position().is_equal_approx(Vector2(520, 90)))
	_check("seth is still standing in the yard", seth.global_position.is_equal_approx(Vector2(120, 110)))

	# The bench in the shed is solid, so the map swapped underneath her.
	amanda.global_position = Vector2(420, 90)
	await physics_frame
	await _hold(["move_up"], 40)
	_check("the shed's furniture is solid", amanda.global_position.y > 54.0 and amanda.global_position.y < 62.0)

	# The one piece of real art: a 16 x 24 person, solid, at game scale.
	var person: Node2D = main.get_node("Maps/Shed/ShedPerson")
	var sprite: Sprite2D = person.get_node("Sprite")
	_check("the shed has a person", sprite.texture.get_size() == Vector2(16, 24))
	amanda.global_position = Vector2(500, 150)
	await physics_frame
	await _hold(["move_up"], 40)
	_check("the person is solid", amanda.global_position.y > 132.0 and amanda.global_position.y < 142.0)

	# And the same door brings her back to the yard, on the same x.
	amanda.global_position = Vector2(600, 160)
	await physics_frame
	var back := await _walk_until(["move_down"], func() -> bool: return main.current_map.scene_file_path == YARD, 90)
	_check("the same door brings her back", back)
	_check("she arrives on the door's x again", absf(amanda.global_position.x - 240.0) < 0.5)
	_check("the view moves back to the yard", camera.get_screen_center_position().is_equal_approx(Vector2(160, 90)))

	# A wall is not a door.
	amanda.global_position = Vector2(100, 40)
	await physics_frame
	await _hold(["move_up"], 60)
	_check("a wall does not swap the map", main.current_map.scene_file_path == YARD)
	_check("the wall still stops her", amanda.global_position.y > 8.0 and amanda.global_position.y < 13.0)

	# The order needs her beside the hatch, and the handle says whether it is.
	var handle: ColorRect = hatch.get_node("Handle")
	amanda.global_position = Vector2(100, 40)
	await physics_frame
	await process_frame
	await process_frame
	_check("the handle is cold out of reach", handle.color.r < 0.8)
	await _press_interact()
	_check("the order needs her at the hatch", not hatch.working and not hatch.open)

	# Beside it — where a player would stand, not on top of its centre — E
	# sends Seth rather than moving him herself.
	amanda.global_position = Vector2(94, 120)
	await physics_frame
	await process_frame
	await process_frame
	_check("the handle lights within reach", handle.color.r > 0.8)
	await _press_interact()
	_check("E sends seth to the hatch", hatch.working)
	var seth_start := seth.global_position
	await _wait(10)
	_check("seth walks there himself", seth.global_position.x < seth_start.x)

	# The job finishes whether or not she is watching.
	await _wait(280)
	_check("seth reaches the hatch and works", seth.working)
	_check("seth stands beside the hatch", absf(seth.global_position.x - 96.0) < 2.0)
	_check("the hatch opens on its own", hatch.open and is_equal_approx(hatch.progress, 1.0))

	# From inside the shed he is out of frame, and the light under the door says
	# what happened.
	amanda.global_position = Vector2(240, 40)
	await physics_frame
	await _walk_until(["move_up"], func() -> bool: return main.current_map.scene_file_path == SHED, 90)
	var view_left := camera.get_screen_center_position().x - 160.0
	_check("seth works out of frame", seth.global_position.x < view_left)
	_check("the shed's telltale is lit", telltale.visible and telltale.size.x > 15.0)

	# The conversation: from the manifest, subtitled, and interruptible.
	var started := await _wait_until(func() -> bool: return dialogue.history.has("shed-01"), 2.0)
	_check("the shed starts the conversation", started)
	_check("the subtitle is on screen", dialogue.subtitles.visible)
	_check("her line names her", dialogue.speaker_label.text == "AMANDA")
	_check("her audio is the treated dry take", dialogue.current_file.ends_with("shed-01.norm.wav"))

	var answered := await _wait_until(func() -> bool: return dialogue.history.has("shed-02"), 3.5)
	_check("seth answers", answered)
	_check("the subtitle names seth", dialogue.speaker_label.text == "SETH")
	_check("his audio is the machine take", dialogue.current_file.ends_with("shed-02.machine.wav"))
	_check("the text is the manifest's", dialogue.line_label.text == dialogue.lines["shed-02"]["text"])

	var cut := await _wait_until(func() -> bool: return dialogue.cut_short.has("shed-03"), 8.0)
	_check("seth cuts her off mid-line", cut)
	_check("her player was stopped, not queued", not dialogue.amanda.playing)
	_check("his line has the subtitle", dialogue.current_id == "shed-04")

	var finished := await _wait_until(func() -> bool: return dialogue.history.has("shed-05"), 4.0)
	_check("the beat runs to the end", finished)
	_check("it played in order", dialogue.history == ["shed-01", "shed-02", "shed-03", "shed-04", "shed-05"])
	var cleared := await _wait_until(func() -> bool: return not dialogue.subtitles.visible, 4.0)
	_check("the subtitle clears when it is over", cleared)

	# Going back out does not undo it.
	amanda.global_position = Vector2(600, 160)
	await physics_frame
	await _walk_until(["move_down"], func() -> bool: return main.current_map.scene_file_path == YARD, 90)
	_check("the hatch is still open when she returns", hatch.open)

	# F hands control over, but only within reach.
	amanda.global_position = Vector2(110, 118)
	await physics_frame
	await _press_switch()
	_check("F hands control to seth", seth.driven and not amanda.driven)

	# Seth is heavier: 20 frames at 48 px/s is about 16 px.
	seth.global_position = Vector2(160, 90)
	await physics_frame
	start = seth.global_position
	await _hold(["move_right"], 20)
	walked = seth.global_position - start
	_check("seth walks slower than amanda", walked.x > 10.0 and walked.x < 19.0)
	_check("amanda stands still while seth walks", amanda.global_position.is_equal_approx(Vector2(110, 118)))

	# Out of reach, the switch refuses.
	amanda.global_position = Vector2(40, 160)
	await physics_frame
	await _press_switch()
	_check("the switch refuses out of reach", seth.driven and not amanda.driven)

	# Seth is 20 px wide and the doorway is 16: he cannot follow her through.
	seth.global_position = Vector2(240, 60)
	await physics_frame
	await _hold(["move_up"], 90)
	_check("seth cannot fit through the doorway", main.current_map.scene_file_path == YARD)
	_check("the doorway stops him", seth.global_position.y > 13.0 and seth.global_position.y < 18.0)

	print("")
	if _failed == 0:
		print("S4 walk: %d checks passed" % _passed)
		quit(0)
	else:
		print("S4 walk: %d passed, %d FAILED" % [_passed, _failed])
		quit(1)


func _press_switch() -> void:
	await _press_action("switch")


func _press_interact() -> void:
	await _press_action("interact")


func _press_action(action: String) -> void:
	var event := InputEventAction.new()
	event.action = action
	event.pressed = true
	Input.parse_input_event(event)
	await process_frame
	await process_frame


func _wait(frames: int) -> void:
	for i in frames:
		await physics_frame


func _wait_until(until: Callable, max_seconds: float) -> bool:
	var deadline := Time.get_ticks_msec() + int(max_seconds * 1000.0)
	while Time.get_ticks_msec() < deadline:
		await process_frame
		if until.call():
			return true
	return false


func _hold(actions: Array, frames: int) -> void:
	for action in actions:
		Input.action_press(action)
	await _wait(frames)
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
