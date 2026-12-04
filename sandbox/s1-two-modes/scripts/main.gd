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

var driven: Walker


func _ready() -> void:
	driven = player
	player.wake()
	rig.park(true)
	player.get_node("Head/Camera").make_current()
	hud.track(player)


func _process(_delta: float) -> void:
	hud.set_state("IN THE RIG" if driven == rig else "ON FOOT")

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

		player.park(false)
		driven = rig
		rig.wake()
		rig.get_node("SpringArm/Camera").make_current()
	else:
		player.global_position = rig.global_position + rig.global_transform.basis.x * step_out
		rig.park(true)
		driven = player
		player.wake()
		player.get_node("Head/Camera").make_current()

	hud.track(driven)
