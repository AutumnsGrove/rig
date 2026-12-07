extends Node2D

## Owns the maps and who is driven.
##
## Both maps stay resident, side by side and out of each other's way, and the
## camera sits over whichever one the player is in. That is what lets Seth keep
## standing — or keep working — in the yard while Amanda is in the shed: the
## yard does not stop existing when it leaves the frame.

const SHED := "res://scenes/shed.tscn"
const CAMERA_CENTRE := Vector2(160, 90)
const START := Vector2(160, 150)

## How close the two bodies have to be for F to hand over control.
@export var reach := 28.0

@onready var maps: Node2D = $Maps
@onready var amanda: CharacterBody2D = $Amanda
@onready var seth: CharacterBody2D = $Seth
@onready var camera: Camera2D = $Camera
@onready var shed_talk: Node = $ShedTalk

# The hatch and the telltale belong to different maps; this script is the only
# thing that knows both, which is why the wire is here and not in a scene.
@onready var hatch: Variant = $Maps/Yard/Hatch
@onready var telltale: Variant = $Maps/Shed/Telltale

var current_map: Node2D
var driver: CharacterBody2D
var _swapping := false


func _ready() -> void:
	current_map = map_named("res://scenes/yard.tscn")
	for map in maps.get_children():
		var door := map.get_node_or_null("Door") as Area2D
		if door != null:
			door.walked_through.connect(_on_door_walked_through)

	driver = amanda
	amanda.driven = true
	seth.driven = false
	amanda.global_position = current_map.global_position + START
	_follow_map()

	hatch.attach(seth)
	hatch.progressed.connect(telltale.show_progress)


func map_named(path: String) -> Node2D:
	for map in maps.get_children():
		if map.scene_file_path == path:
			return map
	return null


func _process(_delta: float) -> void:
	# The hatch lights its handle when the order is actually available, so
	# walking out of reach stops looking the same as standing in it.
	var available: bool = (
		not hatch.open
		and not hatch.working
		and driver == amanda
		and hatch.distance_from(amanda.global_position) <= hatch.reach
	)
	hatch.show_available(available)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("switch"):
		try_switch()
	elif event.is_action_pressed("interact"):
		try_dispatch()


## Hand control to the other body, if she is close enough to it. Returns
## whether the handover happened.
func try_switch() -> bool:
	var other := seth if driver == amanda else amanda
	if driver.global_position.distance_to(other.global_position) > reach:
		return false
	driver.driven = false
	driver = other
	driver.driven = true
	return true


## Amanda gives the order from beside the hatch. Seth is not driven to it; he
## is sent, and works whether or not anyone is watching.
func try_dispatch() -> bool:
	if driver != amanda:
		return false
	if hatch.distance_from(amanda.global_position) > hatch.reach:
		return false
	return hatch.dispatch()


func _on_door_walked_through(body: Node2D, target_map: String, arrival: Vector2) -> void:
	# Only the body the player is holding can carry the view through a door.
	if _swapping or body != driver:
		return
	var map := map_named(target_map)
	if map == null:
		push_error("S4: no map at %s" % target_map)
		return
	_swapping = true
	# Out of the physics callback before anything moves.
	call_deferred("_enter_map", map, arrival)


func _enter_map(map: Node2D, arrival: Vector2) -> void:
	current_map = map
	driver.global_position = map.global_position + arrival
	driver.velocity = Vector2.ZERO
	_follow_map()
	_swapping = false

	# She only has something to hear once the hatch is being worked on. The
	# conversation is a beat of the place, not a trigger on the door.
	if map.scene_file_path == SHED and (hatch.open or hatch.working):
		shed_talk.play()


func _follow_map() -> void:
	camera.global_position = current_map.global_position + CAMERA_CENTRE
