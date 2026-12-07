extends CharacterBody2D

## A greybox body, walking.
##
## Everything that makes Amanda Amanda and Seth Seth lives in their scenes:
## speed, collision size and the rectangles that draw them. This script only
## knows how to read input and move, so the two bodies cannot drift apart in
## code.

## Pixels per second. Deliberately a scene number, not a constant.
@export var speed: float = 72.0

## The node that sits toward the direction of travel, so facing reads from
## above without animation. Optional.
@export var head: NodePath

## Only the body the player is holding reads input. Set by main.gd.
var driven := true

var facing := Vector2.DOWN

@onready var _head := get_node_or_null(head) as Node2D


func _ready() -> void:
	_point_head_at(facing)


func _physics_process(_delta: float) -> void:
	if not driven:
		velocity = Vector2.ZERO
		return

	var input := Input.get_vector("move_left", "move_right", "move_up", "move_down")
	velocity = input * speed
	move_and_slide()

	if input.length() > 0.2:
		facing = input.normalized()
		_point_head_at(facing)


func _point_head_at(direction: Vector2) -> void:
	if _head == null:
		return
	# The head sits toward the direction of travel, so facing reads from above
	# without animation. Rounded, because a half-pixel head is a smeared head.
	_head.position = (direction * 4.0).round()
