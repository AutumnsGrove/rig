extends "res://scripts/walker_3d.gd"
## Third person, wide (D64). Yaw turns the machine and the camera rides behind
## it on a spring arm, which pulls in rather than clipping through the hill.

@export var mouse_sensitivity: float = 0.0016
@export var arm_height: float = 2.6
@export var arm_length: float = 10.5
@export var arm_pitch: float = -0.16

@onready var arm: SpringArm3D = $SpringArm
@onready var camera: Camera3D = $SpringArm/Camera


func _ready() -> void:
	super()
	Input.mouse_mode = Input.MOUSE_MODE_CAPTURED


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
		return

	if event.is_action_pressed("jump"):
		queue_jump()
		return

	if not driven:
		return

	if event is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		rotate_y(-event.relative.x * mouse_sensitivity)
		arm.rotation.x = clampf(
			arm.rotation.x - event.relative.y * mouse_sensitivity,
			deg_to_rad(-70.0),
			deg_to_rad(15.0)
		)
