extends CharacterBody2D
## The small body. For now it only falls; input arrives next.

const GRAVITY := 1400.0


func _physics_process(delta: float) -> void:
	velocity.y += GRAVITY * delta
	move_and_slide()
