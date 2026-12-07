extends Node2D

## Owns which map is loaded and swaps it under whoever walks through a door.
##
## Both maps are preloaded, so a swap is an instantiate and a free: no load, no
## fade, no frames spent. The camera and the body live above the map and never
## move out of the scene, which is what makes the swap a step rather than a cut.

const YARD := "res://scenes/yard.tscn"
const SHED := "res://scenes/shed.tscn"
const MAPS := {
	YARD: preload("res://scenes/yard.tscn"),
	SHED: preload("res://scenes/shed.tscn"),
}

const START := Vector2(160, 150)

@onready var map_holder: Node2D = $MapHolder
@onready var amanda: CharacterBody2D = $Amanda

var _swapping := false


func _ready() -> void:
	_enter_map(YARD, START)


func _on_door_walked_through(target_map: String, arrival: Vector2) -> void:
	if _swapping:
		return
	_swapping = true
	# Out of the physics callback before anything is freed.
	call_deferred("_enter_map", target_map, arrival)


func _enter_map(path: String, at: Vector2) -> void:
	var scene: PackedScene = MAPS.get(path)
	if scene == null:
		push_error("S4: no map at %s" % path)
		_swapping = false
		return

	var old := map_holder.get_child(0) if map_holder.get_child_count() > 0 else null
	var map: Node2D = scene.instantiate()
	map_holder.add_child(map)

	var door := map.get_node_or_null("Door") as Area2D
	if door != null:
		door.walked_through.connect(_on_door_walked_through)

	if old != null:
		old.free()

	amanda.global_position = at
	amanda.velocity = Vector2.ZERO
	_swapping = false
