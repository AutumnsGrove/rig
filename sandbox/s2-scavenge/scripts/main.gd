extends Node3D
## Owns the switch. Two bodies, one person, and neither body knows the other
## exists — same shape as S0, with more headroom.

const Walker := preload("res://scripts/walker_3d.gd")

## How close the body has to be to climb in. The rig is three and a half metres
## tall, so "at" it means within a few metres of that much steel.
@export var reach: float = 7.0
## Where she reappears when she steps out, in metres to the machine's left.
@export var step_out: float = 2.8

@onready var player: Walker = $Player
@onready var rig: Walker = $Rig
@onready var hud: CanvasLayer = $Hud

## How long the view takes to travel between the two cameras, in seconds. The
## body appears or disappears at once; it is the view that has to catch up,
## because that is the half of the switch a player actually watches.
@export var transfer_seconds: float = 0.55

var driven: Walker
var _transferring := false


func _ready() -> void:
	driven = player
	player.wake()
	rig.park(true)
	player.use_view()
	hud.track(player)


func _process(_delta: float) -> void:
	# Working names, not canon (D70): Amanda on foot, Seth in the machine.
	hud.set_state("SETH" if driven == rig else "AMANDA")

	if driven == rig:
		hud.set_prompt("F   step out")
	elif player.global_position.distance_to(rig.global_position) <= reach:
		hud.set_prompt("F   step in")
	else:
		hud.set_prompt("")


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("switch"):
		_switch()
		get_viewport().set_input_as_handled()


func _switch() -> void:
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
