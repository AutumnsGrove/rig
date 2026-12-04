extends CharacterBody3D
## Anything you can drive: gravity, a walk, a jump, and the difference between
## being driven and being parked. The camera is the subclass's problem, because
## first person and third person are not the same animal.

@export var speed: float = 4.5
@export var jump_velocity: float = 4.5
@export var gravity: float = 18.0

## The steepest slope this body can stand on. Anything steeper is a wall to it,
## which is the whole mechanism behind "the terrain decides" (D11): the hill is
## the same hill, and what changes is what the legs can hold onto.
@export var max_floor_angle_deg: float = 45.0

## Held sprint multiplies the walk. A person goes to 1.7; the rig goes to 1.35,
## which is 4.05 m/s - a lumbering run rather than a sprint. Her note: BT could
## sprint, and a machine that cannot move faster when it decides to reads as
## broken rather than as heavy.
@export var sprint_multiplier: float = 1.0

## False while nobody is at the controls. Gravity still applies, so a parked
## machine settles onto the ground instead of hanging where it was left.
var driven := false

var _jump_queued := false


func _ready() -> void:
	floor_max_angle = deg_to_rad(max_floor_angle_deg)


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
	# action, so this lands on the right axis without a sign to remember.
	var direction := (transform.basis * Vector3(input.x, 0.0, input.y)).normalized()

	# Sprint is a held state, not a verb, so it is polled rather than queued.
	var moving := speed
	if Input.is_action_pressed("sprint"):
		moving *= sprint_multiplier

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
