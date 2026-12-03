extends Node2D
## Owns the switch. The two bodies never learn about each other; this does.

const Walker := preload("res://scripts/walker.gd")

@export var reach: float = 72.0

@onready var player: Walker = $Player
@onready var rig: Walker = $Rig

var driven: Walker


func _ready() -> void:
	driven = player
	player.wake()
	rig.park(true)
	player.get_node("Camera").make_current()


func _process(_delta: float) -> void:
	if Input.is_action_just_pressed("switch"):
		_switch()


func _switch() -> void:
	if driven == player:
		# Entering: only within reach, otherwise the verb does nothing.
		if player.global_position.distance_to(rig.global_position) > reach:
			return
		player.park(false)
		driven = rig
		rig.wake()
	else:
		# Stepping out: the body appears beside the machine, not inside it.
		player.global_position = rig.global_position + Vector2(-46, 0)
		rig.park(true)
		driven = player
		player.wake()

	driven.get_node("Camera").make_current()
