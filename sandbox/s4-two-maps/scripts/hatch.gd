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
const HANDLE_COLD := Color(0.545, 0.518, 0.72, 1)

## How close Amanda has to be to give the order, measured from the hatch's
## rim rather than its centre: a player stands beside a thing, not on it.
@export var reach := 24.0

## Where the worker stands, relative to the hatch.
@export var work_point := Vector2(32, 0)

## How long the job takes once he is standing there.
@export var work_seconds := 3.0

@onready var _recess: ColorRect = $Recess
@onready var _glow: ColorRect = $Glow
@onready var _rim: ColorRect = $Rim
@onready var _handle: ColorRect = $Handle

var worker: CharacterBody2D
var progress := 0.0
var _available := false
var open := false
var working := false


## main.gd hands the worker over, so the hatch never references another scene.
func attach(body: CharacterBody2D) -> void:
	worker = body


## How far a point is from the hatch's rim. Zero on the rim itself.
func distance_from(point: Vector2) -> float:
	var local := point - global_position
	var rim := Rect2(_rim.position, _rim.size)
	return local.distance_to(local.clamp(rim.position, rim.end))


## Say, without words, whether the order can be given right now. The handle
## lights warm; a silent refusal is how the first version hid its own reach.
func show_available(available: bool) -> void:
	if available == _available:
		return
	_available = available
	_handle.color = WARM if available else HANDLE_COLD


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
