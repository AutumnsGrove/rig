extends Node2D

## The thing that needs Seth. Amanda can give the order from beside it; he
## walks over and does the work in the open, and the only sign from the next
## map is the light it throws.
##
## Greybox read: the recess goes from a hole to a lit opening, and the shed's
## telltale widens while the work is happening.

signal progressed(value: float)
signal opened

const COLD := Color(0.043, 0.039, 0.063, 1)
const WARM := Color(0.949, 0.784, 0.475, 1)

## How close Amanda has to be to give the order.
@export var reach := 26.0

## Where the worker stands, relative to the hatch.
@export var work_point := Vector2(32, 0)

## How long the job takes once he is standing there.
@export var work_seconds := 3.0

@onready var _recess: ColorRect = $Recess
@onready var _glow: ColorRect = $Glow

var worker: CharacterBody2D
var progress := 0.0
var open := false
var working := false


## main.gd hands the worker over, so the hatch never references another scene.
func attach(body: CharacterBody2D) -> void:
	worker = body


func dispatch() -> bool:
	if open or working or worker == null:
		return false
	working = true
	worker.send_to(global_position + work_point)
	return true


func _process(delta: float) -> void:
	if not working or open or worker == null or not worker.working:
		return

	progress = minf(progress + delta / work_seconds, 1.0)
	_paint()
	progressed.emit(progress)

	if progress >= 1.0:
		open = true
		working = false
		opened.emit()


func _paint() -> void:
	_recess.color = COLD.lerp(WARM, progress)
	_glow.visible = progress > 0.01
	_glow.color = Color(WARM.r, WARM.g, WARM.b, 0.16 * progress)
