extends CanvasLayer
## A readout for the person testing, not for the player. It says where the body
## is standing, in metres, because judging distance by eye on a grey box is
## guesswork and the whole point of this sandbox is judging distance.
##
## This one is allowed to be uglier than the game will ever be.

@onready var _state: Label = $State
@onready var _prompt: Label = $Prompt
@onready var _coords: Label = $Coords

var _target: Node3D


func set_state(text: String) -> void:
	_state.text = text


func set_prompt(text: String) -> void:
	_prompt.text = text


func track(node: Node3D) -> void:
	_target = node


func _process(_delta: float) -> void:
	if _target == null:
		return

	var at := _target.global_position
	_coords.text = "x %6.1f    y %6.1f    z %7.1f" % [at.x, at.y, at.z]
