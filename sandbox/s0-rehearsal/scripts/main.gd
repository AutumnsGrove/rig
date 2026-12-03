extends Node2D
## Owns the switch. The two bodies never learn about each other; this does.

const Walker := preload("res://scripts/walker.gd")

## Wide enough to cover standing beside the rig or under its shoulder; a parked
## machine is not solid, so a body can end up a little further off than it looks.
@export var reach: float = 110.0

@onready var player: Walker = $Player
@onready var rig: Walker = $Rig

var driven: Walker


func _ready() -> void:
	driven = player
	player.wake()
	rig.park(true)
	player.get_node("Camera").make_current()


## A verb, not a state: it is an event, so it is read once from the event queue
## rather than polled. Polling `just_pressed` also depends on the exact frame the
## press lands on, which makes it the one thing a test harness cannot deliver
## reliably.
func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("switch"):
		_switch()
		get_viewport().set_input_as_handled()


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
