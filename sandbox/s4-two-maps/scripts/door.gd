extends Area2D

## A door is a walk (D98): the trigger is the threshold itself, so stepping
## through it is the whole interaction. Anyone can use one.
##
## The arrival point is authored in the *target* map's coordinates, just past
## the matching threshold, so a body comes out where it went in, relative to
## the door, rather than at a spawn point.

signal walked_through(target_map: String, arrival: Vector2)

@export_file("*.tscn") var target_map: String
@export var arrival: Vector2


func _ready() -> void:
	body_entered.connect(_on_body_entered)


func _on_body_entered(_body: Node2D) -> void:
	walked_through.emit(target_map, arrival)
