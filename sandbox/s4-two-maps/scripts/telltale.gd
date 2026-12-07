extends ColorRect

## The shed's only knowledge of the yard: a strip of light under the door that
## widens while the hatch is being worked and stays lit once it is open. It
## says what Seth is doing from a room away, with no HUD and no dialogue.

const WARM := Color(0.949, 0.784, 0.475, 1)
const FULL := 16.0


func show_progress(value: float) -> void:
	var revealed := clampf(value, 0.0, 1.0)
	offset_right = offset_left + FULL * revealed
	color = Color(WARM.r, WARM.g, WARM.b, 0.85)
	visible = revealed > 0.0
