extends CharacterBody2D

## A greybox body, walking — either by hand or on an errand.
##
## Everything that makes Amanda Amanda and Seth Seth lives in their scenes:
## speed, collision size and the rectangles that draw them. This script only
## knows how to read input, move to a point, and say whether it is working, so
## the two bodies cannot drift apart in code.

## Pixels per second. Deliberately a scene number, not a constant.
@export var speed: float = 72.0

## The node that sits toward the direction of travel, so facing reads from
## above without animation. Optional.
@export var head: NodePath

## Only the body the player is holding reads input. Set by main.gd.
var driven := true

## Standing at a sent destination, doing the thing it was sent for.
var working := false

var facing := Vector2.DOWN

var _destination := Vector2.ZERO
var _walking := false

@onready var _head := get_node_or_null(head) as Node2D


func _ready() -> void:
	_point_head_at(facing)


## Walk to a point without being driven. Used for a dispatch.
func send_to(point: Vector2) -> void:
	_destination = point
	_walking = true
	working = false


func _physics_process(_delta: float) -> void:
	if driven:
		_walking = false
		working = false
		_drive()
		return

	if _walking:
		_errand()
		return

	velocity = Vector2.ZERO


func _drive() -> void:
	var input := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	velocity = input * speed
	move_and_slide()

	if input.length() > 0.2:
		facing = input.normalized()
		_point_head_at(facing)


func _errand() -> void:
	var to := _destination - global_position
	if to.length() <= 1.0:
		velocity = Vector2.ZERO
		_walking = false
		working = true
		return

	facing = to.normalized()
	_point_head_at(facing)
	velocity = facing * speed
	move_and_slide()


func _point_head_at(direction: Vector2) -> void:
	if _head == null:
		return
	# The head sits toward the direction of travel, so facing reads from above
	# without animation. Rounded, because a half-pixel head is a smeared head.
	_head.position = (direction * 4.0).round()
