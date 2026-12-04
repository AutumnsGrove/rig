extends SceneTree
## A headless playthrough of S2's loop. Not part of the game — there is no test
## framework here and this does not pretend to be one.
##
##   godot --headless --path . --script res://tests/playthrough.gd
##
## It drives the loop through main's own verbs (the same functions the E key and
## F key call), then saves, throws the scene away, reloads it and checks the
## world came back. What it cannot see: pixels, the mouse, or whether any of it
## looks right. Those want a person at the keyboard.

const SAVE_PATH := "user://s2-save.json"

var _failures := 0


func _initialize() -> void:
	_run.call_deferred()


func _run() -> void:
	_wipe_save()

	var main := (load("res://scenes/main.tscn") as PackedScene).instantiate()
	root.add_child(main)
	await _frames(10)

	var tower: Node3D = main.get_node("Tower")
	check("the tower has six slots", tower.total() == 6)

	var parts := get_nodes_in_group("parts")
	check("six pieces in the field", parts.size() == 6)

	var heavy := 0
	for part in parts:
		if part.get("needs_machine") == true:
			heavy += 1
	check("exactly one heavy assembly", heavy == 1)

	# Five plates, carried one at a time, delivered one at a time.
	for i in range(1, 6):
		var plate: Node3D = main.get_node("Plate%d" % i)
		main.player.global_position = plate.global_position + Vector3(0, 1.0, 1.6)
		await _frames(3)
		main._interact()
		check("picked up plate %d" % i, main.carried == plate)

		main.player.global_position = tower.global_position + Vector3(0, 1.6, 3.4)
		await _frames(3)
		main._interact()
		check("delivered plate %d" % i, tower.done() == i)
		check("plate %d left the salvage group" % i, not plate.is_in_group("parts"))

	check("five of six is not lit", not tower.is_lit())

	# Geometry, walked rather than assumed: a body standing on the open side of
	# the wreck can reach the tower without falling off the plateau.
	main.player.global_position = Vector3(10, 16.0, -79.5)
	await _frames(20)
	var arrived := await _walk_to(main, tower.global_position + Vector3(0, 0, 3.2), 6.0)
	check("a body can walk from the field to the tower", arrived < 5.0)
	check("the walk stayed on the plateau", main.player.global_position.y > 13.8)

	# The rig, and the one piece only it can carry.
	main.player.global_position = main.rig.global_position + Vector3(0, 0, 3.0)
	await _frames(3)
	main._switch()
	check("the rig is driven", main.driven == main.rig)

	var section: Node3D = main.get_node("Section")
	main.rig.global_position = section.global_position + Vector3(0, 0.4, 2.4)
	await _frames(3)
	main._interact()
	check("the rig picked up the head", main.carried == section)

	main.rig.global_position = tower.global_position + Vector3(0, 1.6, 3.4)
	await _frames(3)
	main._interact()
	check("the head went on", tower.done() == 6)
	check("the tower is complete", tower.is_lit())

	var lens: MeshInstance3D = section.get_node("Lamp/Lens")
	var shaft: MeshInstance3D = section.get_node("Lamp/Shaft")
	var light: OmniLight3D = section.get_node("Lamp/Light")
	check("the lens took a lit material", lens.material_override != null)
	check("the light shaft is showing", shaft.visible)

	await _frames(120)
	check("the lamp has energy", light.light_energy > 2.0)

	# Save, then come back to it cold.
	main._save()
	check("the save file exists", FileAccess.file_exists(SAVE_PATH))

	var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
	check("the save is readable", typeof(data) == TYPE_DICTIONARY)
	check("six deliveries saved", data["delivered"].size() == 6)
	check("the driven body was saved", data["driven"] == "rig")

	var saved_rig_z: float = data["rig"][2]

	main.queue_free()
	await _frames(5)

	var again := (load("res://scenes/main.tscn") as PackedScene).instantiate()
	root.add_child(again)
	await _frames(12)

	var tower_again: Node3D = again.get_node("Tower")
	check("the tower came back complete", tower_again.done() == 6)
	check("the tower came back lit", tower_again.is_lit())
	check("delivered pieces are not in the field", get_nodes_in_group("parts").size() == 0)
	check("the rig is driven again", again.driven == again.rig)
	check("the rig is where it was", absf(again.rig.global_position.z - saved_rig_z) < 1.0)

	_wipe_save()

	print("")
	if _failures == 0:
		print("PASS  the loop closes: gather, deliver, light, save, reload")
	else:
		print("FAIL  %d checks" % _failures)

	quit(0 if _failures == 0 else 1)


func check(label: String, ok: bool) -> void:
	if ok:
		print("PASS  ", label)
	else:
		_failures += 1
		print("FAIL  ", label)


## Walk with the real movement input for a few seconds and report how close it
## got. This is the only way hand-authored terrain tells you it is wrong.
func _walk_to(main: Node3D, target: Vector3, seconds: float) -> float:
	var body: CharacterBody3D = main.driven
	var offset := target - body.global_position
	body.rotation.y = atan2(-offset.x, -offset.z)

	Input.action_press("move_forward")

	# The closest approach, not the finishing point: a body that walks freely
	# runs straight past the target and would look like a failure.
	var closest := INF
	for _i in int(seconds * 60.0):
		await physics_frame
		var flat := Vector2(body.global_position.x - target.x, body.global_position.z - target.z)
		closest = minf(closest, flat.length())

	Input.action_release("move_forward")
	print("      walked to within %.1f m" % closest)
	return closest


func _frames(count: int) -> void:
	for _i in count:
		await physics_frame


func _wipe_save() -> void:
	if FileAccess.file_exists(SAVE_PATH):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(SAVE_PATH))
