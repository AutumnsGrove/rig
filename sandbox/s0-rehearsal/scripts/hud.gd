extends CanvasLayer
## A readout, not a HUD. It says which body you are driving and what the switch
## would do, because the one thing this rehearsal proved is that a player cannot
## tell "nothing is moving" from "nothing is listening".
##
## In the real game this voice belongs to the suit (D27) and would be diegetic.
## Here it is a label on a rectangle, and it is allowed to stay ugly.

@onready var _state: Label = $State
@onready var _prompt: Label = $Prompt


func set_state(text: String) -> void:
	_state.text = text


func set_prompt(text: String) -> void:
	_prompt.text = text
