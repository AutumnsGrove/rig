extends CharacterBody2D
## Anything you can drive: a body with gravity, a walk and a jump.
## The numbers are @export, so the scene decides them, not the script.

@export var speed: float = 160.0
@export var jump_velocity: float = -430.0
@export var gravity: float = 1400.0

## How hard this body shoves what it walks into. Zero means it has no strength
## to speak of, which is why the body cannot move the crate and the rig can.
@export var push_speed: float = 0.0

## False while nobody is at the controls. Gravity still applies, so a parked
## machine settles onto the ground instead of hanging where it was left.
var driven := false


func _physics_process(delta: float) -> void:
	velocity.y += gravity * delta

	if driven:
		velocity.x = Input.get_axis("move_left", "move_right") * speed
		if Input.is_action_just_pressed("jump") and is_on_floor():
			velocity.y = jump_velocity
	else:
		velocity.x = 0.0

	move_and_slide()
	_push_what_it_hits(delta)


## Any pushable this body is leaning on gets shoved at push_speed. The strength
## is the difference: nothing here tests which body it is.
func _push_what_it_hits(delta: float) -> void:
	if push_speed <= 0.0:
		return

	for i in get_slide_collision_count():
		var hit := get_slide_collision(i)
		var other := hit.get_collider()
		if other != null and other.has_method("push"):
			other.push(Vector2(-hit.get_normal().x, 0.0), push_speed * delta)


## Driven: answers input, moves, collides.
func wake() -> void:
	driven = true
	velocity = Vector2.ZERO
	show()
	set_physics_process(true)


## Not driven. `in_world` true leaves it standing where it is as scenery, and
## it still falls and settles; false means it is not there at all, because
## somebody is inside it.
##
## Bodies sit on their own collision layer and only collide with the world, so a
## parked machine is never a wall to the other body. In one lane of 2D there is
## nowhere to walk around a thing this wide; in 3D that is a corner.
func park(in_world: bool) -> void:
	driven = false
	velocity = Vector2.ZERO
	visible = in_world
	set_physics_process(in_world)
