extends CharacterBody2D
## Anything you can drive: a body with gravity, a walk and a jump.
## The numbers are @export, so the scene decides them, not the script.

@export var speed: float = 160.0
@export var jump_velocity: float = -430.0
@export var gravity: float = 1400.0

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


## Driven: answers input, moves, collides.
func wake() -> void:
	driven = true
	velocity = Vector2.ZERO
	show()
	$Collision.set_deferred("disabled", false)
	set_physics_process(true)


## Not driven. `in_world` true leaves it standing where it is as scenery, and
## it still falls and settles; false means it is not there at all, because
## somebody is inside it.
func park(in_world: bool) -> void:
	driven = false
	velocity = Vector2.ZERO
	visible = in_world
	$Collision.set_deferred("disabled", not in_world)
	set_physics_process(in_world)
