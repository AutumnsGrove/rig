extends StaticBody3D
## Salvage. A thing lying in the world that can be picked up and put down, and
## that is only an object — no inventory, no listing, no count anywhere (D44).

## Some pieces are past what a person can lift. The machine exists partly for
## this (D3, D26), so the flag lives on the part rather than in a rule.
@export var needs_machine: bool = false


func take(hands: Node3D) -> void:
	$Collision.set_deferred("disabled", true)
	reparent(hands)
	transform = Transform3D.IDENTITY


func drop(where: Node3D) -> void:
	reparent(where)
	$Collision.set_deferred("disabled", false)


## Delivered, so it stops being salvage: it leaves the group the reach check
## reads and its collider goes away, and it is scenery from here on.
func lock() -> void:
	remove_from_group("parts")
	$Collision.set_deferred("disabled", true)
