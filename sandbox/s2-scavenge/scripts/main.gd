extends Node3D
## Owns the switch, the reach check and what Amanda and Seth are holding.

const Walker := preload("res://scripts/walker_3d.gd")

## How close the body has to be to climb in.
@export var reach: float = 7.0
## How close to a piece of salvage to get your hands on it. Arms are shorter
## than a machine's.
@export var take_reach: float = 3.2
## Where she reappears when she steps out, in metres to the machine's left.
@export var step_out: float = 2.8
## How long the view takes to travel between the two cameras.
@export var transfer_seconds: float = 0.55

## How close to the tower counts as handing a piece over to it.
@export var build_reach: float = 5.0

const SAVE_PATH := "user://s2-save.json"

@onready var player: Walker = $Player
@onready var rig: Walker = $Rig
@onready var hud: CanvasLayer = $Hud
@onready var tower: StaticBody3D = $Tower

var driven: Walker
var carried: Node3D = null

var _transferring := false


func _ready() -> void:
	driven = player
	player.wake()
	rig.park(true)
	player.use_view()
	hud.track(player)
	_restore()


func _process(_delta: float) -> void:
	hud.set_state(
		_name_of(driven)
		+ ("   carrying" if carried != null else "")
		+ "   tower %d/%d" % [tower.done(), tower.total()]
	)

	var bits: PackedStringArray = []

	if driven == rig:
		bits.append("F   step out")
	elif player.global_position.distance_to(rig.global_position) <= reach:
		bits.append("F   step in")

	if carried != null:
		if _tower_in_reach() and tower.can_take(carried):
			bits.append("E   deliver")
		else:
			bits.append("E   put down")
	else:
		var part := _nearest_part()
		if part != null:
			if part.needs_machine and driven != rig:
				bits.append("too heavy for Amanda — Seth could lift it")
			else:
				bits.append("E   pick up")

	hud.set_prompt("     ".join(bits))


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("switch"):
		_switch()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("interact"):
		_interact()
		get_viewport().set_input_as_handled()
	elif event.is_action_pressed("save"):
		_save()
		print("saved ", SAVE_PATH)
	elif event.is_action_pressed("load"):
		_restore()
		print("loaded ", SAVE_PATH)
	elif event.is_action_pressed("wipe"):
		_wipe()
		get_tree().reload_current_scene()


func _tower_in_reach() -> bool:
	return driven.global_position.distance_to(tower.global_position) <= build_reach


func _name_of(who: Walker) -> String:
	return "SETH" if who == rig else "AMANDA"


## The handle that is being driven, and the arm's length it has.
func _can_reach(part: Node3D) -> bool:
	return driven.global_position.distance_to(part.global_position) <= take_reach


func _nearest_part() -> Node3D:
	var best: Node3D = null
	var best_distance := INF

	for node in get_tree().get_nodes_in_group("parts"):
		var part := node as Node3D
		if part == null:
			continue
		var distance := driven.global_position.distance_to(part.global_position)
		if distance <= take_reach and distance < best_distance:
			best = part
			best_distance = distance

	return best


func _interact() -> void:
	if carried != null:
		if _tower_in_reach() and tower.deliver(carried):
			carried = null
			driven.carrying = false
			_save()
		else:
			_drop()
		return

	var part := _nearest_part()
	if part == null:
		return
	if part.needs_machine and driven != rig:
		return

	carried = part
	part.take(driven.hands)
	driven.carrying = true


func _drop() -> void:
	if carried == null:
		return

	carried.drop(self)
	carried = null
	driven.carrying = false


func _switch() -> void:
	# Nobody climbs into a machine holding a beam.
	_drop()

	if driven == player:
		if player.global_position.distance_to(rig.global_position) > reach:
			return

		var eye := player.active_camera()
		player.park(false)
		driven = rig
		rig.wake()
		carry_view(eye, rig.active_camera())
	else:
		var eye := rig.active_camera()
		player.global_position = rig.global_position + rig.global_transform.basis.x * step_out
		rig.park(true)
		driven = player
		player.wake()
		carry_view(eye, player.active_camera())

	hud.track(driven)


## A third camera flies from where the view is to where it is going, then hands
## over and deletes itself. The cut is what made the switch feel like a menu.
func carry_view(from: Camera3D, to: Camera3D) -> void:
	if _transferring:
		return

	_transferring = true

	var flying := Camera3D.new()
	flying.fov = from.fov
	add_child(flying)
	flying.global_transform = from.global_transform
	flying.current = true

	var start := from.global_transform
	var from_fov := from.fov

	# Re-read the destination every tick rather than tweening to a frozen
	# transform: if she is already walking, the view should land on her eyes
	# rather than where her eyes were when she pressed the key.
	var tween := create_tween()
	tween.tween_method(func(w: float) -> void:
		flying.global_transform = start.interpolate_with(to.global_transform, w)
		flying.fov = lerpf(from_fov, to.fov, w)
	, 0.0, 1.0, transfer_seconds).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_IN_OUT)
	tween.tween_callback(func() -> void:
		to.current = true
		flying.queue_free()
		_transferring = false
	)


## Save and load (D67). One JSON file in the user directory: which slot each
## delivered piece reached, who is being driven, and where both bodies stand.
## The last two are exactly what `game get` cannot read, which is half the
## reason this exists.

func _notification(what: int) -> void:
	if what == NOTIFICATION_WM_CLOSE_REQUEST:
		_save()


## A sandbox needs a way back to an empty tower without finding a file in a
## hidden directory. F10 throws the save away and reloads the scene.
func _wipe() -> void:
	if FileAccess.file_exists(SAVE_PATH):
		DirAccess.remove_absolute(ProjectSettings.globalize_path(SAVE_PATH))
	print("save wiped")


func _save() -> void:
	var data := {
		"version": 1,
		"delivered": tower.filled,
		"driven": "rig" if driven == rig else "player",
		"player": _pose_of(player),
		"rig": _pose_of(rig),
	}

	var file := FileAccess.open(SAVE_PATH, FileAccess.WRITE)
	if file == null:
		push_warning("could not write %s" % SAVE_PATH)
		return

	file.store_string(JSON.stringify(data, "\t"))
	file.close()


func _restore() -> bool:
	if not FileAccess.file_exists(SAVE_PATH):
		return false

	var data: Variant = JSON.parse_string(FileAccess.get_file_as_string(SAVE_PATH))
	if typeof(data) != TYPE_DICTIONARY:
		push_warning("save at %s is not a dictionary" % SAVE_PATH)
		return false

	tower.restore(data.get("delivered", {}), self)
	_place(player, data.get("player", []))
	_place(rig, data.get("rig", []))

	if data.get("driven", "player") == "rig":
		player.park(false)
		rig.wake()
		driven = rig
		hud.track(rig)

	return true


func _pose_of(body: Node3D) -> Array:
	var at := body.global_position
	return [at.x, at.y, at.z, body.rotation.y]


func _place(body: Node3D, pose: Array) -> void:
	if pose.size() != 4:
		return

	body.global_position = Vector3(pose[0], pose[1], pose[2])
	body.rotation.y = pose[3]
