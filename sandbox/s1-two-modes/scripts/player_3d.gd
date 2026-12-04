extends CharacterBody3D
## First person on foot. Grey box world, but these numbers are the body's, and
## they are the ones a suit will have to feel different from.

@export var speed: float = 4.5
@export var jump_velocity: float = 4.5
@export var gravity: float = 18.0
@export var mouse_sensitivity: float = 0.0022

@onready var head: Node3D = $Head
@onready var camera: Camera3D = $Head/Camera

## A jump is a verb, so it arrives as an event and is consumed on the next
## physics tick. Polling `is_action_just_pressed` reads more natural and is
## untestable: an injected press never produces an edge (the S0 lesson).
var _jump_queued := false


func _ready() -> void:
	capture_mouse()


func capture_mouse() -> void:
	Input.mouse_mode = Input.MOUSE_MODE_CAPTURED


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
		return

	if event.is_action_pressed("jump"):
		_jump_queued = true
		return

	if event is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		# Yaw on the body, pitch on the head, so looking up never rolls.
		rotate_y(-event.relative.x * mouse_sensitivity)
		head.rotation.x = clampf(
			head.rotation.x - event.relative.y * mouse_sensitivity,
			deg_to_rad(-85.0),
			deg_to_rad(85.0)
		)


func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y -= gravity * delta

	if _jump_queued and is_on_floor():
		velocity.y = jump_velocity
	_jump_queued = false

	# "Forward" is -Z in Godot, and get_vector's y is negative for the forward
	# action, so this lands on the right axis without a sign to remember.
	var input := Input.get_vector("move_left", "move_right", "move_forward", "move_back")
	var direction := (transform.basis * Vector3(input.x, 0.0, input.y)).normalized()

	velocity.x = direction.x * speed
	velocity.z = direction.z * speed

	move_and_slide()
