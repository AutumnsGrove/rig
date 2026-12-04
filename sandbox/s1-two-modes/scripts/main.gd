extends Node3D
## The scene's owner. For now it only hands the readout its subject; the switch
## lands here next, the way it did in S0.

@onready var player: Node3D = $Player
@onready var hud: CanvasLayer = $Hud


func _ready() -> void:
	hud.track(player)
