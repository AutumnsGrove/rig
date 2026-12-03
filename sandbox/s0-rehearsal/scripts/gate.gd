extends StaticBody2D
## A bulkhead, jammed. A body leans on it and nothing happens; the rig leans on
## it and it drops into its housing. Being heavy is paying here.

signal opened

@export var drop: float = 340.0
@export var seconds: float = 0.8

## How much shoving it takes, in pixels of lean. The rig pushes 55 a second.
@export var required_push: float = 26.0

var _shoved := 0.0
var _open := false


func push(direction: Vector2, distance: float) -> void:
	if _open or direction.x == 0.0:
		return

	_shoved += distance
	if _shoved >= required_push:
		open()


func open() -> void:
	if _open:
		return

	_open = true
	# The way is clear at once; the sinking is only for the eye.
	$Collision.set_deferred("disabled", true)
	var tween := create_tween()
	tween.tween_property(self, "position:y", position.y + drop, seconds) \
		.set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_IN_OUT)
	opened.emit()
