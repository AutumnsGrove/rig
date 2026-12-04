extends CharacterBody3D
## Anything you can drive: gravity, walking, sprinting, jumping, and two ways of
## looking at it.
##
## Since D68 both bodies can be seen from either view, the camera stopped being
## what distinguishes them — so this is now the only movement script, and the
## difference between a person and a machine is entirely numbers and shapes:
## speed, jump, height, how steep a hill it can hold, and whether it starts
## looking through its own eyes.
##
## Third person is an orbit, not a leash. The mouse moves `look_yaw`, which is
## where the camera wants to be, and the body only turns to face where it is
## walking. Stand still and the camera goes wherever you point it — round the
## front of her if you like — and walking forward puts it behind you again
## because that is where forward is. First person is the old rule: the mouse is
## the neck, so the body turns with it.

@export var speed: float = 4.5
@export var jump_velocity: float = 4.5
@export var gravity: float = 18.0

## Held sprint multiplies the walk. Person 1.7, rig 1.35.
@export var sprint_multiplier: float = 1.0

## The steepest slope this body can stand on. Anything steeper is a wall to it,
## which is the mechanism behind "the terrain decides" (D11).
@export var max_floor_angle_deg: float = 45.0

## What carrying a piece of salvage costs. Hands-only means one thing at a time
## (D65), and the cost is being slower with it.
@export var carry_slowdown: float = 0.65

## Which way it looks when it is first driven. The body starts in its own eyes,
## the rig starts wide (D64) — but either can be toggled (D68).
@export var starts_in_first_person: bool = true
@export var mouse_sensitivity: float = 0.0022

## Whether this body can haul a cart that a person cannot. It is a property of
## the machine rather than a rule in the cart, so the scene still decides.
@export var hauls: bool = false

## How fast the body swings round to face where it is walking in third person.
## First person has no use for it — there the mouse turns the body directly.
@export var turn_rate: float = 9.0

## How the body handles being looked out of. A machine hides all of itself,
## because the view would otherwise be the inside of a box (D68).
@export var hide_body_in_first_person: bool = false

## Parts to hide from the eye in first person, by name under Shell. A person hides
## her head and her neck — the neck sits five centimetres under the eye and fills
## the bottom of the frame — and keeps her chest, arms and legs, which is what
## looking down should show. Hidden parts still cast a shadow.
@export var hidden_in_first_person: PackedStringArray = PackedStringArray(["Head"])

@export var arm_height: float = 1.2
@export var arm_length: float = 4.5
@export var arm_pitch: float = -0.12

var driven := false
var first_person := true
var carrying := false

## Where the camera is pointing, in radians about Y. In first person this is the
## body's own facing; in third person it is the orbit and the body is free.
var look_yaw := 0.0

@onready var head: Node3D = $Head
@onready var arm: SpringArm3D = $SpringArm
@onready var eye: Camera3D = $Head/Camera
@onready var chase: Camera3D = $SpringArm/Camera
@onready var shell: Node3D = get_node_or_null("Shell")
@onready var hands: Node3D = $Hands

var _jump_queued := false


func _ready() -> void:
	floor_max_angle = deg_to_rad(max_floor_angle_deg)
	arm.position.y = arm_height
	arm.spring_length = arm_length
	arm.rotation.x = arm_pitch
	first_person = starts_in_first_person
	look_yaw = rotation.y
	use_view()
	capture_mouse()


## The pointer belongs to the game while somebody is playing. Losing this line is
## what broke mouse look after the three-body scripts were merged: the capture
## lived in the subclasses and went with them.
func capture_mouse() -> void:
	Input.mouse_mode = Input.MOUSE_MODE_CAPTURED


func active_camera() -> Camera3D:
	return eye if first_person else chase


