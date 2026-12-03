extends Node2D
## The lamp on the far side. It knows nothing about gates; something tells it.

func light() -> void:
	$Light.visible = true
