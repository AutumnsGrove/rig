extends CharacterBody2D
## The small body. Falls, walks, jumps. The switch comes later.

const GRAVITY := 1400.0
const SPEED := 160.0
const JUMP_VELOCITY := -430.0


func _physics_process(delta: float) -> void:
	velocity.y += GRAVITY * delta

	velocity.x = Input.get_axis("move_left", "move_right") * SPEED

	if Input.is_action_just_pressed("jump") and is_on_floor():
		velocity.y = JUMP_VELOCITY

	move_and_slide()