## Point the right camera, and decide how much of your own body to draw.
func use_view() -> void:
	if first_person:
		rotation.y = look_yaw

	if shell != null:
		shell.visible = not (first_person and hide_body_in_first_person)

		for name in hidden_in_first_person:
			var part := shell.get_node_or_null(name) as MeshInstance3D
			if part == null:
				continue

			# Hidden from the eye but still casting: a headless shadow on the
			# ground is worse than no shadow at all, and a shadow-only mesh
			# cannot get in the way of the camera.
			if first_person:
				part.visible = true
				part.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_SHADOWS_ONLY
			else:
				part.visible = true
				part.cast_shadow = GeometryInstance3D.SHADOW_CASTING_SETTING_ON

	_aim_arm()
	active_camera().make_current()


## The arm is a child of the body, so keeping the camera pointing where the
## player put it means subtracting the body's own turn back out.
func _aim_arm() -> void:
	arm.rotation.y = wrapf(look_yaw - rotation.y, -PI, PI)


func toggle_view() -> void:
	first_person = not first_person
	use_view()


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("ui_cancel"):
		Input.mouse_mode = Input.MOUSE_MODE_VISIBLE
		return

	if event.is_action_pressed("jump"):
		queue_jump()
		return

	# Esc gives the pointer back; a click takes it again, so nobody is stranded.
	if event is InputEventMouseButton and event.pressed:
		capture_mouse()
		return

	if driven and event.is_action_pressed("toggle_view"):
		toggle_view()
		return

	if not driven:
		return

	if event is InputEventMouseMotion and Input.mouse_mode == Input.MOUSE_MODE_CAPTURED:
		look_yaw -= event.relative.x * mouse_sensitivity

		# Pitch whichever view is in use: your own neck in first person, the
		# spring arm in third.
		if first_person:
			rotation.y = look_yaw
			head.rotation.x = clampf(
				head.rotation.x - event.relative.y * mouse_sensitivity,
				deg_to_rad(-85.0), deg_to_rad(85.0)
			)
		else:
			_aim_arm()
			arm.rotation.x = clampf(
				arm.rotation.x - event.relative.y * mouse_sensitivity,
				deg_to_rad(-70.0), deg_to_rad(15.0)
			)


func _physics_process(delta: float) -> void:
	if not is_on_floor():
		velocity.y -= gravity * delta

	if _jump_queued and driven and is_on_floor():
		velocity.y = jump_velocity
	_jump_queued = false

	var input := Vector2.ZERO
	if driven:
		input = Input.get_vector("move_left", "move_right", "move_forward", "move_back")

	# "Forward" is -Z in Godot, and get_vector's y is negative for the forward
	# action, so this lands on the right axis without a sign to remember. It is
	# measured against the camera rather than the body, so in third person A
	# walks left across the screen instead of spinning the camera.
	var direction := (Basis(Vector3.UP, look_yaw) * Vector3(input.x, 0.0, input.y)).normalized()

	# In third person the body follows the walk; the camera does not follow the
	# body. In first person they are the same thing already.
	if not first_person and input != Vector2.ZERO:
		var facing := atan2(-direction.x, -direction.z)
		rotation.y = lerp_angle(rotation.y, facing, clampf(turn_rate * delta, 0.0, 1.0))
		_aim_arm()

	var moving := speed
	if Input.is_action_pressed("sprint"):
		moving *= sprint_multiplier
	if carrying:
		moving *= carry_slowdown

	velocity.x = direction.x * moving
	velocity.z = direction.z * moving

	move_and_slide()


## A jump is a verb, so it arrives as an event and is consumed on the next
## physics tick. Polling `is_action_just_pressed` reads more naturally and is
## untestable: an injected press never produces an edge (the S0 lesson).
func queue_jump() -> void:
	_jump_queued = true


func wake() -> void:
	driven = true
	capture_mouse()
	velocity = Vector3.ZERO
	show()
	set_physics_process(true)


## `in_world` true leaves it standing as scenery and lets it settle; false means
## it is not there at all, because somebody is inside it.
func park(in_world: bool) -> void:
	driven = false
	velocity = Vector3.ZERO
	visible = in_world
	set_physics_process(in_world)
