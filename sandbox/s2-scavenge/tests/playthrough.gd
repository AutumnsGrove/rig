extends SceneTree
## A headless playthrough of S2's loop. Not part of the game — there is no test
## framework here and this does not pretend to be one.
##
##   godot --headless --path . --script res://tests/playthrough.gd
##
## It drives the loop through main's own verbs (the same functions the E key and
## F key call), walks the terrain with real movement input, saves, throws the
## scene away, reloads it and checks the world came back. What it cannot see:
## pixels, the mouse, or whether any of it looks right. Those want a person at
## the keyboard.

const SAVE_PATH := "user://s2-save.json"

var _failures := 0


func _initialize() -> void:
	_run.call_deferred()


func _run() -> void:
	_wipe_save()

	var main := await _load_main()

	var tower: Node3D = main.get_node("Tower")
	var cart: CharacterBody3D = main.get_node("Cart")

	check("the tower has six slots", tower.total() == 6)
	check("the cart starts empty", cart.is_empty())
	check("six pieces in the field", get_nodes_in_group("parts").size() == 6)

	var heavy := 0
	for part in get_nodes_in_group("parts"):
		if part.get("needs_machine") == true:
			heavy += 1
	check("exactly one heavy assembly", heavy == 1)

	# Load three panels by hand. A person can drag that much.
	for i in [1, 2, 3]:
		await _fetch_to_cart(main, cart, "Plate%d" % i, i)
	check("three on the bed", cart.load.size() == 3)
	check("a person can drag three", cart.can_pull(main.player))
	check("the machine can drag anything", cart.can_pull(main.rig))

	main.player.global_position = cart.global_position + Vector3(0, 1.0, 2.2)
	await _frames(4)
	main._interact()
	check("she takes the tow", cart.towed_by == main.player)

	# A fourth panel makes it more than she can move.
	await _fetch_to_cart(main, cart, "Plate4", 4)
	check("four on the bed", cart.load.size() == 4)
	check("the tow let go when it got heavy", cart.towed_by == null)
	check("a person cannot drag four", not cart.can_pull(main.player))

	await _fetch_to_cart(main, cart, "Plate5", 5)
	check("the cart is full", cart.is_full())

	# Save with a full cart, and come back to it cold.
	var cart_where := cart.global_position
	main._save()
	main.queue_free()
	await _frames(5)

	main = await _load_main()
	tower = main.get_node("Tower")
	cart = main.get_node("Cart")
	check("the cart came back full", cart.load.size() == 5)
	check("the cart came back where it was", cart.global_position.distance_to(cart_where) < 1.0)
	check("nothing was delivered by loading", tower.done() == 0)

	# Seth, the tow, and the walk that has to work for any of this to matter.
	main.player.global_position = main.rig.global_position + Vector3(0, 0, 3.0)
	await _frames(4)
	main._switch()
	check("the rig is driven", main.driven == main.rig)

	main.rig.global_position = cart.global_position + Vector3(0, 0.6, 3.0)
	await _frames(4)
	main._interact()
	check("the machine takes the tow", cart.towed_by == main.rig)

	var cart_start := cart.global_position
	var first := await _walk_to(main, Vector3(13, 14.4, -86), 6.0)
	check("the machine can get round the wreck with a cart", first < 4.0)
	# Walk to the tower itself, not the edge of its reach: stopping on the
	# boundary made the unload pass or fail on a few centimetres of drift.
	var second := await _walk_to(main, tower.global_position + Vector3(0, 0, 3.4), 6.0)
	check("it can reach the tower with the cart", second < 4.0)
	check("the cart came with it", cart.global_position.distance_to(cart_start) > 8.0)

	# Stop walking and let it catch up, the way it does when you arrive.
	await _frames(90)
	print("      cart is %.1f m behind" % main.rig.global_position.distance_to(cart.global_position))
	check("the cart is close enough to hand over", main._cart_in_reach())

	main._interact()
	check("the whole haul went into the tower", tower.done() == 5)
	check("the cart is empty again", cart.is_empty())

	# The one piece nobody but Seth can carry.
	var section: Node3D = main.get_node("Section")
	main.rig.global_position = section.global_position + Vector3(0, 0.4, 2.4)
	await _frames(4)
	main._interact()
	check("the rig picked up the head", main.carried == section)

	main.rig.global_position = tower.global_position + Vector3(0, 1.6, 3.4)
	await _frames(4)
	main._interact()
	check("the head went on", tower.done() == 6)
	check("the tower is complete", tower.is_lit())

	var lens: MeshInstance3D = section.get_node("Lamp/Lens")
	check("the lens took a lit material", lens.material_override != null)
	check("the light shaft is showing", section.get_node("Lamp/Shaft").visible)

	await _frames(120)
	check("the lamp has energy", section.get_node("Lamp/Light").light_energy > 2.0)

	main._save()
	check("the save file exists", FileAccess.file_exists(SAVE_PATH))

	var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
	check("the save is readable", typeof(data) == TYPE_DICTIONARY)
	check("six deliveries saved", data["delivered"].size() == 6)
	check("the empty cart saved too", data["cart"]["load"].size() == 0)

	main.queue_free()
	await _frames(5)

	main = await _load_main()
	check("the tower came back complete", main.get_node("Tower").is_lit())
	check("delivered pieces are not in the field", get_nodes_in_group("parts").size() == 0)

	_wipe_save()

	print("")
	if _failures == 0:
		print("PASS  the loop closes: load, haul, deliver, light, save, reload")
	else:
		print("FAIL  %d checks" % _failures)

	quit(0 if _failures == 0 else 1)


## Pick a piece up where it lies and put it on the bed.
func _fetch_to_cart(main: Node3D, cart: Node3D, part_name: String, expected: int) -> void:
	var part: Node3D = main.get_node(part_name)

	main.player.global_position = part.global_position + Vector3(0, 1.0, 1.6)
	await _frames(4)
	main._interact()

	main.player.global_position = cart.global_position + Vector3(0, 1.0, 2.2)
	await _frames(4)
	main._interact()

	check("%s is on the cart" % part_name, cart.load.size() == expected)


## Walk with the real movement input for a few seconds and report the closest it
## got. This is the only way hand-authored terrain tells you it is wrong.
func _walk_to(main: Node3D, target: Vector3, seconds: float) -> float:
	var body: CharacterBody3D = main.driven
	var offset := target - body.global_position

	# The body's own facing is not what moves it — movement is measured against
	# where the camera points, so turn *that*. Setting rotation alone left this
	# helper walking the same compass direction whatever target it was given,
	# and it passed by being roughly in line.
	body.look_yaw = atan2(-offset.x, -offset.z)
	body.rotation.y = body.look_yaw

	Input.action_press("move_forward")

	var closest := INF
	for _i in int(seconds * 60.0):
		await physics_frame
		var flat := Vector2(body.global_position.x - target.x, body.global_position.z - target.z)
		closest = minf(closest, flat.length())

		# Stop walking on arrival rather than walking past and reporting the
		# best moment of the overshoot.
		if flat.length() < 1.0:
			break

	Input.action_release("move_forward")
	return closest


func _load_main() -> Node3D:
	var main := (load("res://scenes/main.tscn") as PackedScene).instantiate()
	root.add_child(main)
	await _frames(12)
	return main


func check(label: String, ok: bool) -> void:
	if ok:
		print("PASS  ", label)
	else:
		_failures += 1
		print("FAIL  ", label)


func _frames(count: int) -> void:
	for _i in count:
		await physics_frame


func _wipe_save() -> void:
	if FileAccess.file_exists(SAVE_PATH):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(SAVE_PATH))
